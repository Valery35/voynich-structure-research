from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport={'width':1450,'height':920});errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.set_content(Path('index.html').read_text());p.set_default_timeout(3000)
 assert p.locator('svg g').count()==20,errors
 p.screenshot(path='screen.png')
 p.click('#finds')
 assert p.locator('#items button').count()==7
 p.click('#overview')
 p.select_option('#filter','Этап');p.fill('#q','126');p.click('#items button')
 p.click('summary')
 assert 'восстановления' in p.inner_text('pre')
 p.fill('#q','132');p.click('#items button');assert 'план' in p.inner_text('#info')
 p.click('#back');assert '126' in p.url
 p.fill('#q','');assert p.locator('#items button').count()==135
 p.click("#outside");assert p.locator("svg g").count()==20
 p.click("svg [data-go=X04]");assert "Ан" in p.inner_text("#info") or "Antuña" in p.inner_text("#info")
 p.click("#focus");assert p.locator("svg [data-go=W13]").count()==1
 p.goto("about:blank");p.set_content(Path("external.html").read_text());assert "X04" in p.inner_text("#info")
 p.screenshot(path="external.png")
 assert not errors,errors
 b.close()
