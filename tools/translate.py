# Fills ../text/<code>.txt for languages nobody has written yet (Google Translate, from English). Never overwrites a file.
import json,urllib.parse,urllib.request,pathlib,sys,html
from concurrent.futures import ThreadPoolExecutor
from languages import LANGS
T=pathlib.Path(__file__).parent.parent/'text'
# plainer English where the original would translate badly
PLAIN={48:('The dead man who talks','If he gives you numbers, bet on them!'),1:('Italy','Number one, and she knows it!'),6:('The one that looks at the ground',"A lady's secret. Ask your grandmother."),16:('The buttocks','In Italian this word also means luck. You will need it.'),
26:('Little Anna','Anna, come to the window!'),28:('The breasts','My goodness, such abundance!'),30:("The lieutenant's cannonballs",'Cannonballs, of course. What were you thinking?'),31:('The landlord','Shh! Do not open the door. He wants the rent.'),
39:('The rope around the neck','Also known as a home loan.'),46:('Money','Here today, gone by Christmas.'),49:('The piece of meat','Into the pot. Six hours on low heat.'),50:('Bread','Wipe the sauce off your plate with it!'),
52:('Mother','You only have one. Phone her!'),56:('Falling down','Bang! Nobody saw anything.'),59:('Body hair','Somebody call the barber.'),60:('The moaning','Not a single number yet, poor man.'),63:('The bride','Long live the bride! And who is paying for the meal?'),
64:('The tailcoat','Dressed like a prince, with no money in his pocket.'),68:('The hot soup','Come to the table before it gets cold!'),69:('Upside down','Turn it over. It is the same number. Stop laughing!'),70:('The apartment building','Fifth floor, and the elevator is broken.'),
71:('The worthless man','We all know one.'),72:('The marvel','Oh my, what a marvel!'),74:('The cave','Beautiful, but bring a sweater.'),83:('Bad weather','Put on your warm vest. Grandmother insists.'),88:('The caciocavallo cheeses','Two of them, hanging side by side.'),90:('Fear','Oh my, how scary! It is the highest number!')}
def tr(lines,tl):
    q=urllib.parse.urlencode({'client':'gtx','sl':'en','tl':tl,'dt':'t','q':'\n'.join(lines)}).encode()
    r=json.load(urllib.request.urlopen(urllib.request.Request('https://translate.googleapis.com/translate_a/single',q,{'User-Agent':'Mozilla/5.0'}),timeout=30))
    o=''.join(x[0] for x in r[0] if x[0]).split('\n'); assert len(o)==len(lines),(tl,len(o)); return [html.unescape(x).strip().replace('|','') for x in o]
def one(l):
    c,g=l['code'],l.get('google'); f=T/f'{c}.txt'
    if f.exists() or not g: return
    en=[x.split('|') for x in (T/'en.txt').read_text().splitlines()]; en=[PLAIN.get(i+1,x) for i,x in enumerate(en)]
    try:
        a=tr([x[0] for x in en],g); b=tr([x[1] for x in en],g); f.write_text('\n'.join(map('|'.join,zip(a,b)))+'\n')
    except Exception as e: print('FAILED',c,repr(e)[:120])
with ThreadPoolExecutor(4) as p: list(p.map(one,LANGS))
