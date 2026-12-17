from pathlib import Path
import csv,json
def table(n):return list(csv.DictReader(open(n+'.tsv'),delimiter='\t'))
data=[r for r in table('shuffle') if r['tag'] in ('split','robust')]
html="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>ASTRA 421 · Avicenna / Авиценна</title>
<style>body{background:#f8f4e8;color:#183c34;max-width:920px;margin:auto;padding:5vw 5vw 8vw;font:18px/1.53 system-ui}a,b,small{color:#99371b}a{font-weight:bold}nav{display:flex;justify-content:space-between}h1,h2{font:normal clamp(32px,5vw,63px)/1.08 Georgia}h2{font-size:30px;margin-top:1.6em}article{background:white;padding:1em 4%;border-left:4px solid #ad4523;margin:1.4em 0}select{font:inherit;max-width:100%;display:block;padding:.35em;color:inherit;background:white}label{font-size:.85em}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}code{font-size:1.04em}strong{background:#f5e2af}footer{margin-top:42px;border-top:1px solid;padding-top:20px}output{font:26px Georgia}p{max-width:74ch}</style>
<nav>ASTRA / 421 <a id="lang"></a></nav><main id="main"></main>
<script>
const data=DATA,ru=location.search.includes('ru'),f=(e,r)=>ru?r:e;
document.documentElement.lang=f('en','ru');
const el=id=>document.getElementById(id);
el('lang').href=ru?'?en':'?ru';el('lang').textContent=f('Русский','English');
const repo='https://github.com/Valery35/voynich-structure-research/tree/v1.0.6/experiments/421';
const pick=(id,label,list)=>'<label>'+label+'<select id="'+id+'">'+list.map(([v,s])=>'<option value="'+v+'">'+s+'</option>').join('')+'</select></label>';
el('main').innerHTML=`<h1>${f('Can we read “cold and dry”?','Как прочитать «холодное и сухое»?')}</h1>
<p>${f('In Avicenna, 19 of 20 explicit cold–dry pairs rise. But of 42 transitions from I to II only 19 are cold. Forty are dry. Can the pattern identify four signs?','У Авиценны в 19 из 20 развернутых описаний холодных и сухих средств вторая степень выше первой. Но из 42 переходов I → II только 19 относятся к холодным средствам. К сухим относятся 40. Поможет ли это прочесть четыре знака?')}</p>
<h2>${f('Two hands, one frame','Две руки, одна рамка')}</h2>
<article><a href="https://collections.library.yale.edu/iiif/2/1006218/full/full/0/default.jpg">f80r.45 ↗</a> · M5<br><code>okain shedy <strong>qokan</strong> chedy <strong>qotain</strong></code><hr>
<a href="https://collections.library.yale.edu/iiif/2/1006255/full/full/0/default.jpg">f103v.25 ↗</a> · T1<br><code>sain olkeeey <strong>qokan</strong> oteedy <strong>qotain</strong></code></article>
<p>${f('Hide the last ending on f103v. Four other examples on M5 favor qotain after a qok stem. Reversing the test gives a tie. Neither frame contains al/ar. The property test below uses a separate selection.','Скроем последнее окончание на f103v. Четыре других примера с M5 подсказывают qotain после основы qok. В обратную сторону ничья. Внутри обеих рамок нет al/ar. Ниже проверяем свойства на отдельно отобранных фрагментах.')}</p>
<h2>${f('Try all eight mappings','Проверьте восемь таблиц')}</h2>
<section>${pick('hand',f('Hand','Рука'),[['123',f('All three','Все три')],['1','1'],['2','2'],['3','3']])}
${pick('reference',f('Avicenna','Авиценна'),[['explicit',f('Two grades','Две степени')],['inclusive',f('Include shared','Включить общие')]])}
${pick('mode',f('Compare','Сравнение'),[['sign',f('Direction','Направление')],['full',f('Exact pairs','Пары целиком')],['conditional',f('Second given first','Вторая по первой')]])}
${pick('tag',f('Spacing','Границы'),[['split','IT + ZL'],['robust',f('Strict','Строго')]])}
${pick('reverse',f('Read grades','Порядок степеней'),[['0','→'],['1','←']])}</section>
<article aria-live="polite"><small>${f('BEST FIT · HYPOTHESIS','ЛУЧШАЯ ПОДГОНКА · ГИПОТЕЗА')}</small><p><output id="result"></output></p><div id="stat"></div></article>
<p>${f('Lower scores are better. Each shuffle keeps the grade pairs and reassigns markers within each hand and sheet, then picks the best mapping again. A high p means shuffled data often fit at least as well.','Меньше битов лучше. В каждом перемешивании сохраняем пары степеней и перераспределяем маркеры внутри руки и пергамента. Снова выбираем лучшую таблицу. Высокое p означает, что случайные таблицы часто дают не худший результат.')}</p>
<p>${f('81 of 121 spans have equal endings. With a sheet held out, adding markers worsens prediction from 1.132 to 1.237 bits. No stable translation. I–IV are labels for an, ain, aiin, aiiin.','В 81 из 121 фрагмента окончания равны. На других пергаментах добавление маркеров ухудшает прогноз с 1,132 до 1,237 бита. Устойчивого перевода нет. I–IV обозначают окончания an, ain, aiin, aiiin.')}</p>
<footer><a href="${repo}">${f('Report, code and data','Отчет, код и данные')} ↗</a> · <a href="https://astra-voynich.burblingblock8.chatgpt.site/">ASTRA</a><p>Beinecke MS 408 · Yale University Library / IT 2a · ZL 3b / OpenITI · Ibn Sina II</p></footer>`;
function show(){let r=data.find(a=>[...document.querySelectorAll('select')].every(e=>e.value===a[e.id]));
const names={C:f('cold','холод'),D:f('dry','сухость'),H:f('hot','тепло'),M:f('moist','влажность')};
el('result').textContent=[...r.best].map((s,i)=>['al','ar','ch','sh'][i]+' = '+names[s]).join(' · ');
el('stat').textContent=r.bits+f(' bits per span · shuffled mean ',' бита на пример · среднее после перемешивания ')+r.null_mean+' · p = '+r.p;}
document.querySelectorAll('select').forEach(e=>e.onchange=show);show()</script></html>"""
Path('421.html').write_text(html.replace('DATA',json.dumps(data)))
