from pathlib import Path
import re,csv,itertools,collections,math
from collections import Counter
def save(f,rows,head):
 with open(f+'.csv','w',encoding='utf-8-sig') as file:
  w=csv.writer(file,delimiter=';');w.writerow(head.split());w.writerows(rows)
Q='qokeey'
def load(code,strict=False,category='P'):
 p=Path(code+'-n.txt')
 if not p.exists():p=Path('../phase439')/p
 for line in p.read_text('latin1').splitlines():
  if re.match(r'^<f\w+>',line):m=dict(re.findall(r'\$(\w)=(.)',line))
  match=re.match(r'^<(f\w+\.\d+),.(\w+)>\s+(.*)',line)
  if not match:continue
  loc,kind,w=match.groups()
  sec='R' if m['Q']=='T' and m['I']=='S' else m['I']
  sec=sec if sec in 'HPRB' else 'other'
  w=re.sub(r'<![^>]*gap[^>]*>', '.#.', w)
  w=re.sub('<![^>]*>','',w)
  begin,end='<%>' in w,'<$>' in w
  w=w.replace('<%>','').replace('<$>','')
  w=re.sub(r'<[^>]+>','.#.',w)
  w=re.sub(r"['{}]",'',re.sub(r'\[([^:]*):[^\]]*\]',r'\1',w))
  if strict:w=w.replace(',','?')
  words=re.split('[., ]+',w.strip('. ,'))
  if kind.startswith(category):
   yield sec,m['H'],m['Q']+m['B'],loc,words,begin,end
import random
N=lambda w:bool(re.fullmatch('[a-z]*ai{0,3}n',w))
ok=lambda w:bool(re.fullmatch('[a-z]+',w))
