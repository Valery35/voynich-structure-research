from base import *
from statistics import mean
def group(rows,keys):
 d=collections.defaultdict(list)
 for r in rows:d[tuple(r[k] for k in keys.split())].append(r)
 return d
def summarize():
 summary=[]
 for k,r in group(readcsv('runs')+readcsv('flex'),'model copy_rate insert_rate group').items():
  for m in 'repeated_types repeated_tokens multi cross_multi cross_tokens fixed_tokens fixed_multi quad_tokens n_l H1 H2 H3 inserts'.split():
   if not r[0][m]:continue
   a=[float(x[m]) for x in r];summary.append([*k,m,len(a),mean(a),min(a),max(a)])
 save('summary','model copy_rate insert_rate group metric n mean min max',summary)
 null=[]
 for k,rows in group(readcsv('null'),'version group scope').items():
  for m in ['multi','cross_multi','fourplus']:
   x,*a=[int(r[m]) for r in rows];null.append([*k,m,x,mean(a),min(a),max(a),sum(t>=x for t in a)])
 save('null_summary','version group scope metric observed mean min max ge500',null)
def winner(counter):
 if not counter:return '-'
 return min(counter,key=lambda w:(-counter[w],w))
def predict():
 result=[];trials=[];discovery=[];sensitivity=[]
 for v in ['ZL3b','IT2a']:
  pages=corpus(v)
  from scan import lines
  nn=lines(pages,v)
  for g in 'AB':
   p=subset(pages,g);d=index(p)
   for a in fixed:
    if g=='B':
     for (gg,t,h,f),i,j,w in zb[a]:
      addr=names0[gg,t,h,f][i];z=txt[v].get(addr,'')
      sensitivity.append([v,' '.join(a),addr,(' '+' '.join(a)+' ') in (' '+z+' '),''.join(a) in z.replace(' ',''),z])
   for scope in ['fold','other']:
    for k in range(5):
     for hand in (['*'] if scope=='fold' else ['2','3']):
      train={key:p1 for key,p1 in p.items() if fold[key[1]]!=k and (hand=='*' or key[2]==str(5-int(hand)))}
      if not train:continue
      td=index(train);counts={a:len({x[0][1] for x in r}) for a,r in td.items()}
      pair=collections.defaultdict(C);left=collections.defaultdict(C);right=collections.defaultdict(C);allmid=C()
      for (a,b,c),r in td.items():
       for counter in [pair[a,c],left[a],right[c],allmid]:counter[b]+=len(r)
      for (a,b,c),occ in d.items():
       for key,i,j,w in occ:
        if fold[key[1]]!=k or hand not in ('*',key[2]):continue
        n=counts.get((a,b,c),0);pc=pair[a,c]
        if scope=='fold':discovery.append([v,g,nn[key][i],key[2],a+' '+b+' '+c,n,len(pc),sum(pc.values())])
        if not pc:continue
        pred=[winner(x) for x in [allmid,left[a],right[c],pc]]
        trials.append([v,g,scope,key[2],nn[key][i],a,b,c,sum(pc.values()),len(pc),*pred])
 for v,g,s in itertools.product(['ZL3b','IT2a'],'AB',['fold','other']):
  for mincount in [1,2,3]:
   for frame in ['all','chey','shey']:
    z=[r for r in trials if r[:3]==[v,g,s] and r[8]>=mincount and (frame=='all' or (r[5]==frame and r[7]=='chedy'))]
    if z:result.append([v,g,s,mincount,frame,len(z),*[sum(r[6]==r[i] for r in z) for i in range(10,14)]])
 save('predictions','version group scope hand address first middle last support choices global left right both',trials)
 save('accuracy','version group scope mincount frame total global left right both',result)
 save('heldout','version group address hand text train_sheets choices support',discovery)
 save('sensitivity','version formula address same_words same_letters text',sensitivity)
if __name__=='__main__':
 from scan import lines
 names0=lines(P,'ZL3b');txt={}
 for v in ['ZL3b','IT2a']:
  txt[v]={k:' '.join(r[0] for r in rows) for k,rows in itertools.groupby(read(v),key=lambda r:r[3])}
 summarize();predict()
