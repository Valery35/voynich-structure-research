import blocks
from blocks import *
from summary import load,group
# Test asymmetric context of trigrams. A comparable window must have two readable neighbours.
def shapes(pages):
 seen=collections.defaultdict(list)
 for (g,t,h,f),page in pages.items():
  for _,w in page:
   for j in range(len(w)-2):
    seq=tuple(w[j:j+3])
    if '?' not in seq:seen[g,seq].append((h,w[j-1] if j else '?',w[j+3] if j+3<len(w) else '?'))
 counts=collections.defaultdict(C)
 for (g,seq),occ in seen.items():
  if len(occ)<2:continue
  x=counts[g];x['types']+=1;x['multi']+=int(len(occ)>2)
  x['cross']+=int(len({h for h,a,b in occ})>1)
  for (h,a,b),(hh,c,d) in itertools.combinations(occ,2):
   if '?' in (a,b,c,d):continue
   x['pairs']+=1;x['ldiff']+=int(a!=c);x['rdiff']+=int(b!=d)
   x['both']+=int(a!=c and b!=d)
 return [[g,*[counts[g][m] for m in 'types multi cross pairs ldiff rdiff both'.split()]] for g in 'AB']
def worker(args):
 out,cnt=make(args);r,_=scan(out,'gen')
 return [[*args,*a[1:]] for a in r],[[*args,cnt[g],*row] for row in gather(out) if (g:=row[0]) in 'AB'],[[*args,*row] for row in shapes(out)]
if __name__=='__main__':
 rr=[];ss=[];cc=[[v,0,0,0,*row] for v in ['ZL3b','IT2a'] for row in shapes(corpus(v))]
 with mp.Pool(4) as pool:
  for r,s,c in pool.imap(worker,[(m,z,9,b) for m,z in [('group',4),('exact',3),('both',4)] for b in range(601,617)]):
   rr+=r;ss+=s;cc+=c
 save('runsextra','mode size per1000 seed '+header.split(' ',1)[1],rr)
 save('checksextra','mode size per1000 seed blocks group '+names,ss)
 save('shapes','mode size per1000 seed group types multi cross pairs ldiff rdiff both',cc)
