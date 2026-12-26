import statistics as s,csv,collections
rows=list(csv.DictReader(open('comparison/cards.csv')))
for g in dict.fromkeys(r['group'] for r in rows):
 a=[r for r in rows if r['group']==g and r['ends'] and r['hand']]
 print(g,len(a),[(k,s.median(float(r[k]) for r in a),sum(float(r[k])<=10 for r in a)) for k in ('hand','ends')],sum(float(r['hand'])>float(r['ends']) for r in a))
 if g.count('+')==2:print([r['card'] for r in a],collections.Counter(r['status'] for r in rows if r['group']==g))
