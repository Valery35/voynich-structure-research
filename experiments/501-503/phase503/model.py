from base import *
import blocks
class Formula(blocks.Memory):
 def __init__(self,*args):
  super().__init__(*args)
  self.r2=random.Random(args[-1]+160000);self.used=0
 def take(self,left,w,agree):
  if left>=3 and self.pool and self.r2.random()<self.rate:
   self.used+=1
   return self.r2.choice(self.pool)
  return super().take(left,w,agree)
def vocabulary():
 for k,L in cases:
  tr=index({key:p for key,p in P.items() if key[0]==L and fold[key[1]]!=k})
  for m in ['blind2','blind3','blindtop']:
   count={a:len({x[0][1] for x in r}) for a,r in tr.items()}
   pool=sorted(a for a,n in count.items() if n>=(3 if m=='blind3' else 2))
   if m=='blindtop':
    random.Random(305+k).shuffle(pool);pool=sorted(pool,key=lambda a:-count[a])[:12]
   yield (m,k,L),pool
pools503=dict(vocabulary())
def choose(m,k,L):
 if m in ['orig','group']:return []
 if m=='fixed':return fixed if L=='B' else []
 if m=='both12':return fixed
 if m=='rotate':return [(a[0],fixed[(i+2)%12][1],fixed[(i+5)%12][2]) for i,a in enumerate(fixed)] if L=='B' else []
 return pools503[m,k,L]
def make(args):
 mode,p,rate,seed=args;size=4
 out={};cnt=C()
 for k in range(5):
  for L in ('AB' if (seed+k)%2==0 else 'BA'):
   if (k,L) not in cases:continue
   common,c,test,pools=cases[k,L];reserve,marks=pools[6];n=seed+k*1000+10000*(L=='B')
   if mode!='both' or L==('A' if (seed+k)%2==0 else 'B'):bank=Formula(mode,size,p/1000,n+80000)
   start=bank.count
   bank.pool=choose(mode,k,L);bank.rate=rate/1000
   G.fabriquer.__globals__.update(agree=rule(c,'orig' if mode=='orig' else 'end',n),memory=bank)
   F3.CHAINE.clear();F3.CHAINE.update(F3.apprendre(reserve))
   mep=[[(len(w),para) for para,w in page] for page in test.values()]
   fake=G.fabriquer(mep,reserve,R[6],marks,n)
   cnt[L]+=bank.count-start
   cnt[L+"f"]+=bank.used
   for (key,page),gen in zip(test.items(),fake,strict=True):
    out[key]=[(para,[b if ok(a) else '?' for a,b in zip(w,z,strict=True)]) for (para,w),z in zip(page,gen,strict=True)]
 assert len(out)==len(P)
 return out,cnt
G=blocks.G
def measures(pages):
 dx={}
 for L in 'AB':
  sub=subset(pages,L);d=index(sub);dx[L]=d
  rep={a:r for a,r in d.items() if len(r)>=2}
  multi={a:r for a,r in rep.items() if len(r)>=3}
  def cross(r):return len({x[0][2] for x in r})>1
  quad=C(a for page in sub.values() for a,*_ in items(page,4))
  yield [L,len(rep),sum(map(len,rep.values())),len(multi),sum(map(cross,multi.values())),sum(len(r) for r in rep.values() if cross(r)),sum(len(d.get(a,[])) for a in fixed),len(set(multi)&set(fixed)),sum(n for n in quad.values() if n>1),metrics(sub.values())[1],*[sum(n for n in C(a for a,r in d.items() for x in r if x[0][2]==h).values() if n>=2) for h in '123']]
 yield ['AB',len(dx['A'].keys()&dx['B'].keys()),sum(len(dx['A'][a])+len(dx['B'][a]) for a in dx['A'].keys()&dx['B'].keys())]
def one(args):
 out,cnt=make(args)
 return [[*args,cnt[r[0]],cnt[r[0]+'f'],*r] for r in measures(out)]
spec=[('orig',0,0),('group',10,0),('fixed',10,2),('both12',10,2),('rotate',10,2),('blind2',10,2),('blind3',10,2),('blindtop',10,2),('fixed',8,3),('blind3',8,3)]
if __name__=='__main__':
 rr=[[v,0,0,0,0,0,*r] for v in ['ZL3b','IT2a'] for r in measures(corpus(v))]
 save('training','mode fold group phrase',[[m,k,L,' '.join(a)] for (m,k,L),pool in pools503.items() for a in pool])
 with mp.Pool(4) as pool:
  for i,r in enumerate(pool.imap(one,[(m,p,f,b) for m,p,f in spec for b in range(701,713)])):
   rr+=r
   if i%12==11:
    save('runs','model copy_rate insert_rate seed copies inserts group repeated_types repeated_tokens multi cross_multi cross_tokens fixed_tokens fixed_multi quad_tokens n_l H1 H2 H3',[row+['']*(19-len(row)) for row in rr]);print(i+1,flush=True)
