from review import *
import numpy as np
from difflib import SequenceMatcher
def loadve(p):
 d,ws=json.load(open('ve/'+p+'.json'));return [d[v[0]][0] for v in ws],np.load('work/'+p+'.npy').tolist()
def link(p):
 v,b=loadve(p);a=[];kids=[]
 for k,(t,s) in I.items():
  if k[0]!=p:continue
  for w in re.split(r'[.,]|<->',clean(s)):
   if w:a.append(w);kids.append(k)
 r=SequenceMatcher(None,a,v,autojunk=False);M={};bad=[]
 for e,x,y,l,h in r.get_opcodes():
  if e=='equal' or y-x==h-l:
   for j in range(h-l):M[l+j]=kids[x+j]
  elif len(set(kids[x:y]))==1:
   for j in range(l,h):M[j]=kids[x]
  else:bad.append([x,y,l,h,kids[x:x+1],kids[y-1:y],a[x:y][:5],v[l:h][:5]])
 return M,bad,r.ratio(),v,b
if __name__=='__main__':
 for p in u:
  M,bad,r,v,b=link(p);print(p,round(r,3),len(v)-len(M),len(bad),str(bad)[:143])
def collect(p):
 M,bad,r,v,b=link(p)
 return {k:[(j,v[j],b[j]) for j in M if M[j]==k] for k in blocks if k[0]==p}
def exact(p):
 R=collect(p);vs,b=loadve(p)
 if p=='75v':
  for n,a,c in [(57,349,353),(58,353,355),(59,355,358)]:R[p,n]=[(j,vs[j],b[j]) for j in range(a,c)]
 if p=='76v':R[p,27]=[w for w in R[p,27] if w[0]!=257]
 return R
