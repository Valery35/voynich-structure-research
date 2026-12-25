from readq import *
from difflib import SequenceMatcher
def differences(k):
 a,b=[clean(X[k][1]).replace(',','.') for X in (Z,I)]
 for e,l,r,u,v in SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
  if e=='replace' and {a[l:r],b[u:v]}=={'c','s'} and a[r:r+1]==b[v:v+1]=='h':yield l,a[max(l-6,0):r+9],b[max(u-6,0):v+9]
if __name__=='__main__':
 for k in Z:
  for x in differences(k):print(*k,*x)
 print(C.Counter((t[1],clean(s)==clean(I[k][1])) for k,(t,s) in Z.items()))
