"""Concordance at shared IVTFF loci. Run from repository root with path to the two input files."""
import re,sys,csv,json
from pathlib import Path
from collections import Counter,defaultdict
from bs4 import BeautifulSoup
root=Path(sys.argv[1])
def parse(f):
 out={}
 for line in (root/(f+'.txt')).read_text('latin1').splitlines():
  if re.match('^<f[^.>]+>',line):
   m=dict(re.findall(r'\$(\w)=([^ >]+)',line));h=m.get('H','?')
  hit=re.match(r'^<(f[^.]+\.\d+),.([PLRC])[^>]*>\s*(.*)',line)
  if not hit:continue
  addr,k,s=hit.groups()
  if '<@H=' in s:h=re.search('<@H=(.)',s)[1]
  tokens=[w if re.fullmatch('[a-z]+',w) else '?' for w in re.split(r'<->|\.',re.sub(r'<[!@][^>]*>|<[%$]>','',s).strip()) if w]
  assert addr not in out
  out[addr]=(h if h in list('12345') else '?',m.get('L','?'),m.get('I','?'),k,tokens,m.get("Q","?"),m.get("B","?"))
 return out
z=parse('ZL3b-n');i=parse('IT2a-n')
heads=[s.h3.get_text(strip=True) for s in BeautifulSoup(Path('scripts/lexicon.ru.in').read_text(),'html.parser').select('.term')]
keys=[re.findall(r'[a-z]+(?: [a-z]+)*',s) for s in heads[:62]]
words=set(sum(keys,[]))|set('chey cheey chedy cheedy shey sheey shedy sheedy dain chey dar qokain oteedy'.split())|{'dain chey','daiin sheey','saiin shey'}
words.update('aiin al ar cheky cheol chol daiin dair dal dar kar okal or otaiin otal qokaiin qokal qokar sheey shol'.split())
rows=defaultdict(list)
den=Counter()
for addr,(h,l,b,k,a,q,bi) in z.items():
 if addr not in i or i[addr][3]!=k:continue
 topic={'M':'B','N':'C'}.get(q,b)
 den[h,l,topic,b,q,k]+=1
 def terms(W):
  return {' '.join(W[j:j+n]) for j in range(len(W)) for n in range(1,min(4,len(W)-j)+1)}&words
 x,y=terms(a),terms(i[addr][4])
 for w in x|y:rows[w].append([addr,h,l,b,k,'=' if w in x&y else 'Z' if w in x else 'I',topic,q,q+'-'+bi])
print(sum(den.values()),len(words),len(rows),max(map(lambda w:len(w.split()),words)))
with open('docs/attestations.tsv','w') as f:
 t=csv.writer(f,delimiter='\t',lineterminator='\n');t.writerow('form address hand Currier illustration locus match topic quire bifolium'.split())
 for w in sorted(words):
  for row in rows[w]:t.writerow([w]+row)
Path('docs/attestations.js').write_text('const ASTRA_DATA='+json.dumps([keys,{w:rows[w] for w in sorted(words)},[[*k,n] for k,n in sorted(den.items())]],separators=(',',':'))+';')
for w in ('cpheor','cheody','sheol','otedy','otoly','dain chey','shedy qotain oteedy','saiin shey','daiin sheey','aiin'):
 r=rows[w];print(w,Counter(x[5] for x in r),Counter(tuple(x[1:4]) for x in r if x[5]=='=').most_common(4))

with open('docs/strata.tsv','w') as f:
 t=csv.writer(f,delimiter='\t',lineterminator='\n');t.writerow('hand Currier topic illustration quire locus shared'.split())
 for k,n in sorted(den.items()):t.writerow([*k,n])
C=defaultdict(Counter)
for addr,(h,l,b,k,a,q,bi) in z.items():
 if h!='3' or b!='S' or k!='P' or addr not in i or i[addr][3]!=k:continue
 for w in set(a)&set(i[addr][4])-{'?'}:C[w][addr.split('.')[0] if l=='A' else q+'-'+bi]+=1
with open('docs/bridge.tsv','w') as f:
 t=csv.writer(f,delimiter='\t',lineterminator='\n')
 cols=['f58r','f58v']+['T-'+str(j) for j in range(1,7)]
 t.writerow(['word']+cols)
 for w,c in sorted(C.items()):
  if c['f58r']+c['f58v']:t.writerow([w]+[c[x] for x in cols])
print('both sides',[(w,[c[x] for x in cols]) for w,c in C.items() if c['f58r'] and c['f58v']])
