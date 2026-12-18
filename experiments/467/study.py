from base import *
Path('null.txt').write_text('')
from itertools import permutations
def grams(w):return {w[i:i+4] for i in range(len(w)-3)}
def norm(w):return re.sub('e+','e',w.removeprefix('q'))
def near(a,b):
 if len(a)>len(b):return near(b,a)
 if len(a)==len(b):return sum(x!=y for x,y in zip(a,b))<=1
 return any(b[:i]+b[i+1:]==a for i in range(len(b)))
tests={'exact':lambda a,b:a==b,'q':lambda a,b:a==b or 'q'+a==b,'qe':lambda a,b:norm(a)==norm(b),'part':lambda a,b:a in b,'edit':near}
out=[];matches=[];tabs=[];pics=[];refs=[];controls=[];corpus=[];motif=[];lines=[]
for code in ['ZL3b','IT2a']:
 L=list(load(code,False,'L'));P=list(load(code))
 d={l:''.join(w) for s,h,t,l,w,b,e in L}
 A=[d['f77r.'+str(i)] for i in range(2,8)]
 B=[d['f75v.'+str(i)] for i in range(52,57)]
 for s,h,t,l,w,b,e in L:
  if l.startswith(('f77r.','f75v.')):refs.append((code,l,' '.join(w)))
 pages=defaultdict(list)
 for s,h,t,l,w,b,e in P:
  page=l.split('.')[0]
  if s=='B':pages[page]+= [(l,x) for x in w if ok(x)]
  if page=='f77r':lines.append([code,l,' '.join(w)])
  for i in range(len(w)-1):
   if ' '.join(w[i:i+2]) in ['qokeedy qotedy','otedy qotedy','qokeedy qokeedy','qotedy qotedy']:motif.append([code,s,h,t,l,i+1,' '.join(w[i:i+2]),' '.join(w)])
 for h in '12345':
  F=Counter(x for s,j,t,l,w,b,e in P if j==h and t!='M3' for x in w if ok(x))
  for a in A:corpus.append([code,h,a,sum(F.values()),F[a],F['q'+a],sum(v for k,v in F.items() if a in k)])
 blocks=[[x for x in pages['f77r'] if i<=int(x[0].split('.')[1])<=j] for i,j in [(9,24),(25,37),(38,48)]]
 for name,test in tests.items():
  mat=[]
  for a in A:
   row=[]
   for k,g in enumerate(blocks):
    hits=[(l,x) for l,x in g if test(a,x)]
    row.append(len(hits))
    matches.extend([code,name,a,k+1,l,x] for l,x in hits)
   mat.append(row);out.append([code,name,a,*row])
  scores=[sum(mat[i][k//2]>0 for k,i in enumerate(p)) for p in permutations(range(6))]
  tabs.append([code,name,scores[0],scores[-1],max(scores),scores.count(max(scores))])
 for page,g in pages.items():
  for src,labels in [('77',A),('75',B)]:
   for name in ['exact','q','qe']:
    hits=[a for a in labels if any(tests[name](a,x) for l,x in g)]
    controls.append([code,page,len(g),src,name,len(hits),' '.join(hits)])
 R=[d['f77r.'+str(i)] for i in (1,8,49,50)]
 for a in A:
  for r in R:pics.append([code,a,r,' '.join(sorted(grams(a)&grams(r)))])
 pool=defaultdict(list)
 for s,h,t,l,w,b,e in L:
  x=''.join(w)
  if s=='B' and t!='M3' and ok(x):pool[len(x)].append(x)
 rng=random.Random(467)
 def draw(group):
  return sum([rng.sample(pool[n],m) for n,m in Counter(map(len,group)).items()],[])
 def score(X,Y):return sum(bool(set.union(*map(grams,X))&grams(y)) for y in Y)
 for side in ['A','R']:
  vals=Counter(score(draw(A),R) if side=='A' else score(A,draw(R)) for i in range(20000))
  print(code,side,score(A,R),vals,{k:len(pool[k]) for k in set(map(len,A+R))})
  # log both controls
  with open('null.txt','a') as f:print(code,side,score(A,R),vals,{k:len(pool[k]) for k in set(map(len,A+R))},file=f)
for name,data,header in [('matrix',out,'source test label I II III'),('hits',matches,'source test label block line word'),('pairs',tabs,'source test forward reverse best n_best'),('picture',pics,'source label margin shared4'),('pages',controls,'source page n labels test count forms'),('labels',refs,'source line text'),('hands',corpus,'source hand label n exact qplus contains'),('motif',motif,'source section hand sheet line pos pair text'),('lines',lines,'source line text')]:save(name,data,header)
rows=[]
for code in ['ZL3b','IT2a']:
 L={l:''.join(w) for s,h,t,l,w,b,e in load(code,False,'L')}
 for page,ids in [('f77r',[2,3,4,5,6,7,1,8,49,50]),('f75v',list(range(50,57)))]:
  X=[L[page+'.'+str(i)] for i in ids]
  for n in (3,4,5):
   links=[{j for j,y in enumerate(X) if i!=j and any(x[k:k+n] in y for k in range(len(x)-n+1))} for i,x in enumerate(X)]
   print(code,page,n,[(ids[i],ids[j]) for i,a in enumerate(links) for j in a if j>i])
   if page=='f77r':
    def count(S):return sum(i not in S and bool(set(S)&a) for i,a in enumerate(links))
    dist=Counter(count(S) for S in itertools.combinations(range(10),6))
    rows.append([code,n,count(range(6)),sum(v for k,v in dist.items() if k>=count(range(6))),210])
save('split',rows,'source length observed at_least total')
balance=[]
for code in ['ZL3b','IT2a']:
 C=[Counter(x for l,a in g for x in a if ok(x)) for h,t,g in pars(load(code)) if g[0][0].startswith('f77r.')]
 sizes=[sum(c.values()) for c in C]
 for x in sorted(set.union(*(set(c) for c in C))):
  v=[c[x] for c in C]
  p=math.prod(math.comb(n,k) for n,k in zip(sizes,v))/math.comb(sum(sizes),sum(v))
  balance.append([code,x,*v,*sizes,p])
  if len(set(v))==1 or x=='qokeedy':print(code,x,v,p)
save('balance',balance,'source word I II III n1 n2 n3 probability_of_exact_vector')
