from pathlib import Path
import re, json, sqlite3, hashlib, csv, html
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parent
import os
os.chdir(root)
def records(name):
 for s in Path('data/'+name+'.txt').read_text().splitlines():
  if s:yield s.split('|')
def code(i):return f'S{i:03}'
def sha(t):return hashlib.sha256(t.encode()).hexdigest()
catalog=Path('reports/index.txt').read_text().splitlines()
nodes=[];edges=[]
def node(id,kind,title,summary,status,group='',next='',url='',path='',digest='',source=''):
 nodes.append(dict(id=id,kind=kind,title=title,summary=summary,status=status,group_name=group,next=next,url=url,path=path,digest=digest,source=source))
def link(a,b,t,why=''):edges.append(dict(a=a,b=b,rel=t,note=why))
for num,g,title,desc,status,nxt in records('hypotheses'):node('H'+num,'Гипотеза',title,desc,status,g,nxt)
for a,b,rel,note in records('edges'):link('H'+a,'H'+b,rel,note)
for j,row in enumerate(records('stages'),1):
 refs,t,*rest=row
 i,*refs=refs.split();i=int(i);assert j==i
 key=code(i)
 path={1:'report.md',45:'phase45/bundle/report.md',126:'phase125/report.md',127:'phase125/report.md',132:'phase128/night.md'}.get(i,f'phase{i}/report.md')
 s=Path('reports/'+key+'.txt').read_text()
 title=t or re.sub(r'^#.*?'+str(i)+r'\s*[.·—:]*\s*','',s.splitlines()[0])
 summary=rest[0] if rest else catalog[i+7].split('|')[-2].strip()
 assert title and summary and s
 typ='план' if i==132 else 'общий отчёт' if 125<=i<=127 else 'отчёт'
 node(key,'Этап',title,summary,typ,path='reports/'+key+'.txt',digest=sha(s),source=path)
 for ref in refs:
  link(key,'H'+ref[1:],{'+':'поддерживает','-':'против','~':'уточняет','?':'связано'}[ref[0]] if i!=132 else 'запланировано',summary)
for j,(author,date,typ,title,url,hs,note,ss) in enumerate(records('external'),1):
 k='W%02d'%j
 node(k,'Источник',title,note,typ,author+' · '+date,url=url)
 for x in hs.split():link(k,'H'+x,'сопоставить')
 for x in ss.split():link(k,code(int(x)),'близкая тема')
for j,(hs,ss,ws,title,summary,nxt) in enumerate(records('links'),1):
 k='B%02d'%j;node(k,'Связь',title,summary,'новый опыт' if j==1 else 'синтез',next=nxt,path='report.md')
 for x in hs.split():link(k,'H'+x,'объединяет')
 for x in ss.split():link(k,code(int(x)),'основание')
 for x in ws.split():link(k,'W%02d'%int(x),'сравнение')
sources={n['id']:n for n in nodes if n['id'][0]=='W'}
for j,(ws,status,title,claim,pred,nxt,hs,ss,bs) in enumerate(records('models'),1):
 k='X%02d'%j
 works=[sources['W'+i] for i in ws.split()]
 author=' / '.join(dict.fromkeys(w['group_name'].split(' · ')[0] for w in works))
 node(k,'Внешняя гипотеза',title,claim+'\n\nПроверяемое следствие по версии ASTRA. '+pred,status,author,nxt,url=works[0]['url'])
 for w in works:link(k,w['id'],'источник')
 for i in hs.split():link(k,'H'+i,'общий вопрос')
 for i in ss.split():link(k,code(int(i)),'сопоставить')
 for i in bs.split():link(k,'B'+i,'синтез ASTRA')
for pair,rel,note in records('rivals'):
 a,b=pair.split();link('X'+a,'X'+b,rel,note)
assert set(sources)=={e['b'] for e in edges if e['a'][0]=='X' and e['b'][0]=='W'}
def write():
 ids={n['id'] for n in nodes}
 assert len(ids)==len(nodes)==201 and all(e['a'] in ids and e['b'] in ids for e in edges)
 assert len(set((e['a'],e['b']) for e in edges))==len(edges)
 for name,rows in [('nodes',nodes),('edges',edges)]:
  with open('data/'+name+'.tsv','w') as f:
   w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
 graph=dict(nodes=nodes,edges=edges)
 Path('data/graph.json').write_text(json.dumps(graph,ensure_ascii=False,indent=1))
 xml=ET.Element('graphml',xmlns='http://graphml.graphdrawing.org/xmlns')
 for scope,keys in [('node',list(nodes[0])[1:]),('edge',['rel','note'])]:
  for key in keys:ET.SubElement(xml,'key',{'id':key,'for':scope,'attr.name':key,'attr.type':'string'})
 g=ET.SubElement(xml,'graph',edgedefault='directed')
 for n in nodes:
  el=ET.SubElement(g,'node',id=n['id'])
  for k,val in n.items():
   if k!='id':ET.SubElement(el,'data',key=k).text=val
 for e in edges:
  el=ET.SubElement(g,'edge',source=e['a'],target=e['b'])
  for k in ['rel','note']:ET.SubElement(el,'data',key=k).text=e[k]
 ET.ElementTree(xml).write('data/astra.graphml',encoding='utf-8',xml_declaration=True)
 db=sqlite3.connect('astra.sqlite')
 db.executescript('''DROP TABLE IF EXISTS edges; DROP TABLE IF EXISTS nodes; DROP TABLE IF EXISTS search;
 CREATE TABLE nodes(id TEXT PRIMARY KEY,kind,title,summary,status,group_name,next,url,path,digest,source);
 CREATE TABLE edges(a REFERENCES nodes(id),b REFERENCES nodes(id),rel,note,PRIMARY KEY(a,b));
 CREATE INDEX targets ON edges(b);
 CREATE VIRTUAL TABLE search USING fts5(id UNINDEXED,title,summary,body, tokenize='unicode61');''')
 db.executemany('insert into nodes values(?,?,?,?,?,?,?,?,?,?,?)',[tuple(n.values()) for n in nodes])
 db.executemany('insert into edges values(?,?,?,?)',[tuple(e.values()) for e in edges])
 bodies={n['id']:Path(n['path']).read_text() for n in nodes if n['kind']=='Этап'}
 db.executemany('insert into search values(?,?,?,?)',[(n['id'],n['title'],n['summary'],bodies.get(n['id'],n['group_name']+' '+n['next'])) for n in nodes])
 assert not db.execute('pragma foreign_key_check').fetchall()
 db.commit();db.close()
 with open('catalog.md','w') as f:
  for kind in ['Связь','Гипотеза','Внешняя гипотеза','Этап','Источник']:
   print('# '+kind+'\n',file=f)
   for n in nodes:
    if n['kind']!=kind:continue
    a=n['id'];target=n['url'] or n['path']
    print('### '+(f'[{a}]({target})' if target else a)+' · '+n['title']+'\n\n'+n['group_name']+' · '+n['status']+'\n\n'+(n['summary']+' '+n['next']).rstrip()+'\n\n'+', '.join(e['rel']+' '+e['b'] for e in edges if e['a']==a)+'\n',file=f)
 Path("catalog.md").write_text(Path("catalog.md").read_text().rstrip()+"\n")
 if Path('template.html').exists():
  graph['bodies']=bodies
  graph['external']=Path('external.md').read_text()
  graph['report']=Path('report.md').read_text()
  Path('index.html').write_text(Path('template.html').read_text().replace('/*DATA*/',json.dumps(graph,ensure_ascii=False).replace('<','\\u003c')))
  Path('external.html').write_text(Path('index.html').read_text().replace(":'H11',overview=",":'X04',overview="))
 print(len(nodes),len(edges))
write()
