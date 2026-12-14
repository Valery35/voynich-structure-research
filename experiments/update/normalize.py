from corpus import *
for tag in ['ZL','IT']:
    build(tag)
    lines = (Path('work') / (tag+'.txt')).read_text().splitlines(True)
    Path(tag+'.txt').write_text(''.join(line for line in lines if line.split()[1][1]=='B'))
with open('dante.txt','w') as f:
    for i, words in enumerate(cantos(), 1):
        print('c'+str(i),'DA1',i,*words,file=f)
