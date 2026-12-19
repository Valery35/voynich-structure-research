const {JSDOM}=require('jsdom'),fs=require('fs'),assert=require('assert');
for(let s of ['.ru','']){
 const read=p=>fs.readFileSync('docs/'+p,'utf8');
 let {window:w}=new JSDOM(read('lexicon'+s+'.html'),{url:'https://test.local/lexicon',runScripts:'outside-only'});
 w.eval(read('attestations.js')+'\n'+read('glossary.js'));
 let el=id=>w.document.getElementById(id);
 console.log(el('stats').textContent,el('detail').textContent.slice(0,125));
 assert(el('detail').textContent.includes('4 / 4'));
 el('stable').checked=true;el('stable').oninput();assert.equal(el('choices').children.length,20);
 el('clearAll').click(); el('word').value='dain chey';el('word').oninput();assert(el('detail').textContent.includes('8 / 8'));
 el('subject').value='B';el('subject').oninput();console.log(el('detail').textContent.slice(0,135));assert(el('detail').textContent.includes('4 / 4'));
 el('clearAll').click();el('hand').value='3';el('hand').oninput();el('subject').value='S';el('subject').oninput();el('currier').value='A';el('currier').oninput();assert(el('stats').textContent.endsWith('80'));
}
