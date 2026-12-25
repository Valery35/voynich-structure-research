import json,math
tr=json.load(open('transform.json'))
order=json.load(open('order.json'))
def yale(k,x,y):
 i,X,Y,s,t,m=tr[k[0]];a=math.radians(t);l=(x-480)*s/480;r=(y-480)*s/480
 return round(X+(-1 if m else 1)*(l*math.cos(a)-r*math.sin(a))),round(Y+l*math.sin(a)+r*math.cos(a))
if __name__=='__main__':
 for j,(k,x,y) in enumerate(order):
  i,X,Y,*_=tr[k[0]];p,q=yale(k,x,y);t=math.atan2(p-X,Y-q)*6/math.pi%12
  if abs((t-{'A':3,'B':11.5,'C':11.5,'D':1}[k[0]]+6)%12-6)<1.9:print(k,j+1,t,p,q)
