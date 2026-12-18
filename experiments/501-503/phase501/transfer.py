from run import *
import statistics
res=[];summary=[];support=[]
for v in ['ZL3b','IT2a']:
 pages=corpus(v)
 for group in ['A','B','H1','H2','H3','H4','H5','A3','B3']:
  test={key:p for key,p in pages.items() if group in (key[0],'H'+key[2],key[0]+key[2])}
  for (l,t,h,f),p in test.items():
   cc=C((a,o) for a,k,o in events(p))
   support.append([v,group,t,h,f,*[z for a in 'nlry' for z in [cc[a,'o']+cc[a,'qo'],cc[a,'o']+cc[a,'qo']+cc[a,'-']]]])
  for scope in ['pooled','currier','hand','otherhands','opposite']:
   for j in range(5):
    ev=collections.defaultdict(list)
    for (l,t,h,f),p in test.items():
     if fold[t]==j:ev[l,h,t].extend(events(p))
    for (l,h,t),values in ev.items():
     if not values:continue
     train=[p for (ll,tt,hh,ff),p in pages.items() if fold[tt]!=j and {'pooled':True,'currier':ll==l,'hand':hh==h and l==ll,'otherhands':hh!=h and l==ll,'opposite':ll!=l}[scope]]
     c=learn(train)
     if not c:continue
     losses=[0.,0.,0.];hits=[0,0,0];cache={}
     for a,k,o in values:
      for d in range(3):
       key=a,k,d
       if key not in cache:cache[key]=dist(c,a,k,d+1)
       p=cache[key];i=['-','o','qo'].index(o);losses[d]-=math.log2(p[i]);hits[d]+=int(p.index(max(p))==i)
     res.append([v,group,scope,l,h,t,len(values),*losses,*hits])
   rr=[r for r in res if r[:3]==[v,group,scope]]
   if rr:
    n=sum(x[6] for x in rr)
    summary.append([v,group,scope,n,len(set(x[5] for x in rr)),*[sum(x[i] for x in rr)/n for i in range(7,13)]])
save('transfer','version group scope n bifolia flat end fine hit_flat hit_end hit_fine',summary)
save('by_sheet','version group scope currier hand bifolium n flat_sum end_sum fine_sum hit_flat hit_end hit_fine',res)
save('support','version group bifolium hand page n_prefix n_total l_prefix l_total r_prefix r_total y_prefix y_total',support)
