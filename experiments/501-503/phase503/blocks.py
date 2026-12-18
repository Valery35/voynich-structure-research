from scan import *
from run import *
def generator():
 s=change(source('fabriquer4.py','SIGNES =','def mesurer'))
 s=s.replace('for lignes in mep:', 'for lignes in mep:\n        memory.page()')
 s=s.replace('            page.append(ligne)','            page.append(ligne)\n            memory.add(ligne)')
 s=s.replace('                j = len(ligne);', '''                chunk=memory.take(n-len(ligne),ligne,agree)
                if chunk:
                    ligne.extend(chunk)
                    ecrits.extend(chunk)
                    modele.extend([False]*len(chunk))
                    fil=None
                    continue
                j = len(ligne);''')
 return module(s,F1=F1,F3=F3)
G=generator()
class Memory:
 def __init__(self,mode,size,prob,seed):
  self.mode,self.size,self.prob,self.r=mode,size,prob,random.Random(seed)
  self.bank=[];self.count=0
 def page(self):
  if self.mode=='local':self.bank=[]
 def add(self,w):
  if self.prob:self.bank.extend(tuple(w[i:i+self.size]) for i in range(len(w)-self.size+1))
 def take(self,left,w,agree):
  if left<self.size or not self.bank or self.r.random()>=self.prob:return
  src=self.r.choice(self.bank);self.count+=1
  if self.mode=='exact':return src
  for i in range(10):
   a=F3.retoucher(src[0],self.r)
   if w:a=agree(w[-1],a)
   if a and a!=src[0]:return (a,)+src[1:]
  return ('o'+src[0],)+src[1:]
def make(args):
 mode,size,p,seed=args
 out={};cnt=C()
 for k in range(5):
  for L in ('AB' if (seed+k)%2==0 else 'BA'):
   if (k,L) not in cases:continue
   common,c,test,pools=cases[k,L];reserve,marks=pools[6];n=seed+k*1000+10000*(L=='B')
   if mode!='both' or L==('A' if (seed+k)%2==0 else 'B'):bank=Memory(mode,size,p/1000,n+80000)
   start=bank.count
   G.fabriquer.__globals__.update(agree=rule(c,'orig' if mode=='orig' else 'end',n),memory=bank)
   F3.CHAINE.clear();F3.CHAINE.update(F3.apprendre(reserve))
   mep=[[(len(w),para) for para,w in page] for page in test.values()]
   fake=G.fabriquer(mep,reserve,R[6],marks,n)
   cnt[L]+=bank.count-start
   for (key,page),gen in zip(test.items(),fake,strict=True):
    out[key]=[(para,[b if ok(a) else '?' for a,b in zip(w,z,strict=True)]) for (para,w),z in zip(page,gen,strict=True)]
 assert len(out)==len(P)
 return out,cnt
def score(args):
 out,cnt=make(args);r,_=scan(out,'gen')
 return [[*args,*a[1:]] for a in r],[[*args,cnt[g],*row] for row in gather(out) if (g:=row[0]) in 'AB']
spec=[('orig',0,0),('end',0,0),('local',4,10),('group',3,10),('group',4,5),('group',4,10),('group',4,15),('group',5,5),('group',6,5),('exact',3,10),('both',4,10)]
def execute(spec,tag,seeds):
 rr=[];ss=[]
 with mp.Pool(4) as pool:
  for i,(r,s) in enumerate(pool.imap(score,[(*a,b) for a in spec for b in seeds])):
   rr+=r;ss+=s
   if (i+1)%len(seeds)==0:
    save('runs'+tag,'mode size per1000 seed '+header.split(' ',1)[1],rr)
    save('checks'+tag,'mode size per1000 seed blocks group '+names,ss);print(i+1,flush=True)
if __name__=='__main__':execute(spec,'',range(501,513))
