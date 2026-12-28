from base import *
labels=set(re.findall(r'^<(f\w+)>.*?\$I=P',open('ZL3b-n.txt',encoding='latin1').read(),re.M))
allp=[l for l in Z if l[0]in labels and Z[l][0].startswith('L')]
for pair in [{'otar','arody'},{'chetar','arody'},{'oldy','taraiin'},{'oldy','okaiin'},{'otar','chetar'}]:
 print(pair,[K[i] for i,v in enumerate(B)if pair<=v],[name(pp[i]) for i,v in enumerate(X) if pair<=v], [l for l in Z if pair<=bag([l])][:10])
for l in allp:
 v=bag([l])
 if len(v)>1 and any(v<=b for b in B):print(l,v,sum(v<=b for b in B))
print('L',len(allp),sum(len(bag([l]))>1 for l in allp))
for l in [('f40v',19),('f116r',19),('f107v',26),('f107v',27)]:
 print(l,[(w,sum(w in x for x in X),sum(w in b for b in B)) for w in sorted(bag([l])) if w in set.union(*[X[p40+k]&Y[j]for k,j in enumerate(js)])])
print('all pages',Counter(c for c in Counter(pp[i][0][0]for i,j in P).values()))
for i in [p40,p40+1]:
 print('bigrams',common_edges(pp[i])&common_edges(q[js[i-p40]]))
for l in [('f11r',1),('f20v',5),('f23r',6),('f23v',6),('f50r',3)]:print(l,bag([l]))
for l in allp:
 v=bag([l])
 if len(v)>1: print('label',l,Z[l],I.get(l),[(K[j],[(s,sorted(bag([s])&v))for s in q[j]if bag([s])&v])for j in range(len(B))if v<=B[j]])
print('edges otar',[(p,i)for p,i in Z if ('otar','arody') in common_edges([(p,i)])])
print('all tshol',[(l,Z[l][0]) for l in Z if 'tshol' in bag([l])])
for key in ['f107v#8','f116r#7']:
 t=K.index(key)
 for l in q[t]:
  print(l,sorted(bag([l])&X[p40+js.index(t)]))
for b in [starts('ZL3b'),starts('IT2a'),starts('ZL3b')|starts('IT2a')]:
 import base
 base.both=b
 p2=[z for ls in h for z in split(ls)];pkeys={name(z):i for i,z in enumerate(p2)}
 M,R,S,p=calc(p2)
 print('other',len(p2),len(p),sum((pkeys.get(name(pp[i])),j) in p for i,j in P),[(name(p2[i]),K[j])for i,j in p if p2[i][0][0]=='f40v'])
for lab,b,d in [('Z',starts('ZL3b'),Z),('I',starts('IT2a'),I),('union',starts('ZL3b')|starts('IT2a'),None)]:
 base.both=b
 p2=[z for ls in h for z in split(ls)]
 for D0 in [None,d]:
  M,R,S,p=calc(p2,D0)
  for t,z in enumerate(p2):
   if z[0][0]=='f40v':
    jj=js[int(z[0][1]>1)]
    print(lab,D0 is None,name(z),R[t,jj],S[t,jj],K[M[t].argmax()],name(p2[M[:,jj].argmax()]))
