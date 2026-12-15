import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'tema1')
sys.path.insert(0, HERE)
from scenes import SHORTS
eng = open(os.path.join(HERE, 'engine.html'), encoding='utf-8').read()
def clean(s): return re.sub(r'\s*\[[^\]]*\]\s*', ' ', s).strip()
for sh in SHORTS:
    js = sh['scene']
    js += "\nconst TITLES = " + json.dumps([dict(t0=a, t1=b, text=x, color=c) for a, b, x, c in sh['titles']], ensure_ascii=False) + ";"
    js += "\nconst FORMULAS = " + json.dumps([dict(t0=a, t1=b, text=x, color=c) for a, b, x, c in sh['formulas']], ensure_ascii=False) + ";"
    js += "\nconst NOTES = " + json.dumps([dict(t0=a, t1=b, text=x, color=c) for a, b, x, c in sh['notes']], ensure_ascii=False) + ";"
    js += "\nconst CARDS = " + json.dumps([dict(t0=a, t1=b, text=x) for a, b, x in sh['cards']], ensure_ascii=False) + ";"
    js += "\nconst VOICE = " + json.dumps([dict(t0=a, t1=b, text=clean(x)) for a, b, x, _ in sh['voice']], ensure_ascii=False) + ";"
    html = eng.replace('__TITLE__', sh['title']).replace('__DURATION__', str(sh['duration'])).replace('__SCENE__', js)
    open(f"{OUT}/webgl/{sh['slug']}.html", 'w', encoding='utf-8').write(html)
    print(sh['slug'], len(html))
