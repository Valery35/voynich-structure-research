"""Run from this directory. Python 3, scipy. Optional argument: IVTFF directory."""
import csv, re, sys, hashlib, urllib.request, collections, itertools
from pathlib import Path
from scipy.stats import fisher_exact
def table(name,head,rows):
 with open(name+'.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split());w.writerows(rows)
T=['oky','choky']
hits=[]; variants=[]; stats=[]; pages={}; sect={}; loc={}; diff=[]; lines={}
for src in ['ZL3b','IT2a']:
 fn=src+'-n.txt'
 raw=(Path(sys.argv[1])/fn).read_bytes() if len(sys.argv)>1 else urllib.request.urlopen('https://www.voynich.nu/data/'+fn).read()
 assert hashlib.sha256(raw).hexdigest() in Path('../bttp/sources.tsv').read_text()
 for s in raw.decode().splitlines():
  if not s.startswith('<'):continue
  if ',' not in s.split('>')[0]:
   p=s[1:s.index('>')];sect[p]=re.search(r'\$I=(.)',s)[1];continue
  id,ty,tx=re.match(r'^<(\w+\.\d+),(.\w\w)>\s*(.*)',s).groups()
  assert id.split('.')[0]==p
  clean=re.sub('<[^>]*>','',tx.replace('<->','.').replace('<~>','.')).replace('{','').replace('}','')
  zz=clean.strip('.').split('.')
  lines[src,id]=(ty,tx,zz);loc.setdefault(id,{})[src]=tx
  for i,t in enumerate(zz):
   if t in T:hits.append([src,id,p,sect[p],ty,t,i+1,len(zz),int(i==len(zz)-1),tx])
   else:
    alts=[''.join(x) for x in itertools.product(*[b[1:-1].split(':') if b.startswith('[') else [b] for b in re.split(r'(\[[^]]+\])',t)])]
    for v in T:
     why=[]
     if v in alts:why.append('alternative')
     if any(v in a.split(',') for a in alts) and ',' in t:why.append('split')
     if any(a.replace(',','')==v for a in alts) and ',' in t:why.append('join')
     if any(v in a for a in alts) and not why:why.append('embedded')
     if why:variants.append([src,id,i+1,t,v,'+'.join(why),tx])
 print(src,len([1 for a,b in lines if a==src]))
 for v in T:
  h=[r for r in hits if r[0]==src and r[5]==v]
  for sec in ['ALL']+sorted(set(sect.values())):
   g=[r for r in h if sec=='ALL' or r[3]==sec]
   q=[r for r in g if r[4][1]=='P']
   stats.append([src,v,sec,len(g),len(set(r[1] for r in g)),len(set(r[2] for r in g)),sum(r[4][1]=='L' for r in g),len(q),sum(r[8] for r in q)])
  print(stats[-len(set(sect.values()))-1],collections.Counter(r[3] for r in h))
  print([(r[1],r[4]) for r in h if r[4][1]=='L'])
table('hits','source locus panel illustration type word position slots last raw',hits)
table('sensitivity','source locus position raw_slot target reason raw',variants)
table('summary','source word section tokens loci panels label_tokens paragraph_tokens paragraph_last',stats)
for id,d in loc.items():
 for v in T:
  c=[sum(r[1]==id and r[0]==src and r[5]==v for r in hits) for src in ['ZL3b','IT2a']]
  if any(c):diff.append([id,v,*c,*[d.get(k,'ABSENT') for k in ['ZL3b','IT2a']]])
table('paired','locus word ZL IT ZL_raw IT_raw',diff)
H=''.join(Path('H.codes').read_text().split());P=Path('P.codes').read_text().splitlines()
vis=[];units=[]
for row in list(csv.reader(open('key.tsv'),delimiter='\t'))[1:]:
 a,p,oid,l,r=row;j=int(a[1:]);s=H[j] if a[0]=='H' else P[j];p=p[:5] if p.startswith('f101v') else p
 assert sect[p]==a[0],(a,p,sect[p])
 for n,b in enumerate(s.split('/')):
  for m,t in enumerate(b.split()):units.append([a,n+1,m+1,t])
 vis.append([a,p,s,'https://collections.library.yale.edu/iiif/2/'+oid+'/full/full/0/default.jpg']+[sum(r[0]==src and r[2]==p and r[5]==v for r in hits) for src in ['ZL3b','IT2a'] for v in T])
table('visual','id panel codes Yale ZL_oky ZL_choky IT_oky IT_choky',vis)
table('units','id row group code',units)
print('units',collections.Counter((a[0],t) for a,b,c,t in units))
print('missing',set(p for p in sect if sect[p] in 'HP')-set(r[1] for r in vis))
test=[]
for k in range(4):
 for mode in ('inclusive','exclusive'):
  rows=[r for r in vis if r[0][0]=='H' and r[2]!='U' and (mode=='inclusive' or r[2]!='M')]
  data=[[sum((r[4+k]>0)==b and (r[2] in ('EM' if k%2==0 else 'CM'))==a for r in rows) for b in (True,False)] for a in (True,False)]
  test.append([['ZL','IT'][k//2],T[k%2],mode,*data[0],*data[1],fisher_exact(data).pvalue])
table('test','source word mixed_mode shape_hit shape_miss other_hit other_miss Fisher_two_sided',test)
# Conditional randomization. Hold constant the number of positive panels in
# each hand x text-volume bin. Exact hypergeometric convolution.
from scipy.stats import hypergeom
import numpy as np
hand={}; sections={}
for x in (Path(sys.argv[1])/'ZL3b-n.txt').read_text().splitlines() if len(sys.argv)>1 else urllib.request.urlopen('https://www.voynich.nu/data/ZL3b-n.txt').read().decode().splitlines():
 if x.startswith('<') and '$I=' in x:
  panel=x[1:x.index('>')];hand[panel]=(re.findall(r'\$H=(.)',x) or ['?'])[0];sections[panel]=re.search(r'\$I=(.)',x)[1]
assert set(r[1] for r in vis)=={p for p,v in sections.items() if v in 'HP'}
control=[]; exposures=[]
for k in range(4):
 src=['ZL3b','IT2a'][k//2];v=T[k%2]
 for mode in ('inclusive','exclusive'):
  strata=collections.defaultdict(list)
  for a,p,c,url,*values in vis:
   if not a.startswith('H') or c=='U' or (mode=='exclusive' and c=='M'):continue
   n=sum(len(z[2]) for (x,y),z in lines.items() if x==src and y.split('.')[0]==p)
   if mode=='inclusive' and k%2==0:exposures.append([src,p,hand[p],n,c])
   strata[hand[p],n//50].append((int(c in ('EM' if k%2==0 else 'CM')),int(values[k]>0)))
  pmf=np.array([1.]);obs=0
  for group in strata.values():
   size=len(group);m=sum(a for a,b in group);n=sum(b for a,b in group)
   obs+=sum(a*b for a,b in group)
   pmf=np.convolve(pmf,hypergeom.pmf(np.arange(min(m,n)+1),size,m,n))
  control.append([src,v,mode,obs,round(pmf@np.arange(len(pmf)),3),round(sum(pmf[obs:]),5)])
table('strata','source word mode observed expected upper_tail',control)
table('exposure','source panel ZL_hand slots shape',exposures)
# Include the third, unresolved group as a separate outcome.
byshape=[]
for a in range(4):
 for c in 'ECMOU':
  g=[r for r in vis if r[0][0]=='H' and r[2]==c]
  byshape.append([['ZL','IT'][a//2],T[a%2],c,len(g),sum(r[4+a]>0 for r in g),sum(r[4+a] for r in g)])
table('by_shape','source word shape panels positive tokens',byshape)
table('labels','source locus type raw',[(s,i,t,x) for (s,i),(t,x,z) in lines.items() if t[1:]=='Lf'])
