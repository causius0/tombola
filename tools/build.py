# After recording: writes ../langs.js (the list in the picker) from the languages that have audio.
import json,pathlib
from languages import LANGS
H=pathlib.Path(__file__).parent.parent; out=[]
for l in LANGS:
    n=len(list((H/'audio'/l['code']).glob('*.mp3')))
    if n==90 and (H/'lang'/f"{l['code']}.js").exists(): out.append({k:l[k] for k in('code','name','english')}|({'machine':1} if l['google'] else {}))
    else: print('left out:',l['code'],n)
(H/'langs.js').write_text('const LANGS=[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in out)+'\n];\n'); print(len(out),'languages')
