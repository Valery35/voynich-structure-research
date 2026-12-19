from pathlib import Path
import re,csv,sys,collections as C,itertools as it,random
path=Path(sys.argv[1] if len(sys.argv)>1 else '..')
def save(n,h,d):
 with open(n+'.tsv','w') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(h.split());w.writerows(d)
stars=set();pending=False
for line in (path/'ZL3b-n.txt').read_text('latin1').splitlines():
 if re.match(r'^<f[^.>]+>',line): pending=False
 if re.match('# (Light|Dark).*star',line,re.I):pending=True
 m=re.match(r'^<(f[^.]+\.\d+),.P',line)
 if m:
  if pending:stars.add(m[1])
  pending=False
patterns=['okedy','oteedy','chedy','shcthy','otedy','okeedy']
summary=[]
for src,split,label in [('ZL3b',1,'ZL'),('IT2a',1,'IT'),('ZL3b',0,'joined')]:
 data=[];head={};base=C.Counter();txt=C.defaultdict(list)
 for l in (path/(src+'-n.txt')).read_text(encoding='latin1').splitlines():
  if re.match(r'^<f[^.,>]+>',l):
   head=dict(re.findall(r'\$(\w)=(.)',l));continue
  m=re.match(r'<(f[^.]+)\.([^,]+),.(\w+)>(.*)',l)
  if not m:continue
  if change:=re.search(r'<@H=([0-9])>',l):head['H']=change[1]
  p,num,k,raw=m.groups();h=head.get('H','?');q=head.get('Q','?');sec=head.get('I','?');bi=q+head.get('B','?')
  s=re.sub('<[@!][^>]*>|<%>|<\\$>','',raw.strip());s=re.sub('<[-~]>','.',s)
  t=[v for v in re.split(r'[.\s]+',s.replace(',','.' if split else '')) if v]
  if not k.startswith('P'): continue
  flagged=q=="T" and sec=="S"
  if not data or data[-1][:3]!=(p,h,sec) or (p+'.'+num in stars if flagged else '<%>' in raw or end):data.append((p,h,sec,bi,[]))
  end='<$>' in raw
  data[-1][4].append((p+'.'+num,t,raw.strip()))
 from math import log,sqrt
 P={ls[0][0]:ls for p,h,s,b,ls in data}
 A,B='f79r.39','f108v.30'
 L=[ls[0][0] for p,h,s,b,ls in data if h=='2' and s=='B']
 R=[ls[0][0] for p,h,s,b,ls in data if h=='3' and s=='S' and b.startswith('T') and ls[0][0] in stars]
 F=('shedy','qotain','oteedy')
 def windows(t,k):
  return [tuple(t[i:i+k]) for i in range(len(t)-k+1)]
 W={key:[w for l,t,r in ls for w in t] for key,ls in P.items()}
 def ngrams(key,n,mode):
  result=set()
  for l,t,r in P[key]:
   bad={i+j for i,z in enumerate(windows(t,3)) if z==F for j in range(3)}
   for i,z in enumerate(windows(t,n)):
    if mode=='all' or mode=='mask' and not bad.intersection(range(i,i+n)) or mode=='drop' and not set(z).intersection(F):result.add(z)
  return result
 lookup={ls[0][0]:b for p,h,s,b,ls in data}
 cnt=C.Counter(z for a in L for z in ngrams(a,3,'all'))
 prefix={(x,y) for x,y,z in cnt}
 for scope in ['all','sheet','page']:
  groups=C.defaultdict(list)
  for rec in R:
   for addr,t,_ in P[rec]:
    for x,y,z in zip(t,t[1:],t[2:]):
     groups[(y,{'all':'all','sheet':lookup[rec],'page':rec.split('.')[0]}[scope])].append((rec,x,z))
  rng=random.Random(571)
  hist=[];move=0;slots=0;fixed=0
  for (y,key),g in groups.items():
   slots+=len(g)
   if len(set(z for r,x,z in g))>1:move+=len(g)
   else:fixed+=sum(cnt[x,y,z] for r,x,z in g)
  keep=[(y,[(r,x) for r,x,z in g],[z for r,x,z in g]) for (y,key),g in groups.items() if any((x,y) in prefix for r,x,z in g)]
  for rep in range(2000):
   found=set()
   for y,rx,zz in keep:
    if rep:rng.shuffle(zz)
    for (r,x),z in zip(rx,zz):
     if (x,y,z) in cnt:found.add((r,x,y,z))
   hist.append(sum(cnt[x,y,z] for r,x,y,z in found))
  save(label+scope,'run count',enumerate(hist))
  print(label,scope,len(L),len(R),slots,move,fixed,hist[0],round(sum(hist[1:])/1999,2),sorted(hist[1:])[49],sorted(hist[1:])[1949],sum(x>=hist[0] for x in hist)/2000,flush=True)
