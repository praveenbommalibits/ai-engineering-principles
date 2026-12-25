"""Run after build.py. No access to external systems."""
import csv,json,subprocess,sys,runpy,re
from rdflib import Graph,RDF,RDFS
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
p=Path(__file__).resolve().parent.parent
rows={i:[a,r,b,n] for i,a,r,b,n in list(csv.reader((p/'model/relationships.csv').open()))[1:]}
items=json.loads((p/'model/topics.json').read_text())
assert len(items)==129 and len(rows)==378
instructions=(p/'01-Instructions.txt').read_text()
assert len(instructions)<8000 and instructions.startswith('You are ATLAS ONE,')
page=(p/'Start-here.html').read_text()
assert "field('Name','ATLAS ONE')" in page and 'Bank-wide vision' in page
assert 'One Bank. Connected Knowledge. Collective Intelligence.' in page
reg=(p/'02-RM-Register.txt').read_text()
for i,r in rows.items(): assert ' | '.join([i]+r) in reg
for line in (p/'model/legacy.txt').read_text().splitlines():
    if re.match('^[WDM][0-9]{2} ',line):assert line in reg
g=Graph().parse(p/'model/ontology.ttl',format='turtle')
refs=list(g.subjects(RDF.type,RDF.Statement))
assert len(refs)==len(rows)
for node in refs:
    key=str(g.value(node,RDFS.label))
    triple=tuple(g.value(node,pred) for pred in (RDF.subject,RDF.predicate,RDF.object))
    assert triple in g
    assert [str(g.value(v,RDFS.label)) for v in triple]==rows[key][:3]
    assert str(g.value(node,RDFS.comment))==rows[key][3]
for s in json.loads((p/'tools/stories.json').read_text()):
    assert s['topic'] in items
    for turn in s['turns']:
        for _,owner,_,ids in turn['rows']:
            assert all(i.strip('!') in rows for i in ids.split())
            assert owner in [rows[i][2] for i in ids.split() if not i.startswith('!')],(s['title'],ids,owner)
assert len(list((p/'skills').glob('*.zip')))==8
for path in sorted((p/'skills').glob('*.zip')):
    with ZipFile(path) as z, TemporaryDirectory() as tmp:
        assert z.testzip() is None and 'SKILL.md' in z.namelist()
        md=z.read('SKILL.md').decode()
        assert md.startswith('---\nname: '+path.stem+'\ndescription: "') and len(md)<20000
        assert all(Path(f).name==f for f in z.namelist())
        z.extractall(tmp)
        def run(name,data):
            return json.loads(subprocess.check_output([sys.executable,name],cwd=tmp,input=json.dumps(data).encode()))
        if path.stem=='ontology-map':
            assert json.loads(z.read('edges.json'))==rows
            res=run('draw.py',[{'id':'M06','state':'supplied'},{'id':'M05','state':'open'},{'id':'M04','state':'excluded'}])
            assert (Path(tmp)/res['image']).read_bytes().startswith(b'\x89PNG')
            assert res['lines'][-1]=='Excluded [M04]'
            assert run('draw.py',[{'id':'Y06','state':'excluded'}])['image'] is None
        if path.stem=='product-finder':
            assert json.loads(z.read('catalogue.json'))==items
            finder=runpy.run_path(str(Path(tmp)/'find.py'))['find']
            for i,item in items.items():assert finder(i)[0]['id']==i
            for phrase,i in [('child','A04'),('mortgage','L06'),('cash back','C01'),('salary account','A03')]:
                assert finder(phrase,'Personal')[0]['id']==i
            assert not finder('unlistedtopic')
        if path.stem=='evidence-check':
            for x,out in [('etb','Excluded'),('ntb','Supported'),('unknown','Unverified'),('conflict','Conflict')]:
                assert run('check.py',dict(case='joining',relationship=x,payroll='yes',window='yes'))['status']==out
runpy.run_path(str(p/'tools/test_evidence.py'))
print('Checked all topic IDs, case paths and owners, register, RDF triples and eight packages.')
