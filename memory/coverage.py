import json,csv,sqlite3
from pathlib import Path
from xml.etree import ElementTree as ET
import hashlib
g=json.load(open('data/graph.json'))
by={n['id']:n for n in g['nodes']}
def near(h,p):
 return set(e['a'] for e in g['edges'] if e['b']==h and e['a'][0]==p and e['rel']!='запланировано')
rows=[]
for e in g['edges']:
 a,b=e['a'],e['b']
 if a[0]==b[0]=='H':
  ss=sorted(near(a,'S')&near(b,'S'))
  rows.append([a,b,len(ss),' '.join(ss),' '.join(sorted(near(a,'W')&near(b,'W'))),e['note']])
with open('data/coverage.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['a','b','n','stages','external','question']);w.writerows(sorted(rows,key=lambda x:x[2]))
db=sqlite3.connect('astra.sqlite')
assert db.execute('pragma integrity_check').fetchone()==('ok',)
assert db.execute('select count(*) from search where search match ?',('aiin',)).fetchone()[0]>0
assert not db.execute('pragma foreign_key_check').fetchall()
for i in range(1,136):
 n=by[f'S{i:03}']
 assert hashlib.sha256(Path(n['path']).read_text().encode()).hexdigest()==n['digest']
 assert any(e['a']==n['id'] and e['b'].startswith('H') for e in g['edges'])
for n in by.values():
 if n['path']:assert Path(n['path']).exists()
xml=ET.parse('data/astra.graphml')
for k in ['node','edge']:
 assert len(xml.findall('.//{*}'+k))==len(g[k+'s'])
print('OK',len(rows),sum(r[2]==0 for r in rows))
