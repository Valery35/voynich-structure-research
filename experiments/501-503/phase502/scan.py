from run import *
def lines(P,v):
 names=collections.defaultdict(list)
 for a,rs in itertools.groupby(read(v),key=lambda r:r[3]):
  w,h,t,l,*_=next(rs);names[h,t,a.split('.')[0]].append(a)
 return {k:names[h,t,f] for k in P for g,t,h,f in [k]}
def scan(pages,v,details=False):
 out=[];matches=[]
 if details:nn=lines(pages,v)
 for n in range(2,7):
  seen={};cnt=C()
  for k,page in pages.items():
   g,t,h,f=k
   for i,(_,w) in enumerate(page):
    for j in range(len(w)-n+1):
     seq=tuple(w[j:j+n])
     if '?' in seq:continue
     cnt[g]+=1;cnt['H'+h]+=1;cnt['all']+=1
     if seq in seen:seen[seq].append((k,i,j))
     else:seen[seq]=[(k,i,j)]
  rep=C()
  for seq,occ in seen.items():
   if len(occ)<2:continue
   for k,i,j in occ:
    g,t,h,f=k
    for cat in [g,'H'+h,'all']:
     others=[(key,a,b) for key,a,b in occ if (key,a,b)!=(k,i,j) and (cat=='all' or cat==key[0] or cat=='H'+key[2])]
     if not others:continue
     rep[cat,'repeat']+=1
     for m,ix in [('page',3),('sheet',1),('hand',2),('lang',0)]:
      if any(kk[ix]!=k[ix] for kk,_,_ in others):rep[cat,m]+=1
     if any(kk[3]==f for kk,_,_ in others):rep[cat,'local']+=1
     if j and ok(pages[k][i][1][j-1]) and any(b and ok(pages[kk][a][1][b-1]) and pages[kk][a][1][b-1]!=pages[k][i][1][j-1] for kk,a,b in others):rep[cat,'changed']+=1
    if details and n>=3:
     w=pages[k][i][1];matches.append([v,n,' '.join(seq),g,h,t,nn[k][i],j+1,w[j-1] if j else '^',w[j+n] if j+n<len(w) else '$'])
  for cat,total in cnt.items():out.append([v,n,cat,total,*[rep[cat,m] for m in 'repeat local page sheet hand lang changed'.split()]])
 return out,matches
header='version length group total repeat local page sheet hand lang changed'
if __name__=='__main__':
 rr=[];mm=[]
 for v in ['ZL3b','IT2a']:
  r,m=scan(corpus(v),v,True);rr+=r;mm+=m
 save('observed',header,rr);save('examples','version n text group hand sheet address word before after',sorted(mm))
