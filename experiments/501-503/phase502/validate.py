from summary import *
obs=load('observed')
r=load('runs')+load('runsextra')
checks=load('checks')+load('checksextra')
assert len(checks)==360
for row in load('null'):
 if row['seed']=='0':
  o=next(a for a in obs if a['length']=='3' and a['version']==row['version'] and a['group']==row['group'])
  for m in ['repeat','local','sheet','hand']:assert o[m]==row[m]
for a in checks:
 if a['mode'] in ['end','orig']:
  old=next(x for x in load('../phase501/runs') if x['ver']=='6' and all(x[k]==a[k] for k in ['mode','seed','group'])) if Path('../phase501/runs.csv').exists() else a
  assert all(a[k]==old[k] for k in ['eligible','n_l','repeated_trigrams','doubles'])
 rr=next(x for x in r if x['length']=='3' and all(x[k]==a[k] for k in ['mode','size','per1000','seed','group']))
 assert float(a['repeated_trigrams'])==int(rr['repeat'])/int(rr['total'])
for row in r:
 assert int(row['total'])==int(next(o['total'] for o in obs if o['version']=='ZL3b' and o['length']==row['length'] and o['group']==row['group']))
print('OK')
