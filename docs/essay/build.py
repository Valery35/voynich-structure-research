from pathlib import Path as P
import re,base64,subprocess
import os, zipfile
os.chdir(P(__file__).resolve().parent)
root=P.cwd().parent
css='\n'.join((root/'style.css').read_text().splitlines()[:6])
css=re.sub(r'url\(([^)]+)\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode((root/m[1]).read_bytes()).decode()+')',css)
for f in sorted(root.glob('fonts/*LICENSE*')):css+='\n/*'+f.read_text()+'*/'
css+="""
*{box-sizing:border-box}body{background:#faf6eb;color:#19352e;margin:0 auto;width:min(90%,760px);font:18px/1.68 Plex,system-ui,sans-serif;padding-bottom:80px}header{display:flex;align-items:center;gap:12px;padding:24px 0;border-bottom:1px solid #c7b995;letter-spacing:3px}header svg{width:34px;height:34px}button,a{color:#9e351a;text-underline-offset:4px}button{background:none;border:1px solid;border-radius:4px;cursor:pointer;font:500 16px Plex,sans-serif;padding:7px 14px}header button{margin-left:auto}button:hover{background:#f4ead2}h1,h2{font:600 clamp(38px,6.1vw,65px)/1.04 CG,Georgia,serif;text-wrap:balance;margin:48px 0 15px}h2{font-size:clamp(32px,5vw,43px);margin-top:60px}h1+p,article>p:last-child{font:italic 500 33px/1.12 CG,Georgia,serif;color:#a1391e;margin:16px 0}h1+p+p{font-size:15px;padding-bottom:22px;border-bottom:1px solid #c7b995;margin-bottom:32px}table{border-collapse:collapse;font-size:.88em;width:100%;margin:26px 0}td,th{padding:10px 6px;border-bottom:1px solid #c7b995;overflow-wrap:anywhere}th{background:#eee7d4;text-align:left}code{color:#943b24}aside{background:#183830;color:#fff4d8;padding:22px;border-radius:5px}label{cursor:pointer}input{width:18px;height:18px;accent-color:#b64823}output{display:block;font:600 36px CG,serif;margin:12px 0}aside div{height:9px;background:#a64425}i{display:block;height:100%;background:#e5c688}article>p:last-child{margin-top:28px}@media(max-width:550px){body{font-size:16px}table{table-layout:fixed}td,th{font-size:13px}}@media print{header button,aside{display:none}h2{break-after:avoid}}
"""
css+=".exam{border-block:1px solid #b6a681;margin:28px 0;padding:24px 0}.exam button{display:block;text-align:left;margin:8px 0;max-width:100%}.exam button:disabled{color:#655e54;cursor:default}.exam .right:disabled{background:#dbe8cd;color:#15462d}.exam .wrong:disabled{background:#f5dfd3;color:#82321f}.exam strong{color:#99391d}"
css+="table{width:100%;border-collapse:collapse;overflow-wrap:anywhere}td,th{text-align:left;padding:.4em;border-bottom:1px solid #b6a681}td:first-child{width:26%}"
out='<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ASTRA · 600 years of debugging</title><style>'+css+'</style><header>'+(root/'mark.svg').read_text()+'ASTRA<button>English</button></header>'
for lang,label in [('ru','Учитывать начало строки как соседа'),('en','Count the start of a line as a neighbour')]:
 s=P(lang+'.md').read_text()
 for url in re.findall(r'\]\((https[^)]+)\)',s):
  if '/blob/' in url: assert (root.parent/url.split('/blob/')[1].split('/',1)[1]).exists()
 s=re.sub('<!--download-->.*?<!--/download-->', '', s, flags=re.S)
 s=s.replace('<!--exam-->', ('[Билеты для печати](tickets.html)' if lang=='ru' else '[Printable slips](tickets.html)')+'\n\n<!--exam-->')
 s=re.sub('<!--exam-->.*?<!--/exam-->','<section class="exam"></section>',s,flags=re.S)
 html=subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none'],input=s,text=True)
 assert '<!--switch-->' in html
 out+=f'<article lang="{lang}" '+('hidden' if lang=='en' else '')+'>'+html.replace('<!--switch-->',f'<aside><label><input type="checkbox"> {label}</label><output>82 / 82 · 100%</output><div><i></i></div></aside>')+'</article>'
out+='''<script>
let btn=document.querySelector("button"),arts=[...document.querySelectorAll("article")];
function change(){let en=location.hash=="#en";arts[0].hidden=en;arts[1].hidden=!en;btn.textContent=en?"Русский":"English";document.documentElement.lang=en?"en":"ru";document.title=document.querySelector("article:not([hidden]) h1").textContent}
btn.onclick=()=>location.hash=arts[0].hidden?"ru":"en";onhashchange=change;change();
for(const el of document.querySelectorAll("input"))el.onchange=()=>{for(const a of arts){a.querySelector("input").checked=el.checked;a.querySelector("output").textContent=el.checked?"82 / 107 · "+(a.lang==="ru"?"76,6%":"76.6%"):"82 / 82 · 100%";a.querySelector("i").style.width=el.checked?"76.64%":"100%"}}
</script></html>'''
out=out.replace('</script>',P('exam.js').read_text().replace('EXAMDATA',P('exam.json').read_text())+'</script>')
P('ASTRA.html').write_text(out)

with zipfile.ZipFile('ASTRA-exam.zip','w') as archive:
 for name in ['ASTRA.html','tickets.html','ru.md','en.md']:
  archive.writestr(zipfile.ZipInfo(name,(2025,1,1,0,0,0)), P(name).read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
