from prepare import *
H={r['page']:(r['hand'],r['sheet']) for r in csv.DictReader(open('pages.tsv'),delimiter='\t')}
def grade(w):
 m=re.search('a(i{0,3})n$',w)
 return len(m[1])+1 if m else 0
def read(path,sep):
 C=c.Counter()
 for l in open(path,encoding='utf8'):
  m=re.match(r'^<([^.>]+)\.(\d+),.P\w*>\s+(.*)',l)
  if not m or m[1] not in H:continue
  p,j,s=m.groups()
  v=s.replace('<%>','').replace('<$>','').replace('<->','.? .').replace(',',sep).split('.')
  for i,w in enumerate(v):
   if not re.fullmatch('[a-z]*(al|ar)',w):continue
   def find(d):
    for a in range(1,4):
     k=i+a*d
     if not 0<=k<len(v) or not re.fullmatch('[a-z]+',v[k]) or v[k].endswith(('al','ar')):break
     if grade(v[k]):return k
   a,b=find(-1),find(1)
   if None in (a,b):continue
   for side,u in [('inside',w),('right',v[i+1]),('left',v[i-1])]:
    if u[:2] in ('ch','sh'):
     C[p,j,*H[p],w[:-2] or '_',w[-2:],side,u[:2],grade(v[a]),grade(v[b]),' '.join(v[a:b+1])]+=1
 return C
a=read('IT2a-n.txt','.');b=read('ZL3b-n.txt','.');d=read('ZL3b-n.txt','')
save('joint_number','tag page line hand sheet stem ending side prefix x y excerpt',((t,*r) for t,C in [('IT',a),('ZL',b),('join',d),('split',a&b),('robust',a&b&d)] for r in C.elements()))
