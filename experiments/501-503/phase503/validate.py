from review import *
from html.parser import HTMLParser
s=Path('report.html').read_text()
HTMLParser().feed(s)
assert s.count('<details')==12 and s.count('<mark>')==45
rr=readcsv('runs')+readcsv('flex')
assert len(rr)==438 and all(None not in x.values() for x in rr)
for k,rows in group(rr,'model copy_rate insert_rate group').items():
 assert len(rows)==(1 if k[0] in ('ZL3b','IT2a') else 12)
for g in 'AB':
 for v in ['ZL3b','IT2a']:
  o=next(r for r in rr if r['model']==v and r['group']==g)
  for r in readcsv('null_summary'):
   if r['group']==g and r['version']==v and r['metric']!='fourplus':assert r['observed']==o[r['metric']]
for key in ['same_words','same_letters']:
 assert sum(r[key]=='True' for r in readcsv('sensitivity') if r['version']=='IT2a')=={'same_words':32,'same_letters':41}[key]
assert len(readcsv('null'))==6012
print('OK')
