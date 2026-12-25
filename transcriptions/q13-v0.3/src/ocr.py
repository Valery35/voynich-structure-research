import os,json,numpy as np,cv2,torch,random,time,sys
from torch import nn
cv2.setNumThreads(1);torch.set_num_threads(3)
alpha='-abcdefghijklmnopqrstuvwxyz'
def load(p):
 file='work/'+p+'.npz'
 if not os.path.exists(file):
  Y=cv2.imread(p+'.jpg',0);boxes=np.load('work/'+p+'.npy')
  YY=cv2.subtract(cv2.blur(Y,(55,55)),Y)
  patches=[]
  for x,y,a,b in boxes:
   X=YY[max(0,y-4):b+3,max(0,x-3):a+4]
   shape=(min(92,max(15,round((a-x+7)*.47))),24)
   m=cv2.resize(X,shape,interpolation=cv2.INTER_AREA)
   dst=np.zeros((24,96),np.uint8);dst[:,2:2+shape[0]]=np.clip(m.astype('float32')*(200/max(20,np.percentile(m,97))),0,255)
   patches.append(dst)
  np.savez(file,imgs=np.stack(patches))
 return np.load(file)['imgs']
def labels(p):
 d,ws=json.load(open('ve/'+p+'.json'));return [d[v[0]][0] for v in ws]
def block(i,o,pool=None):
 return nn.Sequential(nn.Conv2d(i,o,3,padding=1,bias=False),nn.BatchNorm2d(o),nn.ReLU(),nn.MaxPool2d(pool) if pool else nn.Identity())
def model():
 return nn.Sequential(block(1,16,2),block(16,32,2),block(32,48,(2,1)),block(48,64),nn.Conv2d(64,96,(3,3),padding=(0,1)),nn.BatchNorm2d(96),nn.ReLU(),nn.Dropout(.15),nn.Conv2d(96,len(alpha),1))
def decode(x):
 return [''.join(alpha[c] for j,c in enumerate(w) if c and (not j or c!=w[j-1])) for w in x.argmax(1).squeeze(1).tolist()]
def run():
 torch.manual_seed(32)
 pages=[p for p in json.load(open('trainurls')) if p!='116v']
 imgs=torch.tensor(np.concatenate([load(p) for p in pages]),dtype=torch.float32).unsqueeze(1)/150
 ss=sum([labels(p) for p in pages],[]);cnt=sum(len(labels(p)) for p in pages[:2])
 print('data',len(ss),cnt,pages[:2],flush=True)
 tr=torch.tensor([([alpha.index(c) for c in s]+[0]*22)[:22] for s in ss])
 lens=(tr>0).sum(1)
 net=model().to(memory_format=torch.channels_last)
 opt=torch.optim.AdamW(net.parameters(),lr=.003);ctc=nn.CTCLoss(zero_infinity=True)
 for epoch in range(32):
  t0=time.time();net.train()
  if epoch in [19,26,30]:opt.param_groups[0]['lr']*=.45
  for ix in (torch.randperm(len(ss)-cnt)+cnt).split(128):
   X=imgs[ix];B=len(ix)
   shift=random.choice([-1,0,1]);X=torch.roll(X,(shift,random.randint(-1,2)),(2,3))
   X=X*(.8+torch.rand(B,1,1,1)*.4)+torch.randn_like(X)*.035
   opt.zero_grad();pred=net(X.contiguous(memory_format=torch.channels_last)).squeeze(2).permute(2,0,1).log_softmax(2)
   loss=ctc(pred,tr[ix],torch.full((B,),pred.shape[0]),lens[ix])
   loss.backward();opt.step()
  net.eval()
  with torch.no_grad():out=sum([decode(net(x)) for x in imgs[:cnt].split(128)],[])
  print(epoch,round(time.time()-t0,1),float(loss.detach()),sum(a==b for a,b in zip(out,ss))/cnt,out[:4],flush=True)
  torch.save(net.state_dict(),'work/tmp.pt');os.replace('work/tmp.pt','work/net.pt')
if __name__=='__main__':run()
