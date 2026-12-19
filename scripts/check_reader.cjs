// Optional DOM tests, Node with jsdom 24. Run from repository root.
const {JSDOM}=require("jsdom"),assert=require("node:assert/strict"),fs=require('node:fs');
for (const suffix of ['.ru','']){
 for(const file of [suffix?'ru':'index',...['history','entries','cards','lexicon','report','archive','logic'].map(x=>x+suffix)]){
 const html=fs.readFileSync('docs/'+file+'.html','utf8');
 const dom=new JSDOM(html,{url:'https://example.org/'+file,runScripts:'outside-only'});
 const w=dom.window,run=src=>require('node:vm').runInContext(src,dom.getInternalVMContext());
 const $=s=>w.document.querySelector(s),all=s=>[...w.document.querySelectorAll(s)];
 w.HTMLElement.prototype.scrollIntoView=()=>{};
 for(const script of all('script')){
  const path=script.getAttribute('src');
  if(path && !path.includes(':')) run(fs.readFileSync('docs/'+path,'utf8'));
  else if(!script.type)run(script.textContent);
 }
 $('.burger').click();assert($('.mnav.open'));$('.burger').click();assert(!$('.mnav.open'));
 if($('#counter')&&$('.art')){
  for(let i=1;i<=6;i++){
   $('#next').click();assert.equal($('.art img:not([hidden])').dataset.f,$('#caption b').textContent);
   assert.equal($('#counter').textContent,'0'+(i%6+1)+' / 06');
  }
  $('#prev').click();assert.equal($('#caption b').textContent,'f112v');
  for(const b of all('[data-status]')){b.click();assert.equal(all('[data-kind]:not([hidden])').length,b.dataset.status==='-1'?5:1)}
  $('#toggle').click();assert($('output').textContent.includes('82'))
 }
 for(const b of all('[data-map]')){
  b.click();assert.equal($('.atlas:not([hidden])').id,b.dataset.map)
  for(const point of all('.atlas:not([hidden]) [data-pin]')){
   point.click();assert.equal($('.atlas:not([hidden]) details[open]').id,point.dataset.pin)
  }
 }
 if(file.startsWith('cards'))assert($('#desk').textContent.includes('cpheor'))
 if(file.startsWith('entries'))assert($('#list').children.length>0)
 console.log(file,'OK'); w.close()
 }
}
