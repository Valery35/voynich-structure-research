from core import *
T=['cpheor','sheol','cheody']
def qt(p):return meta[p][2] in ['T'+str(i) for i in range(1,7)]
H=[p for p in meta if meta[p][1]=='H']
W=c.defaultdict(c.Counter)
for p,l,(w,),a,b in uni:W[p][w]+=1
N=c.Counter(w for p in H for w in W[p])
f=W['f96r']
print('H',len(H),[p for p in H if all(W[p][w] for w in T)])
print('freq',[(w,f[w],N[w]) for w in f if f[w]>=2 or N[w]<3])
for t in D:
 for a,z in [(1,8),(9,13)]:
  v=[w for (p,l,j),(w,n) in D[t].items() if p=='f96r' and a<=l<=z]
  print(t,a,len(v),[w for w in v if re.search('ai{0,3}n$',w)])
out=[]
for k in range(2,6):
 B=c.defaultdict(set)
 for p,l,w,*_ in common(k):B[p].add(' '.join(w))
 for p,v in B.items():
  if p=='f96r':continue
  for s in sorted(v&B['f96r']):out.append([k,p,*meta[p][:3],s])
save('parallels','size page hand section sheet phrase',out)
print('matches',c.Counter(r[5] for r in out),[r for r in out if qt(r[1])][:10])
def score(a,b):return round(len(a&b)/len(a|b),5)
res=[]
for p in H:
 if p=='f96r':continue
 for m,X in [('all',set()),('minus',set(T+['cpheol','cpheal']))]:
  a=set(f)-X;b=set(W[p])-X
  res.append([m,p,meta[p][0],meta[p][2],score(a,b),len(a&b),' '.join(sorted(a&b))])
for m in ['all','minus']:
 v=sorted([r for r in res if r[0]==m],key=lambda r:-r[4])
 print(m,v[:2],[(i,r) for i,r in enumerate(v,1) if r[1]=='f90v2'])
save('herbal','sample page hand sheet jaccard n shared',res)
rows=[]
for t in D:
 for b in table('bounds'):
  if b['tag']!=t:continue
  p=b['page'];a,z=int(b['start']),int(b['end'])
  if not qt(p):continue
  v=[w for (q,l,j),(w,n) in D[t].items() if q==p and a<=l<=z]
  rows.append([t,p,a,z,*[v.count(w) for w in T],len(v),' '.join(sorted(set(v)&set(f)))])
 A=[r for r in rows if r[0]==t]
 print(t,len(A),c.Counter(tuple(int(bool(x)) for x in r[4:7]) for r in A),[r for r in A if sum(bool(x) for x in r[4:7])>=2 or r[4]])
save('q20','version page start end cpheor sheol cheody n shared',rows)
stats=[]
for h in '12345':
 for w in T+['cpheol','cheodain','cheodaiin','archeody']:
  a=[(p,l,left,right) for p,l,(v,),left,right in uni if v==w and meta[p][0]==h]
  stats.append([h,w,len(a),len(set(p for p,*_ in a)),sum(i[2] for i in a),sum(i[3] for i in a),' '.join(p+'.'+str(l) for p,l,*_ in a)])
save('hands','hand word count pages first last addresses',stats)
print('triples',[(p,l,w[0]) for p,l,w,*_ in common(3) if w[0]==w[1]==w[2] and qt(p)])
B=c.defaultdict(set)
for p,l,w,*_ in common(2):B[p].add(' '.join(w))
V=[p for p in meta if meta[p][1]=='P']
print(V)
joint=[]
for p in H:
 for v in V:
  if 'r' not in v or v.replace('r','v') not in V:continue
  r=B[p]&B[v];s=B[p]&B[v.replace('r','v')]
  if r and s:joint.append([p,v,' / '.join(sorted(r)),' / '.join(sorted(s))])
print('joint',len(joint),[r for r in joint if r[1]=='f100r'])
save('joint','page recto phrases_r phrases_v',joint)
for t in D:
 for n in [2,3]:
  A=windows(t,n);X={w for p,l,w,*_ in A if p=='f96r'}
  print(t,n,[(p,l,w) for p,l,w,*_ in A if p!='f96r' and w in X and (n==3 or qt(p) or p in V)])
for w in ['sheol','cheody']:
 print(w,[(p,l,j,n) for (p,l,j),(v,n) in D['IT'].items() if v==w and qt(p) and (j<=2 or j==n)])
pos=[]
for t in D:
 for w in T[1:]:
  for s in ['ALL',*['T'+str(i) for i in range(1,7)]]:
   a=[(j,n) for (p,l,j),(v,n) in D[t].items() if v==w and qt(p) and s in ['ALL',meta[p][2]]]
   pos.append([t,w,s,len(a),sum(j<=2 for j,n in a),sum(j==n for j,n in a)])
save('positions','t word sheet n early last',pos)
print('at least 3', [r for r in joint if ' / ' in str(r)])
