from data import *
import hashlib,json,types
for line in Path('model.sha256').read_text().splitlines():
 sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
src=Path('fabriquer.py').read_text()
scope={'random':random}
exec(src[src.index('RETOUCHES ='):src.index('def section(')],scope)
R=json.loads(Path('REGLAGES.json').read_text())
def measure(lines):
 c=C()
 for w in lines:
  for a,b in zip(w,w[1:]):
   if not ok(a) or a[-1] not in 'nlry':continue
   m=re.fullmatch('(qo|o)?[ktl][a-z]+',b)
   if m:c[a[-1],m[1] or '-']+=1
 def p(x):
  b,o,q=[c[x,y] for y in ('-','o','qo')]
  return ((q+o)/max(1,q+o+b),q/max(1,q+o))
 return [p('n')[0]-p('l')[0],p('r')[0]-p('l')[0],p('y')[1]-p('n')[1],*[f for x in 'nlry' for f in p(x)]]
def percentile(a,k):return sorted(a)[k]
stats=[];results=[]
for v in ['ZL3b','IT2a']:
 lang={};pages=collections.defaultdict(list)
 for l in Path('inputs/'+v+'-n.txt').read_text().splitlines():
  m=re.match(r'<(f\w+)>',l)
  if m:lang[m[1]]=dict(re.findall(r'\$(\w)=(\w)',l)).get('L','?')
 for l,g in itertools.groupby(read(v),key=lambda r:r[3]):
  w=[r[0] for r in g if r[2]!='G2']
  if any(map(ok,w)):pages[l.split('.')[0]].append(w)
 for L in 'AB':
  pp=[p for f,p in pages.items() if lang[f]==L and len(p)>=2]
  lines=sum(pp,[]);mep=[[sum(map(ok,w)) for w in p] for p in pp]
  reserve=C(x for w in lines for x in w if ok(x)).most_common(200)
  actual=measure(lines);sim=[]
  for seed in range(1,51):
   fake=scope['fabriquer'](mep,reserve,R,seed)
   sim.append(measure(sum(fake,[])))
  for name,z in zip(['raw']+list(range(1,51)),[actual]+sim):results.append([v,L,name,*z])
  for i,name in enumerate(['n-l','r-l','y-n_q']):
   a=[z[i] for z in sim];stats.append([v,L,name,len(pp),len(lines),actual[i],min(a),sum(a)/len(a),max(a)])
save('model','version currier metric pages lines actual low mean high',stats)
save('seeds','version currier seed n_l r_l y_n_q n_o_or_qo n_q_given_o l_o_or_qo l_q_given_o r_o_or_qo r_q_given_o y_o_or_qo y_q_given_o',results)
