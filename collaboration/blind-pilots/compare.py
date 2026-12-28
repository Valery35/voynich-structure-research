"""After both freezes only. Run python compare.py R first.csv second.csv or replace R with I."""
import csv,json,sys,itertools,hashlib,re
from collections import Counter
from pathlib import Path
t=sys.argv[1]
assert t in ('R','I') and len(sys.argv)>3
page=Path(t+'.html').read_text()
key=Path(t+'.key')
assert hashlib.sha256(key.read_bytes()).hexdigest() in page
groups={k:(g,p) for k,g,p,*_ in [json.loads(x) for x in key.read_text().splitlines()[1:]]}
fields=dict(json.loads(re.search('fields=(.*?),sec=',page).group(1)))
readers={}
for file in sys.argv[2:]:
 rows=list(csv.DictReader(open(file,encoding='utf-8-sig')))
 a={r['card']:r for r in rows}
 assert len(rows)==len(groups) and a.keys()==groups.keys()
 assert all(r[k] in opts.split() for r in rows for k,opts in fields.items())
 readers[file]=a
 print(file,hashlib.sha256(Path(file).read_bytes()).hexdigest())
for strict in [False,True]:
 print('Exclude recognition and unsure',strict)
 def keep(a,k):return not strict or a[k]['recognized']=='no'
 for name,a in readers.items():
  print(name)
  for f in fields:print(f,'NA',sum(a[k][f]=='NA' and keep(a,k) for k in a))
  if t=='R':
   for g in 'ABZ':
    print(g,dict(Counter(a[k]['impression'] for k in a if groups[k][0]==g and keep(a,k))))
  else:
   v={(g,p):a[k]['revision'] if keep(a,k) else 'excluded' for k,(g,p) in groups.items()}
   print('flag / comparison',Counter((v['flag',p],v['comparison',p]) for p in set(p for g,p in groups.values())))
 for (x,a),(y,b) in itertools.combinations(readers.items(),2):
  print(x,y)
  for f in fields:
   z=[a[k][f]==b[k][f] for k in a if keep(a,k) and keep(b,k) and 'NA' not in (a[k][f],b[k][f])]
   print(f,sum(z),len(z))
