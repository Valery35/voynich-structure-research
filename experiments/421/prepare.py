import re,csv,collections as c
from pathlib import Path
def save(n,h,v):
 with open(n+'.tsv','w',encoding='utf8') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h.split());w.writerows(v)
def canon(path):
 s='';idx=[]
 for j,row in enumerate(open(path,encoding='utf8'),9048):
  z=re.sub(r'^(~~|# )','',row).strip()+' '
  s+=z;idx.extend([j]*len(z))
 deg='الأولى الثانية الثالثة الرابعة'.split()
 d='(?:أول |آخر |وسط )?('+'|'.join(deg)+')'
 out=[]
 for typ,pat in [('explicit','(حار|بارد) في '+d+' و?(يابس|رطب) في '+d),('shared','(حار|بارد) و?(يابس|رطب) في '+d)]:
  for m in re.finditer(pat,s):
   a,x,b,y=m.groups() if typ=='explicit' else (m[1],m[3],m[2],m[3])
   out.append((idx[m.start()],idx[m.end()-1],typ,('H' if a=='حار' else 'C')+('D' if b=='يابس' else 'M'),1+deg.index(x),1+deg.index(y)))
 save('canon','start end type pair x y',out)
def manuscript():
 H={r['page']:(r['hand'],r['sheet']) for r in csv.DictReader(open('pages.tsv'),delimiter='\t')}
 def extract(path,sep):
  C=c.Counter()
  for l in open(path,encoding='utf8'):
   m=re.match(r'^<([^.>]+)\.(\d+),.P\w*>\s+(.*)',l)
   if not m or m[1] not in H:continue
   p,j,s=m.groups()
   v=s.replace('<%>','').replace('<$>','').replace('<->','.? .').replace(',',sep).split('.')
   prev=None
   for i,w in enumerate(v):
    if not re.fullmatch('[a-z]+',w):prev=None;continue
    z=re.fullmatch('([a-z]*?)a(i{0,3})n',w)
    if not z:continue
    if prev!=None and i-prev<=4:C[p,j,*H[p],*v[prev:i+1]]+=1
    prev=i
  return C
 a=extract('IT2a-n.txt','.');b=extract('ZL3b-n.txt','.');j=extract('ZL3b-n.txt','')
 out=[]
 for t,V in [('IT',a),('ZL',b),('split',a&b),('strict',a&b&j)]:
  for p,k,h,s,u,*rest in sorted(V.elements()):
   w=rest.pop();out.append((t,p,k,h,s,u,w,len(rest),' '.join(rest) if len(rest)==1 and rest[0] in ('al','ar','char','chal','shar','shal') else '-'))
 save('pairs','tag page line hand sheet first second gap middle',out)
if __name__=='__main__':canon('book2.txt');manuscript()
