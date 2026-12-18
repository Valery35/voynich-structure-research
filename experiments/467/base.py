from core import *
from collections import defaultdict
def pars(D):
 g=[];prev=None
 for s,h,t,l,w,b,e in D:
  page,k=l.split('.');k=int(k)
  if b or prev!=(page,k-1):g=[]
  prev=page,k
  if g or b:g.append((l,w))
  if e and g:yield h,t,g;g=[]
