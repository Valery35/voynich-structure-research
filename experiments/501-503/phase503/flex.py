import model
from model import *
def frames(pages):
 d=index(pages);f=collections.defaultdict(list)
 for (a,b,c),r in d.items():
  f[a,c].extend([b]*len(r))
 return f
banks={}
for (k,L) in cases:
 f=frames({key:p for key,p in P.items() if key[0]==L and fold[key[1]]!=k})
 for mode in ['slot','learnslot']:
  patterns=[(a,c) for a,b,c in fixed] if mode=='slot' and L=='B' else []
  if mode=='learnslot':patterns=[(a,c) for a,b,c in pools503['blind3',k,L]]
  banks[mode,k,L]=[(a,f[a,c],c) for a,c in patterns if f[a,c]]
class Slot(Formula):
 def take(self,left,w,agree):
  if left>=3 and self.pool and self.r2.random()<self.rate:
   self.used+=1
   a,values,c=self.r2.choice(self.pool)
   return a,self.r2.choice(values),c
  return blocks.Memory.take(self,left,w,agree)
def worker(args):
 model.Formula=Slot;model.choose=lambda m,k,L:banks[m,k,L]
 return one(args)
if __name__=='__main__':
 rr=[]
 with mp.Pool(4) as pool:
  for rows in pool.imap(worker,[(m,8,3,s) for m in ['slot','learnslot'] for s in range(701,713)]):rr+=rows
 save('flex',' '.join(readcsv('runs')[0]),[row+['']*(19-len(row)) for row in rr])
