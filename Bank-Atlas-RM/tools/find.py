"""Lookup only generic keywords and segment. Read bundled local JSON only."""
import sys,json,re
from pathlib import Path
def find(goal, segment=""):
    products=json.loads(Path(__file__).with_name("catalogue.json").read_text())
    if not isinstance(goal,str) or not isinstance(segment,str) or len(goal)>70:raise ValueError("Invalid lookup")
    if segment and segment not in {p['segment'] for p in products.values()}:raise ValueError("Unknown segment")
    aliases={'wages':'salary','child':'minor','children':'minor','junior':'minor','mortgage':'home loan','auto':'vehicle','cards':'card','saver':'savings','saving':'savings','checking':'current','loans':'loan','atm':'cash machine','handset':'mobile','paycheck':'salary'}
    query=goal.lower().replace('cash back','cashback')
    words={v for w in re.findall('[a-z0-9]+',query) for v in aliases.get(w,w).split() if v not in ('the','for','a','an','to','my','with','and','or')}
    if not words:return []
    def tokens(text):return set(re.findall('[a-z0-9]+',text.lower()))
    options=[]
    for k,p in products.items():
        if segment and segment!=p['segment']:continue
        score=12*len(words&tokens(k))+4*len(words&tokens(p['name']))+2*len(words&tokens(p['goal']))+len(words&tokens(p['family']))
        if score:options.append((score,k,p))
    return [p for _,k,p in sorted(options,key=lambda x:(-x[0],x[1]))[:4]]
if __name__=='__main__':print(json.dumps(find(**json.load(sys.stdin)),ensure_ascii=False))
