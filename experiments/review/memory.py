"""Reproduce the two cross-hand comparisons from ASTRA 346 on stage 340 tokens."""
import pandas as pd
import numpy as np
from pathlib import Path
import sys
tokens = pd.read_table(sys.argv[1], keep_default_na=False)
reference = pd.read_table(Path(__file__).with_name('manual.tsv'))
for t,g in tokens[tokens.hand.isin(list('12345'))].groupby('t'):
    g=g.copy()
    g['block']=(g.page.ne(g.page.shift()) | g.line.ne(g.line.shift()) | g.pos.diff().ne(1)).cumsum()
    d=g[g.w.str.endswith(('ey','edy'))].copy()
    d['y']=d.w.str.endswith('edy').astype(int)
    d['prior']=d.groupby('block').y.shift().fillna(-1)
    d['stem']=d.w.str.replace('ed?y$','',regex=True)
    for train,test in [('2','3'),('3','2')]:
        u=d[d.hand==test].copy()
        a=d[(d.hand==train)&~d.sheet.isin(u.sheet)].copy()
        assert len(a) and not set(u.sheet)&set(a.sheet)
        top=a.stem.value_counts().index[:10]
        for frame in [u,a]:
            frame['row']=frame.stem.where(frame.stem.isin(top),'*')
        for model,fields in [('base',['row']),('one',['row','prior'])]:
            b=a.groupby(fields).y.agg(['sum','size']).reset_index()
            b['p']=(b['sum']+1)/(b['size']+2)
            v=u[fields].merge(b,on=fields,how='left',validate='many_to_one').p.to_numpy()
            if model=='base':
                base=np.where(np.isnan(v),.5,v)
            p=np.where(np.isnan(v),base,v)
            y=u.y.to_numpy()
            hits=((p>=.5)==y).sum()
            bits=-np.log2(np.where(y,p,1-p)).mean()
            r=reference.query('t==@t and train==@train_id and test==@test_id and model==@model and group=="all"',
                              local_dict=dict(t=t,train_id=int(train),test_id=int(test),model=model)).iloc[0]
            print(t,train,test,model,hits,len(y),round(bits,5))
            assert hits==r.correct and len(y)==r.n and abs(bits-r.bits)<1e-6
