(() => {
const ru=document.documentElement.lang==='ru', t=(r,e)=>ru?r:e, lang=ru?0:1;
const {cards,lines}=ASTRA, keys=Object.keys(cards), $=id=>document.getElementById(id);
const rom=['','I','II','III','IV'], fol=a=>a.split('.')[0];
const value=w=>{const m=w.match(/a(i{0,3})n$/);return m?m[1].length+1:0};
const label=t('Подписи и рисунки','Labels and drawings');
const logic=t('logic.ru.html','logic.html')+'#f96r';
const repo='https://github.com/Valery35/voynich-structure-research/blob/main/';
const names={Q:t('Тетрадь 20','Quire 20'),H:t('Травник','Herbal'),E:'f58'};
let mode='both', current, active;
$('desk').innerHTML=`
<div class="eyebrow">ASTRA · MS 408 / 376–378</div>
<h1>${label}</h1>
<p>${t('30 форм в 33 подписях. Рисунок показывает окружение надписи. Какой именно предмет она называет, пока неизвестно.','30 forms in 33 labels. Each image shows the area around a label. Its precise referent remains unknown.')}</p>
<div class="catalog"><aside>
<label for="lookup">${t('Слово или лист','Word or folio')}</label>
<input id="lookup" autocomplete="off" placeholder="cpheor, f96r…">
<select id="filter" aria-label="${t('Сосед в тетради 20','Neighbor in Quire 20')}">
<option value="all">${t('Все карточки','All entries')}</option>
${rom.map((v,i)=>`<option value="${i}">${i?'Q20 · '+t('сосед ','neighbor ')+v:t('Q20 · без индекса','Q20 · no index')}</option>`).join('')}</select>
<div id="found" aria-live="polite"></div><div id="list"></div></aside>
<div id="object"></div></div>
<details id="method"><summary>${t('Как читать числа и связи','How to read numbers and links')}</summary>
<p>${t('Условная шкала окончаний','Provisional scale of endings')} · an = I · ain = II · aiin = III · aiiin = IV. ${t('Римские цифры введены нами. Они отмечают форму слова. Принадлежность чисел объекту, мера и значение свойства не установлены. Знак ? означает пропуск в выборке.','We supply the Roman numerals to mark word forms. Attribution to an object, units and property meanings remain unknown. A ? indicates a gap in the sample.')}</p>
<p>${t('В таблице Q20 учитываем только совпавшие в IT и ZL тройки «слева — подпись — справа», включая границы строк. Каждый сосед считается отдельно. В строках ниже выделены все подходящие окончания, даже далекие. f58 учтен отдельно. Перекрестные ссылки показывают общую страницу в одном разделе.','Q20 counts use only matching IT and ZL triples of left neighbor, label and right neighbor, including line edges. Each neighbor counts separately. Line views mark every matching ending, even distant ones. We keep f58 separate. Links indicate a shared page within a section.')}</p>
<a href="${repo}experiments/378/catalog.tsv">${t('Таблица','Table')}</a> · <a href="${repo}scripts/cards/build.py">${t('Расчет','Calculation')}</a> · <a href="https://collections.library.yale.edu/catalog/2002046">Yale · Beinecke MS 408</a></details>
<dialog id="zoom"><button autofocus>× ${t('Закрыть','Close')}</button><img alt=""></dialog>`;
function list(){
 const q=$('lookup').value.trim().toLowerCase(), f=$('filter').value;
 const matches=keys.filter(k=>{
  const c=cards[k];
  return (f==='all'||(f==='0'?!c.counts.some(Boolean):c.counts[f-1])) &&
    [k,...c.images.map(i=>i.ref),...c.Q,...c.H,...c.E].some(s=>s.startsWith(q));
 });
 $('found').textContent=matches.length+' / 30';
 $('list').innerHTML=matches.map(k=>`<a href="#${k}" ${k===current?'aria-current="page"':''}><img loading="lazy" src="cards/${cards[k].images[0].ref}.jpg" alt=""><span>${k}<small>${cards[k].images.map(i=>i.ref).join(' · ')}</small></span></a>`).join('')||t('Совпадений нет','No matches');
}
function splitFields(words){
 const fields=words.flatMap((w,i)=>{
  const n=value(w);
  if(!n)return [];
  const stem=w.replace(/ai{0,3}n$/,'');
  const role=w===current?t('подпись','label'):words[i+1]===current?t('слева','left'):words[i-1]===current?t('справа','right'):t('в строке','elsewhere');
  return [`<span>${role} · <strong>${stem||'∅'}</strong> + ${w.slice(stem.length)} → ${rom[n]}</span>`];
 });
 return '<div class="fields">'+(fields.join('')||t('Нет окончаний шкалы','No matching endings'))+'</div>';
}
function sample(a){
 active=a;
 const [it,zl,h,s,c]=lines[a];
 const header=`<b>${a}</b> · ${t('писец','hand')} ${h} · ${s} · Currier ${c}`;
 $('sample').innerHTML=`<p>${header}</p><div class="modes">${['both','IT','ZL'].map(m=>`<button data-mode="${m}" aria-pressed="${mode===m}">${m==='both'?t('Обе версии','Both readings'):m}</button>`).join('')}</div>`+
 [it,zl].map((words,j)=>{
  const v=j?'ZL':'IT';
  if(mode!=='both'&&mode!==v)return '';
  return `<div class="reading"><b>${v}</b><div>${words.map(w=>{
   const d=value(w), tag=d?`<sup>${rom[d]}</sup>`:'';
   return `<span class="${w===current?'key':d?'num':''}">${w}${tag}</span>`;
  }).join(' ')}${splitFields(words)}</div></div>`;
 }).join('');
 document.querySelectorAll('#object [data-line]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.line===a));
}
function show(scroll){
 current=keys.includes(location.hash.slice(1))?location.hash.slice(1):keys[0];
 const k=current,c=cards[k],i=keys.indexOf(k),all=[...c.H,...c.Q,...c.E];
 document.querySelectorAll('.langs a').forEach(a=>a.hash=k);
 document.title=k+' · '+label+' · ASTRA';
 const related=Object.entries(c.related).sort((a,b)=>b[1].flat().length-a[1].flat().length);
 const jump=(a,name)=>`<button data-line="${a}">${name||a}</button>`;
 $('object').innerHTML=`<div class="turns"><a href="#${keys[(i+29)%30]}">← ${keys[(i+29)%30]}</a><span>${i+1} / 30</span><a href="#${keys[(i+1)%30]}">${keys[(i+1)%30]} →</a></div>
 <h2>${k}</h2><div class="stats">${t('Строки','Lines')}　${['H','Q','E'].map(g=>names[g]+' · '+c[g].length).join('　')}</div>
 <div class="plate"><div>${c.images.map(img=>`<figure><button data-zoom="${img.ref}" aria-label="${t('Увеличить','Enlarge')} ${img.ref}"><img src="cards/${img.ref}.jpg" alt="${img.desc[lang]}"></button><figcaption>${img.ref} · Yale ${img.scan} ↗</figcaption><p>${img.desc[lang]}</p></figure>`).join('')}</div>
 <div class="notes"><div class="eyebrow">${t('Числовые соседи','Numerical neighbors')} · Q20</div>
 <div class="counts">${c.counts.map((v,n)=>`<span>${rom[n+1]}<b>${v}</b></span>`).join('')}</div>
 <small>${t('Число соседних позиций в совпавших тройках IT и ZL. Степень самого объекта неизвестна.','Neighbor counts in matching IT and ZL triples. The object’s own degree is unknown.')}</small>
 <p>${c.note[lang]}</p></div></div>
 <section id="context"><h3>${t('Подпись в тексте','Label in context')}</h3>
 <div id="sample"></div>
 <small>${t('Основа + окончание. ∅ — нет основы. Условная шкала','Stem + ending. ∅ means no stem. Proposed scale')} · an I / ain II / aiin III / aiiin IV · <a href="#method" id="help">${t('Методика','Method')}</a></small>
 <div class="examples">${c.examples.map(([a,x,y])=>jump(a,a+' · '+[x,k,y].map(w=>w?(w+' '+rom[value(w)]).trim():'∣').join(' '))).join('')||t('В тетради 20 согласованных троек с числовым соседом нет.','No matched triples with a numerical neighbor in Quire 20.')}</div>
 <details><summary>${t('Все строки выборки','All sampled lines')} · ${all.length}</summary>${['H','Q','E'].map(g=>c[g].length?`<p>${names[g]}</p>${c[g].map(a=>jump(a)).join('')}`:'').join('')}</details></section>
 <h3>${t('Общие страницы','Shared pages')}</h3>
 ${['cpheor','cheody','sheol','okol'].includes(k)?`<p><a href="${logic}">f96r · ${t('Растение с поникшей верхушкой','Plant with a drooping head')} →</a></p>`:''}
 <div class="related">${related.map(([o,sets])=>`<a href="#${o}"><strong>${o} ↗</strong><small>${sets.flat().join(' · ')}</small></a>`).join('')}</div>`;
 sample(c.focus);list();
 const sel=$('list').querySelector('[aria-current]');
 if(sel){$('list').scrollTop=sel.offsetTop;$('list').scrollLeft=sel.offsetLeft;}
 if(scroll)$('object').scrollIntoView();
}
$('lookup').oninput=list;$('filter').onchange=list;
$('desk').addEventListener('click',e=>{
 const a=e.target.closest('a'),b=e.target.closest('button');
 if(a?.id==='help'){e.preventDefault();$('method').open=true;$('method').scrollIntoView();return}
 if(a?.hash==='#'+current&&a.getAttribute('href').startsWith('#'))$('object').scrollIntoView();
 if(!b)return;
 if(b.dataset.mode){mode=b.dataset.mode;sample(active)}
 if(b.dataset.line){sample(b.dataset.line);$('context').scrollIntoView()}
 if(b.dataset.zoom){
  const img=$('zoom').querySelector('img');img.src=b.firstChild.src;img.alt=b.firstChild.alt;
  $('zoom').showModal();
 }
 if(b.closest('dialog'))$('zoom').close();
});
window.addEventListener('hashchange',()=>show(true));
show(false);
})();
