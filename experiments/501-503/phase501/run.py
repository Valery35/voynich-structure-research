from data import *
import json,types,hashlib,multiprocessing as mp,sys
M=Path('model') if Path('model').exists() else Path('../phase500')
for lst,root in [('inputs.sha256',Path('.')),('model.sha256',M)]:
 for line in Path(lst).read_text().splitlines():
  sha,f=line.split();assert hashlib.sha256((root/f).read_bytes()).hexdigest()==sha
rx=re.compile('(qo|o)?([ktl][a-z]+)')
def source(file,start,stop):
 s=(M/file).read_text();return s[s.index(start):s.index(stop)]
def change(s):
 key='                ligne.append(w); ecrits.append(w)'
 assert s.count('\n'+key)==1
 return s.replace('\n'+key,'\n                if ligne: w = agree(ligne[-1],w)\n'+key)
def module(s,**kw):
 env=dict(random=random,collections=collections,re=re,**kw);exec(s,env);return types.SimpleNamespace(**env)
F1=module(change(source('fabriquer.py','RETOUCHES =','def section(')))
F3=module(source('fabriquer3.py','SIGNES =','F1.retoucher'))
F6=module(change(source('fabriquer4.py','SIGNES =','def mesurer')),F1=F1,F3=F3)
R={ver:json.loads((M/file).read_text()) for ver,file in [(1,'REGLAGES.json'),(6,'REGLAGES6_A.json')]}
def corpus(v):
 lang={m[1]:m[2] for m in re.finditer(r'^<(f\w+)>.*?\$L=(\w)',Path('../phase432/'+v+'-n.txt').read_text(),re.M)}
 pages={}
 for line,rs in itertools.groupby(read(v),key=lambda r:r[3]):
  r=list(rs);f=line.split('.')[0];w,h,t,l,i,p,*_=r[0]
  if f in lang and lang[f] in 'AB':pages.setdefault((lang[f],t,h,f),[]).append((p,[z[0] for z in r]))
 return pages
def events(page):
 for p,w in page:
  for a,b in zip(w,w[1:]):
   m=rx.fullmatch(b)
   if ok(a) and m:yield a[-1],m[2][0],m[1] or '-'
def learn(pages):
 c=collections.defaultdict(C)
 for page in pages:
  for a,k,o in events(page):
   for key in ['*',a,(a,k)]:c[key][o]+=1
 return c
def dist(c,a,k,level):
 probs=[1/3]*3
 for key,prior in list(zip(['*',a,(a,k)],[3,15,20]))[:level]:
  x=c.get(key,{});n=sum(x.values())
  probs=[(x.get(t,0)+prior*p)/(n+prior) for t,p in zip(['-','o','qo'],probs)]
 return probs
def rule(c,mode,seed):
 rnd=random.Random(seed+50001);cache={}
 def agree(a,b):
  if mode=='orig':return b
  m=rx.fullmatch(b)
  if not m:return b
  key=(a[-1],m[2][0])
  if key not in cache:cache[key]=dist(c,*key,{'flat':1,'common':2,'end':2,'fine':3}[mode])
  x,y,z=cache[key];u=rnd.random()
  return ('' if u<x else 'o' if u<x+y else 'qo')+m[2]
 return agree
def prepare(train,ver):
 freq=C();roles=collections.defaultdict(C)
 for page in train:
  for para,w in page:
   for j,b in enumerate(w):
    if not ok(b):continue
    freq[b]+=1
    if len(w)>1 and j<len(w)-1:roles[('paragraphe' if para else 'debut') if not j else 'ordinaire'][F3.SIGNES.findall(b)[0]]+=1
 reserve=freq.most_common(R[ver]['reserve']);fo=roles['ordinaire'];no=sum(fo.values());marks={}
 for role in ['paragraphe','debut']:
  f=roles[role];n=sum(f.values());marks[role]={s:f[s]/n-fo[s]/no for s in f if f[s]/n-fo[s]/no>.01}
 return reserve,marks
def metrics(pages):
 c=C();freq=C();tri=C()
 for page in pages:
  prev=None
  for p,w in page:
   freq.update(x for x in w if ok(x))
   for j,b in enumerate(w):
    if not ok(b):continue
    if j and ok(w[j-1]):
     a=w[j-1];c['pairs']+=1;c['dup']+=int(a==b)
     if j>=2 and ok(w[j-2]):tri[tuple(w[j-2:j+1])]+=1
    elif j==0 and prev and ok(prev) and not p:a=prev
    else:continue
    m=rx.fullmatch(b)
    if m:
     tag='W' if j else 'L'
     c[tag,a[-1],m[1] or '-']+=1
     if j:c['eligible']+=1
   prev=w[-1]
 def rate(e,tag='W',q=False):
  x,y,z=[c[tag,e,t] for t in ['-','o','qo']]
  return (z/(y+z) if y+z else None) if q else ((y+z)/(x+y+z) if x+y+z else None)
 def delta(x,y):return x-y if x!=None and y!=None else None
 return [c['eligible'],delta(rate('n'),rate('l')),delta(rate('r'),rate('l')),delta(rate('y',q=True),rate('n',q=True)),delta(rate('n'),rate('n','L')),c['dup']/max(c['pairs'],1),sum(n==1 for n in freq.values())/sum(freq.values()),sum(n for n in tri.values() if n>=2)/max(1,sum(tri.values())),*[rate(a) for a in 'nlry'],rate('n','L')]
names='eligible n_l r_l q_y_n n_line_drop doubles singleton_tokens repeated_trigrams n l r y n_across'
P=corpus('ZL3b');bifs=sorted({t for L,t,h,f in P});random.Random(501).shuffle(bifs)
fold={t:i%5 for i,t in enumerate(bifs)}
cases={}
for k in range(5):
 alltrain=[p for (_,t,_,_),p in P.items() if fold[t]!=k];common=learn(alltrain)
 for L in 'AB':
  train=[p for (l,t,_,_),p in P.items() if l==L and fold[t]!=k]
  test={key:p for key,p in P.items() if key[0]==L and fold[key[1]]==k}
  if test:cases[k,L]=(common,learn(train),test,{v:prepare(train,v) for v in R})
def gather(corp):
 for g in ['A','B','H1','H2','H3','H4','H5','A3','B3']:
  pages=[p for (l,t,h,f),p in corp.items() if g in [l,'H'+h,l+h]]
  if pages:yield [g,*metrics(pages)]
def simulate(args):
 ver,mode,seed=args;out={}
 for (k,L),(common,c,test,pools) in cases.items():
  reserve,marks=pools[ver];n=seed+k*1000+10000*(L=='B')
  F=F1 if ver==1 else F6
  F.fabriquer.__globals__['agree']=rule(common if mode=='common' else c,mode,n)
  mep=[[(len(w),p) for p,w in page] for page in test.values()]
  if ver==1:fake=F.fabriquer([[j for j,p in page] for page in mep],reserve,R[ver],n)
  else:
   F3.CHAINE.clear();F3.CHAINE.update(F3.apprendre(reserve))
   fake=F.fabriquer(mep,reserve,R[ver],marks,n)
  for (key,page),gen in zip(test.items(),fake,strict=True):
   out[key]=[(para,[b if ok(a) else '?' for a,b in zip(w,z,strict=True)]) for (para,w),z in zip(page,gen,strict=True)]
 assert len(out)==len(P)
 return [[ver,mode,seed,*r] for r in gather(out)]
if __name__=='__main__':
 save('observed','version group '+names,[[v,*r] for v in ['ZL3b','IT2a'] for r in gather(corpus(v))])
 save('folds','currier bifolium hand page fold',[[l,t,h,f,fold[t]] for l,t,h,f in P])
 with mp.Pool(4) as pool:
  rows=[]
  for j,part in enumerate(pool.imap(simulate,itertools.product([6,1],['orig','flat','common','end','fine'],range(501,513)))):
   rows.extend(part)
   if j%12==11:save('runs','ver mode seed group '+names,rows);print(j+1,flush=True)
