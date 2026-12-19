"""Descriptive audit. Fixed endpoints, exact mean over within-line permutations."""
from base import *
from fractions import Fraction
import sys
C=read('catalog')
used={(r['address'].split('.')[0],i) for r in C for i in range(int(r['address'].split('.')[1]),max(int(r['ZL_end']),int(r['IT_end_or_gap']))+1)}
def audit(w):
 n=len(w)-2
 a=sum(map(qty,w[1:-1]));b=sum(map(prop,w[1:-1]))
 obs=sum(qty(x) and prop(y) for x,y in zip(w,w[1:]))
 # The classes are disjoint. Each interior pair has probability a*b/(n*(n-1)).
 exp=Fraction(qty(w[0])*b+a*prop(w[-1])+a*b,n)
 return obs,exp
rows=[['trans','subset','bifolium','lines','observed','expected','excess']]
for tag,D in [('ZL',L),('IT',U)]:
 g=defaultdict(list)
 for k,r in D.items():
  if k not in L or k not in U or len(r['w'])<4:continue
  h=L[k]['h'];sheet=L[k]['b'];q=sheet[0]
  if h=='2' and q=='M':section='baths'
  elif h=='3' and q=='T' and k not in used:section='outside'
  else:continue
  g[section,sheet].append(audit(r['w']))
 for (section,sheet),a in sorted(g.items()):
  x,y=map(sum,zip(*a));rows.append([tag,section,sheet,len(a),x,round(float(y),3),round(float(x-y),3)])
save('stability',rows)
