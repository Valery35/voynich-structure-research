import csv,collections
rows=list(csv.DictReader(open('pairs.csv')))
fr=list(csv.DictReader(open('frame_cases.csv')))
print(len(rows), len(set(r['nap_page'] for r in rows)))
print(collections.Counter((r['A_pair'],r['B_pair']) for r in rows))
n=collections.Counter(r['nap_page'] for r in rows if r['A_pair']==r['B_pair']=='1')
p={0}
for x in n.values():p |= {i+x for i in p}
print(sum(n.values()), len(n), max(min(i,sum(n.values())-i) for i in p),sum(int(r['possible_gain']) for r in fr))
print('threshold check',set(r[k] for r in rows for k in ('jac_A','jac_B','nap_A','nap_B')))
