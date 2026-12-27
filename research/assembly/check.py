import pandas as pd
s=pd.read_csv('sheets.csv')
print('Supports, single-hand supports',len(s),(~s.hand.str.contains('/')).sum())
d=pd.read_csv('all.csv')
print('Pages, stars',d.page.nunique(),len(d))
n=alt=perfect=0
for page,g in d.groupby('page'):
 x=''.join(g.sort_values('n').color).replace('s','')
 pairs=[(u,v) for u,v in zip(x,x[1:]) if '?' not in (u,v)]
 n+=len(pairs)
 alt+=sum(u!=v for u,v in pairs)
 perfect+=int(all(u!=v for u,v in pairs) and '?' not in x)
 print(page,len(g),x)
print('Alternating pairs, eligible pairs, strict pages',alt,n,perfect)
