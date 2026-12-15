from base import *
import json
d=read('tokens')
lines={}
for rec,g in d.groupby('record'):
 lines[rec]=[[int(n),'  /  '.join(' '.join(t.word) for _,t in a.groupby('seg'))] for n,a in g.groupby('line')]
p=read('records')
r=p[['page','tag','hand','para','end','sequence','test','record']].values.tolist()
s="""<!doctype html><html lang=ru><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>ASTRA · 264</title><style>
body{max-width:980px;background:#f7f4ed;margin:32px auto;padding:0 18px;font:17px/1.55 system-ui;color:#203a39}h1{font:36px Georgia}input,select{padding:9px;font:inherit;max-width:95%;border:1px solid #99aca7;background:white}summary{cursor:pointer}details{border-bottom:1px solid #bcc9c3;padding:12px 0}code{color:#804322;display:block;overflow-wrap:anywhere}mark{background:#ffde9d}small{color:#486562}article{font-family:monospace;font-size:15px}</style>
<small>ASTRA &nbsp; / &nbsp; 264</small><h1>Записи рукописи Войнича</h1>
<p>Число в скобках показывает количество знаков i в окончании. Например, d[2] соответствует daiin. Ø означает пустую основу. Нажмите на запись, чтобы увидеть строки EVA. Знак ? заменяет неоднозначный токен, / разделяет сегменты.</p>
<input id=page value=f76r placeholder="Лист или часть номера" aria-label="Лист">
<input id=field placeholder="Основа, например d" aria-label="Основа">
<select id=hand><option value="">Все руки</option><option>1<option>2<option>3<option>4<option>5</select>
<select id=part><option value="">Обе части</option><option value=1>Проверка<option value=0>Обучение</select>
<p id=count></p><main></main><script>
const data=DATA,lines=LINES;
const [pg,fd,hd,pt]=document.querySelectorAll('input,select');
function show(){let a=data.filter(([p,t,h,b,e,s,v])=>p.includes(pg.value.trim())&&(!hd.value||hd.value==h)&&(!pt.value||pt.value==v)&&(!fd.value||s.split(' ').some(x=>x.split('[')[0]==fd.value.trim())));
a.sort((x,y)=>x[0].localeCompare(y[0],undefined,{numeric:true})||x[3]-y[3]);
document.getElementById('count').textContent='Записей в выборке — '+a.length;
document.querySelector('main').innerHTML=a.map(([p,t,h,b,e,s,v,id])=>'<details><summary><b>'+p+' · '+b+'–'+e+'</b> '+t+' · рука '+h+' · '+(v?'проверка':'обучение')+'<code>'+(s||'Нет совпадений')+'</code></summary><article>'+lines[id].map(([n,l])=>n+'　'+l.replace(/\\b[a-z]*ai*n\\b/g,'<mark>$&</mark>')).join('<br>')+'</article></details>').join('')}
document.oninput=show;show()</script></html>"""
Path('atlas.html').write_text(s.replace('DATA',json.dumps(r,ensure_ascii=False)).replace('LINES',json.dumps(lines)))
