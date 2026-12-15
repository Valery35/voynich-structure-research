const exams=EXAMDATA;
for(const box of document.querySelectorAll('.exam')){
 const lang=box.closest('article').lang,ru=lang==='ru',qs=exams[lang];
 let n=0,score=0;
 function add(tag,txt){let e=document.createElement(tag);e.textContent=txt;box.append(e);return e}
 function show(focus){
  box.replaceChildren();
  const head=add('strong',n===5?(ru?'Протокол аттестации':'Examination record'):(ru?'Билет ':'Slip ')+(n+1)+' / 5');
  head.tabIndex=-1;if(focus)head.focus({preventScroll:true});
  if(n===5){
   add('p',(ru?'Верных ответов — ':'Correct answers — ')+score+' / 5.');
   add('p',score===5?(ru?'Работа сдана к вечернему звону. Все пятеро остаются в городе.':'Delivered by vespers. All five men stay in town.'):(ru?'Маттео зажег свечу. Еще есть время сверить записи.':'Matteo has lit a candle. There’s still time to check the work.'));
   add('button',ru?'Сдать заново':'Try again').onclick=()=>{n=score=0;show(true)};return;
  }
  const [q,options,key,hint]=qs[n];
  add('p',q);
  options.forEach((opt,i)=>{
   const btn=add('button',opt);
   btn.onclick=()=>{
    if(i===key)score++;
    [...box.querySelectorAll('button')].forEach((el,j)=>{el.disabled=true;if(j===key)el.className='right';else if(j===i)el.className='wrong'});
    add('p',(i===key?(ru?'Верно. ':'Correct. '):(ru?'Разберем. ':'Let’s check. '))+hint).setAttribute('role','status');
    let next=add('button',n===4?(ru?'Узнать итог':'See result'):(ru?'Следующий билет →':'Next slip →'));
    next.onclick=()=>{n++;show(true)};next.focus({preventScroll:true})
   }
  })
 }
 show(false)
}
