# code | own name | English name | voice | Google Translate code (blank = written by hand) 
_T='''en|English|English|en-US-AndrewNeural|
ar-LB|لبناني|Lebanese Arabic|ar-LB-LaylaNeural|
nap|Napoletano|Neapolitan Italian||
it|Italiano|Italian|it-IT-IsabellaNeural|
es|Español|Spanish|es-ES-AlvaroNeural|
fr|Français|French|fr-FR-DeniseNeural|
de|Deutsch|German|de-DE|
pt-BR|Português (Brasil)|Portuguese, Brazil|pt-BR-AntonioNeural|
pt-PT|Português (Portugal)|Portuguese, Portugal|pt-PT-RaquelNeural|pt-PT
af|Afrikaans|Afrikaans|af-ZA|af
am|አማርኛ|Amharic|am-ET|am
ar|العربية الفصحى|Standard Arabic|ar-SA|ar
az|Azərbaycanca|Azerbaijani|az-AZ|az
bg|Български|Bulgarian|bg-BG|bg
bn|বাংলা|Bengali|bn-BD|bn
bs|Bosanski|Bosnian|bs-BA|bs
ca|Català|Catalan|ca-ES|ca
cs|Čeština|Czech|cs-CZ|cs
cy|Cymraeg|Welsh|cy-GB|cy
da|Dansk|Danish|da-DK|da
el|Ελληνικά|Greek|el-GR|el
et|Eesti|Estonian|et-EE|et
fa|فارسی|Persian|fa-IR|fa
fi|Suomi|Finnish|fi-FI|fi
fil|Filipino|Filipino|fil-PH|tl
ga|Gaeilge|Irish|ga-IE|ga
gl|Galego|Galician|gl-ES|gl
gu|ગુજરાતી|Gujarati|gu-IN|gu
he|עברית|Hebrew|he-IL|iw
hi|हिन्दी|Hindi|hi-IN|hi
hr|Hrvatski|Croatian|hr-HR|hr
hu|Magyar|Hungarian|hu-HU|hu
id|Bahasa Indonesia|Indonesian|id-ID|id
is|Íslenska|Icelandic|is-IS|is
iu|Inuktitut|Inuktitut|iu-Latn-CA|iu-Latn
ja|日本語|Japanese|ja-JP|ja
jv|Basa Jawa|Javanese|jv-ID|jw
ka|ქართული|Georgian|ka-GE|ka
kk|Қазақша|Kazakh|kk-KZ|kk
km|ខ្មែរ|Khmer|km-KH|km
kn|ಕನ್ನಡ|Kannada|kn-IN|kn
ko|한국어|Korean|ko-KR-SunHi|ko
lo|ລາວ|Lao|lo-LA|lo
lt|Lietuvių|Lithuanian|lt-LT|lt
lv|Latviešu|Latvian|lv-LV|lv
mk|Македонски|Macedonian|mk-MK|mk
ml|മലയാളം|Malayalam|ml-IN|ml
mn|Монгол|Mongolian|mn-MN|mn
mr|मराठी|Marathi|mr-IN|mr
ms|Bahasa Melayu|Malay|ms-MY|ms
mt|Malti|Maltese|mt-MT|mt
my|မြန်မာ|Burmese|my-MM|my
nb|Norsk|Norwegian|nb-NO|no
ne|नेपाली|Nepali|ne-NP|ne
nl|Nederlands|Dutch|nl-NL|nl
pl|Polski|Polish|pl-PL|pl
ps|پښتو|Pashto|ps-AF|ps
ro|Română|Romanian|ro-RO|ro
ru|Русский|Russian|ru-RU|ru
si|සිංහල|Sinhala|si-LK|si
sk|Slovenčina|Slovak|sk-SK|sk
sl|Slovenščina|Slovenian|sl-SI|sl
so|Soomaali|Somali|so-SO|so
sq|Shqip|Albanian|sq-AL|sq
sr|Српски|Serbian|sr-RS|sr
su|Basa Sunda|Sundanese|su-ID|su
sv|Svenska|Swedish|sv-SE|sv
sw|Kiswahili|Swahili|sw-KE|sw
ta|தமிழ்|Tamil|ta-IN|ta
te|తెలుగు|Telugu|te-IN|te
th|ไทย|Thai|th-TH|th
tr|Türkçe|Turkish|tr-TR|tr
uk|Українська|Ukrainian|uk-UA|uk
ur|اردو|Urdu|ur-PK|ur
uz|Oʻzbekcha|Uzbek|uz-UZ|uz
vi|Tiếng Việt|Vietnamese|vi-VN|vi
yue|廣東話|Cantonese|zh-HK-HiuMaan|yue
zh-CN|中文（普通话）|Chinese, Mandarin|zh-CN-Xiaoxiao|zh-CN
zh-TW|中文（台灣）|Chinese, Taiwan|zh-TW-HsiaoChen|zh-TW
zu|isiZulu|Zulu|zu-ZA|zu'''
LANGS=[dict(zip(('code','name','english','voice','google'),l.split('|'))) for l in _T.splitlines()]
