"""Optional UI checks. Requires Playwright and Chromium."""
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
import shutil
docs=Path(__file__).resolve().parents[2]/'docs'
errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('chromium'))
 p=b.new_page()
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.set_default_timeout(3500)
 p.route("https://local.test/**", lambda r:r.fulfill(path=docs/urlparse(r.request.url).path[1:]))
 for lang in ['.ru','']:
  p.goto('https://local.test/cards'+lang+'.html')
  assert not errors,errors
  keys=p.locator('#list a').evaluate_all("aa=>aa.map(a=>a.hash.slice(1))")
  assert len(keys)==30
  if lang:p.screenshot(path='/tmp/cardstart.png')
  for width in [375,1280]:
   p.set_viewport_size(dict(width=width,height=820))
   for key in keys:
    p.evaluate('k=>{location.hash=k}',key)
    p.wait_for_function('k=>document.querySelector("#object h2").textContent===k',arg=key)
    p.eval_on_selector_all('.plate img','els=>Promise.all(els.map(i=>i.decode()))')
    assert p.locator('.related a').count()>0
    assert p.locator('.reading').count()==2
    assert p.evaluate('document.documentElement.scrollWidth')<=width,(width,key)
    assert p.locator('.langs a').first.get_attribute('href').endswith('#'+key)
   p.locator('[data-zoom]').first.click()
   p.locator('#zoom button').click()
   p.locator('[data-mode=IT]').click()
   assert p.locator('.reading').count()==1
   p.locator('[data-mode=both]').click()
   p.select_option('#filter','4')
   assert p.locator('#list a').all_text_contents()[0].startswith('oky')
   p.locator('#list a').first.click()
   p.wait_for_selector('#object h2:text("oky")')
   p.select_option('#filter','all')
   p.locator('.related a').first.click()
   p.wait_for_function('()=>document.querySelector("#object h2").textContent!=="oky"')
   print(lang,width,'OK',flush=True)
 assert not errors,errors
