(()=>{
const ru=document.documentElement.lang=='ru', t=(a,b)=>ru?a:b, $=id=>document.getElementById(id);
const [keys,forms,counts]=ASTRA_DATA, words=Object.keys(forms);
const topics={H:t('Травник','Herbal'),P:t('Фармация','Pharmaceutical'),B:t('Купальни','Bathing'),S:t('Записи со звездами','Starred entries'),A:t('Астрономия','Astronomy'),Z:t('Зодиак','Zodiac'),C:t('Космологические схемы','Cosmological diagrams'),T:t('Прочие тексты','Other text')};
const types={P:t('Строка текста','Text line'),L:t('Подпись','Label'),C:t('По кругу','Circular'),R:t('По радиусу','Radial')};
const opts=(id,map)=>Object.entries(map).forEach(([k,v])=>$(id).add(new Option(v,k)));
opts('subject',topics);opts('locus',types);opts('hand',Object.fromEntries(['1','2','3','4','5'].map(x=>[x,x])));opts('currier',{A:'A',B:'B','?':t('Не указан','Unassigned')});
const bridge='aiin al ar cheky cheol chol daiin dair dal dar kar okal or otaiin otal qokaiin qokal qokar sheey shol'.split(' ');
const cards=Array.from(document.querySelectorAll('.term'));
const filters=['subject','hand','currier','locus'], match=(h,l,b,k)=>[b,h,l,k].every((x,j)=>!$(filters[j]).value||$(filters[j]).value===x);
function level(rows){
 const yes=rows.filter(r=>r[5]=='='),n=rows.length,sheets=new Set(yes.map(r=>r[8])).size;
 const code=!n?0:!yes.length?1:yes.length===1?2:yes.length>=5&&yes.length/n>=.8&&sheets>=2?4:3;
 return [code,yes.length,n,sheets];
}
const labels=t(['Нет примеров','Расхождение','Единичное','Повторное','Устойчивое'],['No examples','Disagreement','Single match','Repeated','Consistent']);
let focus='cpheor';
function draw(){
 const search=$('word').value.toLowerCase().trim(),pool=counts.filter(([h,l,b,i,q,k])=>match(h,l,b,k)).reduce((acc,r)=>acc+r[6],0);
 let data=words.filter(w=>w.includes(search)&&(!$('stable').checked||bridge.includes(w))).map(w=>{
 let r=forms[w].filter(([a,h,l,i,k,m,b])=>match(h,l,b,k));return {w,r,v:level(r)}
 }).filter(x=>(x.r.length||x.w==search||!filters.some(f=>$(f).value))&&(!$('rank').value||x.v[0]==$('rank').value));
 data.sort((a,b)=>(b.w===search)-(a.w===search)||b.v[0]-a.v[0]||b.v[1]-a.v[1]||a.w.localeCompare(b.w));
 let curr=data.find(x=>x.w==focus)||data[0];
 $('stats').textContent=t('Форм в выборке — ','Forms in selection — ')+data.length+t(' · Сопоставимых адресов — ',' · Comparable loci — ')+pool;
 $('choices').innerHTML=data.map(({w,v})=>'<button data-w="'+w+'" aria-pressed="'+(w==curr?.w)+'"><b>'+w+'</b><small>'+labels[v[0]]+' · '+v[1]+' / '+v[2]+'</small></button>').join('');
 if(!curr){$('detail').textContent=t('Совпадений нет. Измените условия.','No matches. Change the filters.');return}
 let {w,v,r}=curr;focus=w;
 const hist=(col,map)=>{const a={};for(const row of r)if(row[5]=='=')a[row[col]]=(a[row[col]]||0)+1;return Object.entries(a).map(([k,n])=>(map[k]||k)+' × '+n).join(' · ')||'—'};
 const Z=r.filter(a=>a[5]=='Z').length;
 const notes=keys.flatMap((list,j)=>list.includes(w)?['<a href="#term'+j+'">'+cards[j].querySelector('h3').textContent+'</a>']:[]);
 let grouped={};for(const [a,h,l,i,k,m,b,q,s] of r){
 let id=[topics[b],h,l,s,topics[i],types[k],m=='='?t('Обе','Both'):m=='Z'?'ZL':'IT'].join(' · ');
 (grouped[id]??=[]).push(a)}
 $('detail').innerHTML='<h3>'+w+'</h3><p><strong>'+labels[v[0]]+t(' чтение',' reading')+'</strong> · '+v[1]+' / '+v[2]+t(' адресов. Только ZL — ',' loci. ZL only — ')+Z+t(', только IT — ',', IT only — ')+(v[2]-Z-v[1])+'.</p><p>'+t('Значение не установлено.','Meaning unconfirmed.')+'</p><dl>'+[[t('Раздел знаний','Subject'),hist(6,topics)],[t('Писец','Hand'),hist(1,{})],['Currier',hist(2,{})],[t('Вид записи','Locus type'),hist(4,types)],[t('Двойных листов','Bifolia'),v[3]]].map(([k,x])=>'<dt>'+k+'</dt><dd>'+x+'</dd>').join('')+'</dl><p>'+notes.join(' · ')+'</p><details><summary>'+t('Адреса и расхождения','Loci and disagreements')+'</summary><small>'+t('Раздел · писец · Currier · двойной лист · тип страницы · вид записи · чтение','Subject · hand · Currier · bifolium · page type · locus · reading')+'</small>'+Object.entries(grouped).map(([k,v])=>'<p><b>'+k+'</b><br>'+v.join(', ')+'</p>').join('')+'</details>';
}
opts('rank',Object.fromEntries(labels.map((v,i)=>[i,v])));
function reset(){for(let f of filters.concat(['rank','word']))$(f).value='';$('stable').checked=false;focus='cpheor';draw()}
$('clearAll').onclick=reset;$('choices').onclick=e=>{let b=e.target.closest('button');if(b){focus=b.dataset.w;draw();$('choices').querySelector('[aria-pressed=true]').focus({preventScroll:true})}};
for(let f of filters.concat(['rank','stable','word']))$(f).oninput=()=>{if(f=='word')focus=$('word').value.toLowerCase().trim();draw();$('choices').scrollTop=0};
cards.forEach((card,j)=>{
 card.id='term'+j;
 let p=document.createElement('p');p.className='rates';
 if(j>=keys.length)p.textContent=t('Зодиак · поздняя приписка · месяц определяется по ряду. Точное написание и рука требуют отдельной проверки.','Zodiac · later annotation · month identified by sequence. Spelling and hand require separate assessment.');
 else for(let w of keys[j]){let v=level(forms[w]);let b=document.createElement('button');b.textContent=w+' · '+labels[v[0]]+' '+v[1]+'/'+v[2];b.onclick=()=>{reset();$('word').value=focus=w;draw();$('desk573').scrollIntoView()};p.append(b)}
 card.querySelector('h3').after(p)
});
function initial(){let w=new URLSearchParams(location.search).get('word');if(words.includes(w))$('word').value=focus=w;draw();if(location.hash.startsWith('#term'))$(location.hash.slice(1))?.scrollIntoView()}
initial()
})();
