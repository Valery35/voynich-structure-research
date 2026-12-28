from core import *
from scipy.stats import rankdata
def starts(d):return {(x,int(y)) for x,y in re.findall(r'^<(f\w+)\.(\d+),.P.>\s*<%>',open(d+'-n.txt',encoding='latin1').read(),re.M)}
both=starts('ZL3b')&starts('IT2a')
def split(ls):
 out=[]
 for l in ls:
  if not out or l in both:out.append([])
  out[-1].append(l)
 return out
pp=[l for ls in h for l in split(ls)];p40=next(i for i,ls in enumerate(pp) if ('f40v',4) in ls)
def ranks(x,y):
 m=score(x,y); rx=rankdata(-m,axis=1,method='max');ry=rankdata(-m,axis=0,method='max')
 return m,rx,ry,set(map(tuple,np.argwhere((rx==1)&(ry==1))))
def calc(p,d=None,qq=q):return ranks([bag(ls,d) for ls in p],[bag(ls,d)for ls in qq])
X=list(map(bag,pp));Y=B
m,rx,ry,P=calc(pp); print('BASE',len(pp),len(P))
old=list(csv.DictReader(open('mutual.tsv',encoding='utf-8-sig'),delimiter='\t'))
def name(ls):return ls[0][0]+'.'+str(ls[0][1])+'-'+str(ls[-1][1])
assert {(name(pp[i]),K[j],round(float(m[i,j]),6))for i,j in P}=={(r['folio']+'.'+r['start']+'-'+r['end'],r['star'],float(r['score']))for r in old}
js=[K.index(k)for k in ['f107v#8','f116r#7']]
D=[calc(pp,d)for d in [Z,I]]
source=[l for l in h if l];multi=[p for p,c in Counter(row['panel']for row in csv.DictReader(open('audience.tsv',encoding='utf-8-sig'),delimiter='\t')).items() if c>1]
print('drawings',multi)
for p in multi:print(p,[(name(ls),K[m[i].argmax()],(i,m[i].argmax()) in P)for i,ls in enumerate(pp) if ls[0][0]==p])
print('multi paragraphs',Counter(Counter(ls[0][0]for ls in pp).values()))
rows=[];loo=[];strong=[]
for i,j in sorted(P,key=lambda ij:-m[ij]):
 ok=[];words=sorted(X[i]&Y[j])
 for w in words:
  M,U,V,sel=ranks([x-{w}for x in X],[x-{w} for x in Y])
  loo.append([name(pp[i]),K[j],w,U[i,j],V[i,j],int((i,j)in sel)])
  if (i,j) not in sel:ok.append(w)
 states=[int((i,j) in d[3])for d in D]
 if not ok and all(states):strong.append((name(pp[i]),K[j]))
 rows.append([name(pp[i]),K[j],round(m[i,j],6),' '.join(words),*states,int(all(states)),int(not ok),' '.join(ok),round(m[i,j]-np.partition(m[i],-2)[-2],6),round(m[i,j]-np.partition(m[:,j],-2)[-2],6)])
write('audit101','herbal star score matches ZL IT both robust breaksIfRemoved forwardMargin reverseMargin',rows)
write('dropword','herbal star removed rankStar rankBlock mutual',loo)
print('totals',len(loo),[sum(r[c]for r in rows) for c in [4,5,6,7]],'strong',len(strong),strong[:8], 'single',sum(len(r[3].split())==1 for r in rows))
for r in rows:
 if r[0].startswith('f40v'):print(r)
print('dual',sum(v>1 for v in Counter(pp[i][0][0]for i,j in P).values()))
