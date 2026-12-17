import re,pandas as pd
out=[]
for t,path in [('ZL','ZL3b-n.txt'),('IT','IT2a-n.txt')]:
 for s in open('../../data/'+path,errors='ignore'):
  if re.match('^<f[^.>]+>',s):m=dict(re.findall(r'\$(\w)=(\S)',s))
  a=re.match(r'^<(f[^.]+)\.(\d+),.P.>\s*(.*)',s)
  if not a:continue
  p,i,z=a.groups();w=re.sub('<[^>]*>','',z.replace('<->','.? .')).replace(' ','').split('.')
  for j,x in enumerate(w):
   if re.fullmatch('[a-z]+',x):
    out.append([t,p,int(i),m.get('H','?'),m['Q']+m['B'],m.get('I','?'),m.get('L','?'),j+1,len(w),x,int('<%>' in z),int('<$>' in z)])
pd.DataFrame(out,columns='t page line hand sheet sec cur pos size w start end'.split()).to_csv('tokens.tsv',sep='\t',index=False)
