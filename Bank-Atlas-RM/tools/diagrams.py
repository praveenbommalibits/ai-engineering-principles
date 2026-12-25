"""Prepare inline, standalone diagrams at build time with Graphviz."""
import json, re, subprocess, textwrap
def graph(ids,edges):
    valid=[i for i in ids.split() if not i.startswith('!')]
    linked=[edges[i] for i in valid]
    labels={v for a,b,c,s in linked for v in (a,c)}
    owners={c for a,b,c,s in linked if b.endswith(' by') or b.endswith('routed to')}
    objects={c for a,b,c,s in linked}
    vertical=bool({a for a,b,c,s in linked}&objects)
    direction='TB' if vertical else 'LR'
    src='digraph Atlas { graph [rankdir='+direction+',bgcolor="transparent",pad=".1",nodesep=".25",ranksep=".32"]; node [fontname="Arial",fontsize=13,shape=box,style="rounded,filled",margin=".16,.12"];edge[fontname="Arial",fontsize=12,color="#6f85a3",fontcolor="#365373",penwidth=1.6,arrowsize=.75];'
    for name in sorted(labels):
        bg,fg,stroke=('#d8f4e9','#0b594b','#76baaa') if name in owners else ('#e9edff','#283e80','#a3b1da')
        title='\n'.join(textwrap.wrap(name,21))
        src+=json.dumps(name)+'[label='+json.dumps(title)+f',fillcolor="{bg}",fontcolor="{fg}",color="{stroke}"];'
    for i,(a,r,b,s) in zip(valid,linked):
        src+=json.dumps(a)+' -> '+json.dumps(b)+'[label='+json.dumps('  '+r+'  \n['+i+']')+'];'
    svg=subprocess.check_output(['dot','-Tsvg'],input=(src+'}').encode()).decode()
    svg=svg[svg.index('<svg '):]
    svg=re.sub(r'<!--.*?-->| id="[^"]+"|<title>.*?</title>','',svg,flags=re.S)
    w=int(re.search(r'width="(\d+)pt"',svg)[1])
    return re.sub(r'<svg [^>]+viewBox=',f'<svg aria-hidden="true" style="max-width:{round(w*1.05)}px" viewBox=',svg).strip()
