import run
from run import *
def binary(c,mode,seed):
 rnd=random.Random(seed+50001)
 def agree(a,b):
  m=rx.fullmatch(b)
  if not m:return b
  if rnd.random()<dist(c,a[-1],m[2][0],2)[0]:return m[2]
  return (m[1] or 'o')+m[2]
 return agree
def single(args):
 run.rule=binary
 return simulate(args)
if __name__=='__main__':
 with mp.Pool(4) as pool:
  save('binary','ver mode seed group '+names,[r for part in pool.map(single,itertools.product([6,1],['binary'],range(501,513))) for r in part])
