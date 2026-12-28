# Records languages with Microsoft's free neural voices: record.py [code...]   (default: every language without audio)
# Writes ../audio/<code>/NN.mp3 and ../lang/<code>.js (texts + where the number ends and the remark begins).
import asyncio,hashlib,html,json,pickle,pathlib,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor
import edge_tts,numpy as np
from languages import LANGS
H=pathlib.Path(__file__).parent.parent; R=24000; AT_ONCE=9   # languages side by side
def texts(c): return [l.split('|') for l in (H/'text'/f'{c}.txt').read_text().splitlines()]
def encode(pcm,f): subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(R),'-ac','1','-i','-','-b:a','32k',str(f)],input=pcm.astype(np.float32).tobytes(),check=True)
def decode(b,*a): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','pipe:0' if isinstance(b,bytes) else str(b),*a,'-ar',str(R),'-ac','1','-f','f32le','-'],input=b if isinstance(b,bytes) else None,capture_output=True,check=True).stdout,np.float32)
def write_js(c,rows,cues): 
    (H/'lang').mkdir(exist_ok=True)
    (H/'lang'/f'{c}.js').write_text(f'addTexts({json.dumps(c)},[\n'+',\n'.join(json.dumps([*r,q],ensure_ascii=False) for r,q in zip(rows,cues))+'\n]);\n')
def chunks(rows):
    out=[]; size=9999
    for n,(a,b) in enumerate(rows,1):
        line=f'{n}! {a}! {b}\n'; s=len(html.escape(line).encode())
        if size+s>1900: out.append([]); size=0
        out[-1].append((n,line)); size+=s
    return out
async def say(voice,part):
    """[(number, audio, seconds until the remark)]"""
    text=''.join(l for _,l in part)
    C=H/'tools'/'.cache'; C.mkdir(exist_ok=True); f=C/(hashlib.sha1((voice+text).encode()).hexdigest()+'.pkl')
    for k in range(8):
        try:
            if f.exists(): audio,marks=pickle.loads(f.read_bytes())
            else:
                audio=b''; marks=[]
                it=edge_tts.Communicate(text,voice,boundary='WordBoundary').stream().__aiter__()
                while True:   # an idle voice needs ~10 s to wake up, and may drop the first request
                    try: m=await asyncio.wait_for(it.__anext__(),20)
                    except StopAsyncIteration: break
                    if m['type']=='audio': audio+=m['data']
                    else: marks.append((m['offset']/1e7,m['duration']/1e7,html.unescape(m['text'])))
            starts=[]; p=0
            for _,l in part: starts.append(p); p+=len(l)
            by=[[] for _ in part]; pos=0; li=0
            for s,d,w in marks:
                i=text.find(w,pos)
                if 0<=i<pos+80:
                    pos=i+len(w)
                    while li+1<len(starts) and i>=starts[li+1]: li+=1
                by[li].append((s,s+d,i>=starts[li]+len(str(part[li][0])) if i>=0 else bool(by[li])))
            bad=[part[i][0] for i,b in enumerate(by) if len(b)<2]
            if bad: raise ValueError(f'no word timings for {bad}: {[m[2] for m in marks][:12]}')
            f.write_bytes(pickle.dumps((audio,marks))); break
        except ValueError: raise
        except Exception:
            if k==7: raise
            await asyncio.sleep(1+k)
    pcm=await asyncio.to_thread(decode,audio); out=[]
    for j,(n,_) in enumerate(part):
        a=max(by[j][0][0]-.06,0); z=min(by[j][-1][1]+.25,by[j+1][0][0]-.05 if j+1<len(part) else 1e9)
        cut=next((s for s,_,after in by[j] if after),by[j][1][0])-.05
        x,y=pcm[int(a*R):int(cut*R)],pcm[int(cut*R):int(z*R)].copy(); y[-480:]*=np.linspace(1,0,480)
        out.append((n,np.concatenate([x,y]),round(len(x)/R,2)))
    return out
async def language(l,voices,sem,pool):
  async with sem:
    two=asyncio.Semaphore(2)
    c=l['code']; rows=texts(c); d=H/'audio'/c
    options=[l['voice']] if l['voice'] in voices else []
    region='-'.join(l['voice'].split('-')[:3 if l['voice'].startswith('iu') else 2])+'-'
    options+=[x for x in voices if x.startswith(l['voice']) and x not in options]+[x for x in voices if x.startswith(region) and not x.startswith(l['voice'])]
    async def lim(p):
        async with two: return await say(v,p)
    for v in options[:3]:
        try:
            first,*rest=chunks(rows); got=await lim(first)
            for r in await asyncio.gather(*[lim(p) for p in rest]): got+=r
            break
        except Exception as e: print('no luck',c,v,repr(e)[:230],flush=True)
    else: print('FAILED',c,flush=True); return
    a=np.concatenate([x[1] for x in got]); a=a[np.abs(a)>.02]; g=.13/np.sqrt((a**2).mean())   # same loudness for all
    d.mkdir(parents=True,exist_ok=True)
    list(pool.map(lambda x:encode(np.clip(x[1]*g,-.98,.98),d/f'{x[0]:02}.mp3'),got))
    write_js(c,rows,[x[2] for x in got])
    print(c,v,f'{sum(len(x[1]) for x in got)/R/60:.1f} min',f'{time.time()-T0:.0f}s',flush=True)
async def main(want):
    voices=[v['ShortName'] for v in await edge_tts.list_voices()]; sem=asyncio.Semaphore(AT_ONCE); pool=ThreadPoolExecutor(6)
    todo=[l for l in LANGS if l['voice'] and (l['code'] in want or not want and not (H/'lang'/f"{l['code']}.js").exists())]
    await asyncio.gather(*[language(l,voices,sem,pool) for l in todo])
if __name__=='__main__': T0=time.time(); asyncio.run(main(sys.argv[1:]))
