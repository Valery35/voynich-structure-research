from pathlib import Path
import numpy as np,pandas as pd,re
from collections import Counter
def read(f):return pd.read_table(f+'.tsv',keep_default_na=False)
def save(rows,cols,f):pd.DataFrame(rows,columns=cols.split()).to_csv(f+'.tsv',sep='\t',index=False)
def parse():
 rows=[]
 for tag,path in [('ZL','../ZL3b-n.txt'),('IT','../IT2a-n.txt')]:
  for s in Path(path).read_text(errors='replace').splitlines():
   if s.startswith('<f') and ' <! $' in s:meta=dict(re.findall(r'\$(\w)=(\w)',s))
   r=re.match(r'<(f[^.]+)\.(\d+),.([PLRC]).>\s+(.+)',s)
   if not r:continue
   for seg,chunk in enumerate(r[4].split('<->')):
    ws=[w if re.fullmatch('[a-z]+',w) else '?' for w in re.sub('<[^>]*>','',chunk).split('.') if w]
    pad=['#','#']+ws+['#','#']
    for i,w in enumerate(ws):
     rows.append([tag,meta.get("L","?"),meta.get('I','?'),meta.get('H','?'),meta['Q']+meta['B'],r[1],int(r[2]),r[3],seg,i,len(ws),*pad[i:i+5]])
 return pd.DataFrame(rows,columns='tag lang sec hand sheet page line kind seg i n l2 left word right r2'.split())
