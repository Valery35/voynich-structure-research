from base import *
labels=set(re.findall(r'^<(f\w+)>.*?\$I=P',open('ZL3b-n.txt',encoding='latin1').read(),re.M))
allp=[l for l in Z if l[0]in labels]
print('pharm',len(labels),len(allp),Counter(Z[l][0]for l in allp))
rows=[]
for l in allp:
 for w in sorted(bag([l])):
  rows.append([*l,Z[l][0],w,' '.join(name(pp[i]) for i,j in sorted(P) if w in X[i]&Y[j])])
write('pharmacy','panel line type word sharedWith',rows)
for f in ['L','P']:
 v={r[3]for r in rows if r[2].startswith(f)}
 print(f,len(v),len([i for i,j in P if v&X[i]&Y[j]]))
 for i,j in sorted(P):
  if i in (p40,p40+1)or name(pp[i])=='f90v1.7-11':
   print(name(pp[i]),K[j],[(w,len([r for r in rows if r[3]==w and r[2].startswith(f)]))for w in sorted(v&X[i]&Y[j])])
 print('rare',[(r[:4])for r in rows if r[2].startswith(f) and r[3] in {'tshol','arody','chetar','oldy','oraiin','taraiin','otain','qokey','yteody','okeeol','oeey'}][:30])
g=h[H.index('f40v')]
def trial(tag,parts,qq=q,d=None):
 p=pp[:p40]+parts+pp[p40+2:];M,R,S,sel=calc(p,d,qq)
 for i in range(p40,p40+len(parts)):
  print(tag,name(p[i]),K[M[i].argmax()],[(R[i,j].item(),S[i,j].item())for j in js])
for d,n in [(None,'both'),(Z,'ZL'),(I,'IT')]:trial(n,[g[:12],g[12:18],g[18:]],d=d)
trial('whole',[g])
for k in (18,19,20):
 qq=q.copy();qq[js[1]]=[('f116r',i)for i in range(18,k+1)]
 trial('end'+str(k),[g[:12],g[12:]],qq=qq)
qq=q.copy();qq[js[1]]=[('f116r',i)for i in range(18,31)];trial('para',[g[:12],g[12:]],qq=qq)
z=[]
for k in range(1,len(g)):
 p=pp[:p40]+[g[:k],g[k:]]+pp[p40+2:];M,R,S,sel=calc(p)
 z.append([k,*[u for i,j in zip([p40,p40+1],js)for u in [R[i,j],S[i,j],K[M[i].argmax()]]]])
write('splits','cut firstStar firstBlock firstWinner secondStar secondBlock secondWinner',z)
print('cuts',[r[0]for r in z if r[1]==r[2]==r[4]==r[5]==1])
for ls in pp:
 for l in ls:
  if all(tokens(l,d)[0]=='tshol'for d in (I,Z)):
   print('tshol',l,name(ls),l in both,sorted(bag([l])&bag(q[js[0]])),K[m[pp.index(ls)].argmax()],(pp.index(ls),m[pp.index(ls)].argmax()) in P)
print('L txt',[(r[0],r[1],r[3])for r in rows if r[2].startswith('L') and r[3] in set.union(*[X[p40+k]&Y[j]for k,j in enumerate(js)])])
