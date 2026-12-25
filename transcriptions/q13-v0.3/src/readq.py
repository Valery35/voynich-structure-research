import re,json,collections as C
u=json.load(open('qurls'))
def read(f):
 return {(p,int(n)):(t,s) for p,n,t,s in re.findall(r'^<f(\d+[rv])\.(\d+),(.\w\w)>\s*([^\n]*)',open(f).read(),re.M) if p in u}
Z=read('z');I=read('i');assert Z.keys()==I.keys()
def clean(s):return re.sub('<(?!->)[^>]*>','',s)
if __name__=='__main__':
 for p in u:
  print(p,' '.join(str(n)+t[1:] for (q,n),(t,s) in Z.items() if q==p and (n==1 or Z[q,n-1][0][1:]!=t[1:] or '<%>' in s)), max(n for q,n in Z if q==p))
 for k,(t,s) in Z.items():
  if t[1]=='L' and clean(s)!=clean(I[k][1]):print(k,s,I[k][1])
