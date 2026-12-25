"""Render a single supplied scenario using only approved register IDs."""
import json, textwrap, sys
from pathlib import Path

def render(rows):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
    edges=json.loads(Path(__file__).with_name("edges.json").read_text())
    if not isinstance(rows,list) or not 1<=len(rows)<=5:
        raise ValueError("Use one to five rows.")
    layers={}; active=[]; dropped=[]; used=set(); labels=[]
    for item in rows:
        if not isinstance(item,dict) or set(item)!={'id','state'}:raise ValueError('Use id and state only.')
        i,state=item['id'],item['state']
        if not isinstance(i,str) or i not in edges or i in used or state not in ('recorded','supplied','open','excluded'):
            raise ValueError("Unknown row, duplicate or invalid state.")
        used.add(i)
        a,b,c,_=edges[i]
        if state=='excluded':
            dropped.append(i);labels.append('Excluded ['+i+']');continue
        active.append((a,b,c,i,state))
        layers.setdefault(a,0);layers.setdefault(c,0)
        labels.append(f"{a} — {b} [{i}] → {c} · {state}")
    if not active:return labels,None
    for _ in layers:
        for a,b,c,i,state in active:layers[c]=max(layers[c],layers[a]+1)
    if max(layers.values())>=len(layers):raise ValueError('Split cyclic paths.')
    cols=max(layers.values())+1
    groups=[[n for n in layers if layers[n]==k] for k in range(cols)]
    # Refuse crowded or shortcut paths rather than draw a misleading edge.
    if any(layers[c]-layers[a]!=1 for a,b,c,i,state in active):raise ValueError("Draw separate paths.")
    h=max(map(len,groups))
    coords={n:(col*4.55, (len(g)-1-2*j)*.98) for col,g in enumerate(groups) for j,n in enumerate(g)}
    width=(cols-1)*4.55+2.7
    fig,ax=plt.subplots(figsize=(width,h*1.96+1.05))
    fig.subplots_adjust(0,0,1,1);ax.set_xlim(-1.35,width-1.35);ax.set_ylim(-h*.98-.55,h*.98+.5);ax.axis('off')
    ax.text(-1.2,h*.98+.12,'ATLAS ONE   /   FICTIONAL RELATIONSHIPS',weight='bold',color='#23416b',fontsize=11)
    owners={c for a,b,c,i,state in active if b.endswith(' by') or b.endswith('routed to')}
    for n,(x,y) in coords.items():
        fill,border=('#e2f6f0','#116855') if n in owners else ('#e9effc','#294e89')
        ax.add_patch(FancyBboxPatch((x-1.06,y-.43),2.12,.86,boxstyle="round,pad=.02,rounding_size=.10",fc=fill,ec=border,lw=1.2))
        ax.text(x,y,textwrap.fill(n,20),ha='center',va='center',color=border,weight='bold',fontsize=9)
    mids=[]
    for a,b,c,i,state in active:
        x,y=coords[a];u,v=coords[c];mx=(x+u)/2;my=(y+v)/2
        if any(abs(mx-X)<.25 and abs(my-Y)<.5 for X,Y in mids):
            plt.close(fig);raise ValueError('Use smaller branches.')
        mids.append((mx,my))
        color='#9a4d10' if state=='open' else '#47649b'
        ax.add_patch(FancyArrowPatch((x+1.08,y),(u-1.08,v),arrowstyle='-|>',mutation_scale=15,lw=1.6,linestyle='--' if state=='open' else '-',color=color))
        ax.text(mx,my,textwrap.fill(b,20)+'\n['+i+']',fontsize=8.8,color=color,ha='center',va='center',bbox={'fc':'white','ec':'none','pad':1})
    ax.text(-1.2,-h*.98-.18,'Dashed = open check    |    Solid = supplied or recorded'+('    |    Excluded: '+', '.join(dropped) if dropped else ''),fontsize=8.5,color='#435675')
    from uuid import uuid4
    dest='atlas-'+uuid4().hex[:10]+'.png'
    fig.savefig(dest,dpi=155,bbox_inches='tight');plt.close(fig)
    return labels,dest

if __name__=='__main__':
    lines,image=render(json.load(sys.stdin))
    print(json.dumps(dict(lines=lines,image=image),ensure_ascii=False))
