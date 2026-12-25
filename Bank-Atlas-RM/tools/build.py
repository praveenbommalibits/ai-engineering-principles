"""Run from any folder. Requires Python 3.10+, rdflib and Graphviz dot. Only local, fictional files."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import csv,json,re
from rdflib import Graph,Namespace,Literal,URIRef
from rdflib.namespace import RDF,RDFS,OWL,SKOS
from urllib.parse import quote
root=Path(__file__).resolve().parent.parent
m=root/'model'; t=root/'tools'; out=root/'skills'
out.mkdir(exist_ok=True)
products={}; edges={}; legacy=set()
def edge(i,a,b,c,scope):
    assert i not in edges and all([a,b,c,scope]), i
    edges[i]=[a,b,c,scope]
def read(name):return (m/name).read_text().splitlines()
for line in read('legacy.txt'):
    if re.match(r'^[WDM]\d\d \|',line):
        parts=line.split(' | ');edge(*parts);legacy.add(parts[0])
assert len(legacy)==29
for line in read('bridges.txt'):
    if line and not line.startswith('#'):edge(*line.split('|'))
families={}
for line in read('catalogue.txt'):
    if not line or line.startswith('#'):continue
    if line.startswith('@'):
        seg,fam,owner,check=line[1:].split('|')
        key=seg+' / '+fam
        if key not in families:
            families[key]='F%02d'%(len(families)+1)
            edge(families[key],key,'serves',seg,'Catalogue segment only. No eligibility inference.')
        continue
    i,a,purpose,*extra=line.split('|')
    assert i not in products and i not in edges and i!='S01'
    desk=extra[1] if len(extra)>1 else owner
    ask=extra[0] if extra else check
    products[i]=dict(id=i,name=a,segment=seg,family=fam,owner=desk,goal=purpose,ask=ask)
    edge(i+'.T',a,'classified under',key,purpose)
    edge(i+'.O',a,'enquiry routed to',desk,ask)
assert len(set(o['name'] for o in products.values()))==len(products)
# Expose the exact same named rows as text, JSON, CSV and a typed RDF graph.
g=Graph(); ns=Namespace('urn:atlas:rm:'); g.bind('atlas',ns);g.bind('owl',OWL);g.bind('skos',SKOS)
g.add((URIRef('urn:atlas:rm'),RDF.type,OWL.Ontology))
def uri(label):return ns[quote(label,safe='')]
classes=['Topic','ProductFamily','Segment','Team','Concept']
for c in classes:g.add((ns[c],RDF.type,OWL.Class))
teams={o['owner'] for o in products.values()}|{c for a,b,c,n in edges.values() if b.endswith(' by') and b!='recorded by'}
topics={o['name'] for o in products.values()}
segments={o['segment'] for o in products.values()}
for i,(a,b,c,n) in edges.items():
    for v in (a,c):
        kind='Topic' if v in topics else 'ProductFamily' if v in families else 'Segment' if v in segments else 'Team' if v in teams else 'Concept'
        g.add((uri(v),RDF.type,ns[kind]));g.add((uri(v),RDFS.label,Literal(v)))
    prop=ns['rel/'+quote(b,safe='')]
    g.add((prop,RDF.type,OWL.ObjectProperty));g.add((prop,RDFS.label,Literal(b)))
    if b in ['classified under','serves']:g.add((prop,RDFS.subPropertyOf,SKOS.broader))
    triple=(uri(a),prop,uri(c));g.add(triple)
    stmt=ns['edge/'+i]
    for k,v in [(RDF.type,RDF.Statement),(RDF.subject,triple[0]),(RDF.predicate,prop),(RDF.object,triple[2]),(RDFS.label,Literal(i)),(RDFS.comment,Literal(n))]:g.add((stmt,k,v))
(m/'ontology.ttl').write_text(g.serialize(format='turtle').rstrip()+'\n')
with (m/'relationships.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['id','subject','relationship','object','scope'])
    for i,row in edges.items():w.writerow([i]+row)
def dump(path,obj):path.write_text(json.dumps(obj,ensure_ascii=False,indent=1)+'\n')
dump(m/'topics.json',products)
header="""ATLAS ONE | RELATIONSHIP MANAGER PILOT | FICTIONAL TRAINING REGISTER | RM-1
Everything here is synthetic. No live availability, rates, policy, approval or advice. Never decide eligibility.
All records describe possible connections. Facts about a case come only from the employee in the current exercise.
RM = Relationship Manager. ETB = existing to bank. NTB = new to bank. Neither is a product holding, offer entitlement or verified payroll.
Adult (major) and minor describe holder status supplied for the simulation. The guardian may be ETB while the young holder is NTB.
A topic code plus .T denotes classification. The same code plus .O is the initial product enquiry desk. For a reported fault or benefit question use the specific service relationships. Do not route every case to the product desk.
Phrases: wages, salary switch, payroll -> Salary account. Child, junior -> Minor savings. Existing client -> ETB. New client -> NTB. New card alone -> relationship unknown. Landlord -> payee. Salary slip -> payslip. Cash back may mean a reversal or a purchase reward. Ask which. Mobile Proof is also called S01.
Fictional offer: Joining offer requires NTB, Recognised payroll and Verified offer window together. These checks only support a human review. Ordinary Purchase cashback screening is a separate two-factor check of Posted purchase AND Qualifying category. Do not infer approval, payment or any amount.
ID | SUBJECT | RELATIONSHIP | OBJECT | SCOPE OR FIRST CHECK"""
lines=[header]
prev=''
for i,r in edges.items():
    group='Service register '+i[0] if i in legacy else 'RM links '+i[0] if '.' not in i and not i.startswith('F') else 'Catalogue / '+(r[2] if i.startswith('F') else products[i.split('.')[0]]['segment']+' / '+products[i.split('.')[0]]['family'])
    if group!=prev:lines+=['',group];prev=group
    lines.append(' | '.join([i]+r))
(root/'02-RM-Register.txt').write_text('\n'.join(lines)+'\n')
def package(name,files):
    with ZipFile(out/(name+'.zip'),'w',ZIP_DEFLATED) as z:
        for filename,body in files.items():z.writestr(filename,body)
for f in sorted(t.glob('*.skill')):
    name=f.stem
    files={'SKILL.md':f.read_text()}
    if name=='product-finder':files.update({'catalogue.json':json.dumps(products),'find.py':(t/'find.py').read_text()})
    if name=='ontology-map':files.update({'edges.json':json.dumps(edges),'draw.py':(t/'draw.py').read_text()})
    if name=='evidence-check':files['check.py']=(t/'check.py').read_text()
    package(name,files)
print(len(products),'topics',len(families),'families',len(edges),'named links',len(g),'RDF statements')
if (t/'page.html').exists():
    page=(t/'page.html').read_text()
    data=dict(products=products,edges=edges,stories=json.loads((t/'stories.json').read_text()),instructions=(root/'01-Instructions.txt').read_text().strip(),starters=json.loads((t/'starters.json').read_text()))
    from diagrams import graph
    data['graphs']={row[3]:graph(row[3],edges) for story in data['stories'] for turn in story['turns'] for row in turn['rows']}
    (root/'Start-here.html').write_text(page.replace('__DATA__',json.dumps(data,ensure_ascii=False).replace('</','<\\/')))
