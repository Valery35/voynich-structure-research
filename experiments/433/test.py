from pathlib import Path
import re,random,statistics as st,sys,hashlib
from collections import defaultdict
root=Path(sys.argv[1] if len(sys.argv)>1 else '../phase432')
def read(path,split):
 d={k:{} for k in 'ZBLR'}
 for line in path.read_text().splitlines():
  m=re.match(r'<(f(\d+)([rv]\d?)\.\d+),.(\w\w)>\s*(.*)',line)
  if not m: continue
  addr,f,side,t,x=m.groups();f=int(f)
  if (f==70 and side.startswith('v') or 71<=f<=73) and t=='Lz':k='Z'
  elif 75<=f<=84 and (t in ('Ln','Lt') or t.startswith('P')):k='L' if t.startswith('L') else 'B'
  elif 103<=f<=116 and addr.split('.')[0] not in ('f115r','f116v') and t.startswith('P'):k='R'
  else:continue
  x=re.sub('<[^>]*>','',x).strip()
  d[k][addr]=[w if re.fullmatch('[a-z]+',w) else None for w in re.split('[.,]' if split else r'\.',x)]
 return d
def index(rows,n):
 a=defaultdict(list)
 for addr,ws in rows.items():
  for g in zip(*(ws[i:] for i in range(n))):
   if None not in g:a[g].append(addr)
 return a
def simulate(rows,pairs,rng,N):
 keep=[w[:] for w in rows.values() if any(x in w and y in w for x,y in pairs)]
 for _ in range(N):
  hits=set()
  for w in keep:
   v=[x for x in w if x];rng.shuffle(v)
   z=[v.pop() if x else None for x in w]
   hits.update(pairs.intersection(zip(z,z[1:])))
  yield hits
N=5000
with open('matches.tsv','w') as out:
 print('source','split_comma','class','phrase','Z','bath','R',sep='\t',file=out)
 for name in ['IT2a-n.txt','ZL3b-n.txt']:
  path=root/name;print(name,hashlib.sha256(path.read_bytes()).hexdigest())
  for split in [False,True]:
   d=read(path,split);print('split',split,'lines',[(k,len(v)) for k,v in d.items()])
   for n in [1,2,3]:
    a={k:index(v,n) for k,v in d.items()}
    for k in 'BL':
     common=set(a['Z']).intersection(a[k],a['R'])
     print(k,n,len(a['Z']),len(common),sorted(common) if n>1 or k=='L' else '-')
     for g in sorted(common):print(name,int(split),k,' '.join(g),*(','.join(a[j][g]) for j in ('Z',k,'R')),file=out,sep='\t')
    if n==2:
     pairs=set(a['Z']);rng=random.Random(433)
     observed=len(pairs.intersection(a['B'],a['R']))
     vals=[len(b&r) for b,r in zip(*(simulate(d[j],pairs,rng,N) for j in 'BR'))]
     print('observed, mean, count>=observed, N:',observed,st.mean(vals),sum(v>=observed for v in vals),N)
A,B=[read(root/f,False) for f in ('IT2a-n.txt','ZL3b-n.txt')]
a,b=[{k:index(d[k],1) for k in d} for d in [A,B]]
with open('shared.tsv','w') as out:
 print('EVA','zodiac','bath labels','quire 20',sep='\t',file=out)
 for g in sorted(set(a['L'])&set(b['L'])):
  z=[sorted(set(a[k][g])&set(b[k][g])) for k in 'ZLR']
  if all(z):print(g[0],*map(','.join,z),sep='\t',file=out)
# Follow-up: same line addresses in both transcriptions, independent of order.
shared={r.split('\t')[0] for r in Path('shared.tsv').read_text().splitlines()[1:]}
target={'otal','okedy','okaly'}
for k in 'RZL':
 groups=defaultdict(set)
 for addr,ws in A[k].items():
  if addr not in B[k]:continue
  key=addr if k=='R' else addr.split('.')[0]
  groups[key].update(shared.intersection(ws,B[k][addr]))
 print(k,len(groups),'rows or panels, >=3:',sum(len(v)>=3 for v in groups.values()),'trio:',[x for x,v in groups.items() if target<=v])
 print('at least two of trio:',[(x,sorted(v&target)) for x,v in groups.items() if len(v&target)>=2][:15])
 if k=='R':
  with open('lines.tsv','w') as f:
   print('address','number of distinct shared forms','forms in IT order',sep='\t',file=f)
   for addr,v in groups.items():
    print(addr,len(v),' '.join(w for w in A[k][addr] if w in v) or '-',sep='\t',file=f)
import csv
with open('shared.tsv') as f: refs={r['EVA']:r for r in csv.DictReader(f,delimiter='\t')}
with open('lines.tsv') as f:
 for row in list(csv.reader(f,delimiter='\t'))[1:]:
  if int(row[1])<3:continue
  for k in ('zodiac','bath labels'):
   panels=defaultdict(set)
   for w in row[2].split():
    for ref in refs[w][k].split(','):panels[ref.split('.')[0]].add(w)
   print(row[0],k,[(p,sorted(v)) for p,v in sorted(panels.items()) if len(v)>1])
# Exploratory control, conditional on the positions of shared forms
from itertools import combinations
def edges(k):
 panels=defaultdict(set)
 for w in sorted(refs):
  for ref in refs[w][k].split(','):panels[ref.split('.')[0]].add(w)
 return {p:frozenset(combinations(sorted(v),2)) for p,v in panels.items()}
def pairings(e):
 return {tuple(sorted((a,b))) for i,j in combinations(e,2) for a in e[i] for b in e[j] if not set(a)&set(b)}
z,l=map(lambda k:pairings(edges(k)),['zodiac','bath labels'])
def squares(pairs):
 by=defaultdict(set)
 for a,b in pairs:by[frozenset(a+b)].add((a,b))
 return by
left,right=squares(z),squares(l)
valid={s for s in left.keys() & right.keys() if len(left[s]|right[s])>=2}
from collections import Counter
pages=defaultdict(list)
for addr,ws in A['R'].items():
 for w in dict.fromkeys(ws):
  if w in shared and w in B['R'].get(addr,[]):pages[addr.split('.')[0]].append((addr,w))
def count(seed):
 rng=random.Random(seed);hits=0
 for page in pages.values():
  counts=Counter(a for a,w in page)
  if max(counts.values())<4:continue
  words=[w for a,w in page]
  if seed:rng.shuffle(words)
  rows=defaultdict(set)
  for (a,_),w in zip(page,words):rows[a].add(w)
  hits+=sum(any(frozenset(c) in valid for c in combinations(v,4)) for v in rows.values())
 return hits
observed=count(0)
vals=[count(i) for i in range(1,5001)]
print('possible crossing quartets, observed rows, shuffled >= observed, mean:',len(valid),observed,sum(v>=observed for v in vals),st.mean(vals))
