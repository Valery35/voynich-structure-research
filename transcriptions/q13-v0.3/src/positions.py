from link import *
from difflib import SequenceMatcher
abc='-abcdefghijklmnopqrstuvwxyz'
def align(w,P):
 seq=np.zeros(2*len(w)+1,int);seq[1::2]=[abc.index(c) for c in w]
 p=np.log(P[:,seq]+1e-8);D=p[0].copy();D[2:]=-1e8
 penalty=np.where((seq!=0)&(seq!=np.roll(seq,2)),0.,-1e8)
 prev=[]
 for row in p[1:]:
  alt=np.stack([D,np.r_[-1e8,D[:-1]],np.r_[-1e8,-1e8,D[:-2]]+penalty])
  D=alt.max(0)+row;prev.append(alt.argmax(0))
 j=len(seq)-1-int(D[-2]>D[-1]);back=[j]
 for step in prev[::-1]:j-=step[j];back.append(j)
 return np.array(back[::-1]),max(D[-2:])
def coords(w,P,box):
 x,y,a,b=box;h=b-y;path,score=align(w,P)
 tscale=(a-x+7)/min(92,max(15,round((a-x+7)*.47)))
 X=[];conf=[]
 for j,c in enumerate(w):
  ix=np.flatnonzero(path==2*j+1)
  if not len(ix):return list(np.linspace(x,a,len(w)+2)[1:-1].astype(int)),[0]*len(w)
  X.append(int(round(x-3+ix.mean()*4*tscale)));conf.append(round(float(P[ix,abc.index(c)].max()),4))
 return X,conf
def getmaps(s,t):
 M={}
 for a,b,n in SequenceMatcher(None,s,t,autojunk=False).get_matching_blocks():
  for j in range(n):M[a+j]=b+j
 return M
def marks():
 for p in u:
  P=np.load('work/'+p+'.probs.npy')
  for k,it in exact(p).items():
   for j,w,b in it:
    X,cf=coords(w,P[j],b)
    for m in re.finditer('[cs]h',w):
     l=m.start();v=w[:l]+('s' if w[l]=='c' else 'c')+w[l+1:]
     delta=(align(w,P[j])[1]-align(v,P[j])[1])*(1 if w[l]=='s' else -1)
     yield k,j,l,w,b,X[l],X[l+1],float(delta)
if __name__=='__main__':
 import pickle
 L=list(marks());pickle.dump(L,open('work/marks','wb'))
 print(len(L),C.Counter((w[l],delta>0) for k,j,l,w,b,x,r,delta in L))
