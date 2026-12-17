"""Check preselected loci in pinned IVTFF files. Does not test discovery probabilities."""
import hashlib, re, sys, csv
from pathlib import Path
here=Path(__file__).resolve().parent
inputs=Path(sys.argv[1])
tests=[
 ('283','f72r1.9 f78v.31 f86v5.3 f106v.29','otaiin otain'),
 ('314','f76r.12','keey dain saiin'),
 ('378','f96r.5 f100v.17','qokeol okol'),
 ('378','f96r.6 f100r.26','chol cholody'),
 ('379','f104v.27','sheol sheol sheol'),
 ('394','f80r.45','okain shedy qokan chedy qotain'),
 ('394','f103v.25','sain olkeeey qokan oteedy qotain'),
 ('418','f80r.30','qokain shedy okaiin shey'),
 ('418','f82v.22','qokain chedy qolkshey qotal shey'),
 ('418','f111v.39','qokain chedy lkeey shey')]
pairs={'f83v.8':'qokaiin okaiin','f113r.51':'qokaiin okaiin','f80v.3':'qokaiin otaiin',
       'f105r.21':'saiin okaiin','f76v.33':'saiin otaiin'}
evidence=[]
for line in (here.parent/'264/inputs.sha256').read_text().splitlines():
    digest,path=line.split()
    if not path.endswith('-n.txt'):continue
    f=inputs/Path(path).name
    tag=f.name[:2]
    assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
    words={};meta={};starts=set()
    for row in f.read_text().splitlines():
        if re.match(r'^<f[^.>]+>',row):
            m=dict(re.findall(r'\$(\w)=(\S)',row))
        loc=re.match(r'^<(f[^.]+\.\d+),.([PL])[^>]*>\s*(.*)',row)
        if not loc:continue
        pos,kind,raw=loc.groups()
        meta[pos]=(m.get('H','?'),m['Q']+m['B'])
        if kind=='P' and '<%>' in raw:starts.add(pos)
        words[pos]=re.sub('<[^>]*>','',raw.replace('<->','.? .')).replace(' ','').split('.')
    def emit(stage,pos,rule,fragment):
        evidence.append((tag,stage,pos,*meta[pos.split()[0]],rule,fragment))
    for stage,places,frag in tests:
        for loc in places.split():
            assert ' '+frag+' ' in ' '+' '.join(words[loc])+' ',(tag,loc)
            emit(stage,loc,'contiguous',frag)
    for pos,pair in pairs.items():
        w=[x for x in words[pos] if re.fullmatch('[a-z]*aiin',x)]
        assert any([a,b]==pair.split() for a,b in zip(w,w[1:]))
        emit(388,pos,'aiin filter',pair)
    for i in [24,46]:
        locs=[f'f106r.{i}',f'f106r.{i+1}']
        v=[w for loc in locs for w in words[loc] if re.fullmatch('[a-z]*ai{0,3}n',w)]
        assert [w[::-1].index('a') for w in v]==[3,3,3,2,2,2],(tag,v)
        emit(411,' '.join(locs),'an/ain/aiin/aiiin filter',' '.join(v))
    a=[p for p in starts if re.fullmatch('pcho[a-z]*',words[p][0])]
    b=[p for p in a if 'olkeedy' in words[p][1:]]
    assert len([p for p in a if meta[p][1]!='T5'])=={'ZL':30,'IT':34}[tag]
    assert sorted(b)==['f112v.15','f112v.20','f112v.27']
    assert 'f115v.18' in a and 'f115v.18' not in b
    for p in sorted(b)+['f115v.18']:
        emit(340,p,'opening',words[p][0]+' '+('yes' if p in b else 'no'))
    print(tag,'outside T5',len([p for p in a if meta[p][1]!='T5']),'hits',len([p for p in b if meta[p][1]!='T5']))
    assert words['f104r.45'][-2:]==['otaiin','otain' if tag=='IT' else 'otaiin']
    emit(283,'f104r.45','disagreement',' '.join(words['f104r.45'][-2:]))
with open(sys.argv[2],'w',encoding='utf8',newline='') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow('reading stage locus hand sheet rule fragment'.split())
    writer.writerows(evidence)
