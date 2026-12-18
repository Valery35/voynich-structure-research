exec(open('experiment.py').read().split('def percentile')[0])
import os
def defs(f,start,stop,**kw):
 s=Path(f+'.py').read_text()
 env=dict(collections=collections,re=re,random=random,os=os,**kw)
 exec(s[s.index(start):s.index(stop)],env)
 return types.SimpleNamespace(**env)
D=defs('debuts','SIGNES =','def chaine2',RACINE='.')
F3=defs('fabriquer3','SIGNES =','F1.retoucher')
F4=defs('fabriquer4','SIGNES =','def mesurer',D=D,F3=F3,F1=types.SimpleNamespace(**scope))
R=json.load(open('REGLAGES6_A.json'))
stats=[];results=[]
for L in 'AB':
 pp=[p for p in D.lire('inputs/ZL3b-n.txt') if p['langue']==L]
 lines=[[w or '?' for w in ww] for p in pp for _,ww in p['lignes'] if len(p['lignes'])>=2]
 F4.section.__globals__['D'].lire=lambda path:pp
 mep,res,V,mq=F4.section(L,R['reserve'])
 D=defs('debuts','SIGNES =','def chaine2',RACINE='.')
 F3.CHAINE.clear();F3.CHAINE.update(F3.apprendre(res))
 actual=measure(lines);sim=[]
 for seed in range(301,331):
  fake=F4.fabriquer(mep,res,R,mq,seed)
  sim.append(measure(sum(fake,[])))
 for name,z in zip(['raw']+list(range(301,331)),[actual]+sim):results.append(['ZL3b',L,name,*z])
 for i,name in enumerate(['n-l','r-l','y-n_q']):
  a=[z[i] for z in sim];stats.append(['ZL3b',L,name,len(mep),len(lines),actual[i],min(a),sum(a)/len(a),max(a)])
save('model6','version currier metric pages lines actual low mean high',stats)
save('seeds6','version currier seed n_l r_l y_n_q n_o_or_qo n_q_given_o l_o_or_qo l_q_given_o r_o_or_qo r_q_given_o y_o_or_qo y_q_given_o',results)
