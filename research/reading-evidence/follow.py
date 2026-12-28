from base import *
r=[]
for w in ('otar','arody','chetar'):
 for l in sorted(set(Z)|set(I)):
  a,b=[tokens(l,d).count(w)for d in [Z,I]]
  if a+b:r.append([w,*l,a,b,min(a,b)])
write('occurrences','form panel line ZL IT agreed',r)
rows=[]
for i,j in sorted(P):
 for k,ls in enumerate([pp[i],q[j]]):
  for l in ls:
   x=X.copy();y=B.copy();(y if k else x)[j if k else i]=bag([t for t in ls if t!=l])
   M,F,G,sel=ranks(x,y)
   rows.append([name(pp[i]),K[j],*l,F[i,j],G[i,j],int((i,j)in sel)])
write('omitLine','herbal star removedPanel removedLine rankStar rankHerbal mutual',rows)
for i,j in sorted(set((r[0],r[1])for r in rows)):
 a=[r for r in rows if r[:2]==[i,j]];print(i,j,len(a),sum(r[-1] for r in a),[r[2:4]for r in a if not r[-1]])
