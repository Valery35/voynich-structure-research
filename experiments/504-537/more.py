from clips import *
R.update(An=(200,52,495,174),Cn=(1182,30,1490,181),Gs=(239,1062,539,1301),Is=(1270,1185,1475,1354),Bn=(697,91,1038,244),Et=(680,421,991,574))
T['84r'] += [(2,15,28,83),(4,43,20,56)]
T['81r'] += [(0,45,21,79)]
T['80v'] += [(20,3,44,23),(77,36,100,81)]
if __name__=='__main__':
 a=Image.open('../phase535/ros.jpg')
 for k in list(R)[-6:]:save(a,R[k],k,(1570,1440))
 sheet(list(R)[-6:],'extra',370,245,3)
 for f,n in [('84r',3),('81r',1),('80v',2)]:
  a=Image.open(src/f'{oid(f)}.jpg')
  for i,t in enumerate(T[f][n:],n):save(a,t,f+'abcde'[i],(100,100))
