from collections import Counter
L="ABCDEFGHI"
edges="AB BC CF FI IH HG GD DA BE EH DE EF".split()
def walk(p):
 if len(p)==9:yield p
 for u in L:
  if u not in p and (p[-1]+u in e or u+p[-1] in e):yield from walk(p+u)
with open("routes.tsv","w") as f:
 print("edges","route",sep="\t",file=f)
 for n in (8,10,12):
  e=edges[:n]
  R=[q for u in L for q in walk(u)]
  print(n,len(R),Counter(p[0] for p in R))
  for q in R:print(n,q,sep="\t",file=f)
