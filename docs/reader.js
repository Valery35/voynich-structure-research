(()=>{
 const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];
 const burger=$('.burger'),menu=$('.mnav');
 function show(on){menu.classList.toggle('open',on);burger.setAttribute('aria-expanded',on)}
 burger.onclick=()=>show(!menu.classList.contains('open'));
 document.addEventListener('keydown',e=>{if(e.key==='Escape')show(false)});
 document.addEventListener('click',e=>{if(!burger.contains(e.target))show(false)});
 const photos=all('.art img');
 if(photos.length){
  let i=0;
  function flip(by){
   i=(i+by+photos.length)%photos.length;const el=photos[i];
   photos.forEach(x=>x.hidden=x!==el);
   $('#caption').href=el.dataset.url;$('#caption b').textContent=el.dataset.f;
   $('#caption').lastChild.textContent='　'+el.alt;
   $('#counter').textContent='0'+(i+1)+' / 06';
  }
  $('#next').onclick=()=>flip(1);$('#prev').onclick=()=>flip(-1);
  const viewer=$('#viewer');
  $('#enlarge').onclick=()=>{
   $('#full').href=$('#viewer img').src=photos[i].src;
   $('#viewer img').alt=photos[i].alt;viewer.showModal()
  };
  $('#viewer button').onclick=()=>viewer.close();
  viewer.onclick=e=>{if(e.target===viewer)viewer.close()};
  all('[data-status]').forEach(b=>b.onclick=()=>{
   all('[data-status]').forEach(a=>a.setAttribute('aria-pressed',a===b));
   all('[data-kind]').forEach(a=>a.hidden=b.dataset.status!=='-1'&&a.dataset.kind!==b.dataset.status)
  });
  const locate=()=>{
   const target=document.getElementById(decodeURIComponent(location.hash.slice(1)));
   if(!target)return;
   for(let p=target.parentElement;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;
   target.scrollIntoView();
  };
  addEventListener('hashchange',locate);locate();
  if(['#ru','#en'].includes(location.hash))location.replace('essay.html'+location.hash)
 }
 function map(k){
  all('.atlas').forEach(x=>x.hidden=x.id!==k);
  all('[data-map]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.map===k))
 }
 if($('.atlas')){
  all('[data-map]').forEach(b=>b.onclick=()=>map(b.dataset.map));
  function pin(id){
   const el=document.getElementById(id);
   el.closest('.atlas').querySelectorAll('details').forEach(d=>d.open=d===el);
   el.closest('.atlas').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.pin===id))
  }
  all('[data-pin]').forEach(b=>{
   const d=document.getElementById(b.dataset.pin);
   b.onclick=()=>pin(d.id);
   d.querySelector('summary').onclick=e=>{e.preventDefault();pin(d.id)}
  });
  map('italy');pin('italy0');pin('europe0');
 }
})();
