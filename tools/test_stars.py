"""Star popup integration: real scores, profile isolation, modal behavior and offline assets."""
import json,os,threading
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*a): pass
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);c=b.new_context(viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.add_init_script('''if(!localStorage.getItem('test.seeded')){localStorage.setItem('test.seeded','1');localStorage.setItem('alifba.profils',JSON.stringify([{id:'lina',nom:'Lina',age:6,sexe:'fille',avatar:0,c:0},{id:'adam',nom:'Adam',age:5,sexe:'garcon',avatar:8,c:1}]));localStorage.setItem('alifba.profil','"lina"');localStorage.setItem('alifba.familySetup','true');localStorage.setItem('alifba.p.lina',JSON.stringify({s:{'0':{d:1,st:2}},it:{},cf:{},vu:[],son:0,aide:0,pg:0}));localStorage.setItem('alifba.niv.lina.gm',JSON.stringify({d:1,n:1,s:{1:[3,0,0,0,0,0,0,0,0,0],2:[],3:[]}}));localStorage.setItem('alifba.niv.adam.gm',JSON.stringify({d:1,n:1,s:{1:[1,0,0,0,0,0,0,0,0,0],2:[],3:[]}}));localStorage.setItem('alifba.boss.lina.0','true')}''')
 p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('!document.querySelector("#spl")')
 assert p.locator('#stc b').inner_text()=='5'
 before=p.evaluate('JSON.stringify(Object.fromEntries(Object.entries(localStorage).filter(([k])=>k.startsWith("alifba.niv.")||k.startsWith("alifba.p."))))')
 p.locator('#stc').click();assert p.locator('#stars-window').is_visible();assert p.locator('#stars-total').inner_text().startswith('5 / ')
 assert p.locator('.stars-world').count()==33
 assert p.locator('.stars-world').nth(3).locator('.stars-world-score').inner_text()=='3 / 75'
 assert p.locator('.stars-world').nth(0).locator('.stars-world-score').inner_text()=='2 / 21'
 p.locator('.stars-world').nth(3).locator('.stars-more').click();assert p.locator('.stars-world').nth(3).locator('.stars-game:visible').count()==25
 p.locator('.stars-world').nth(3).locator('.stars-more').click();assert p.locator('.stars-world').nth(3).locator('.stars-game:visible').count()==2
 p.screenshot(path='/tmp/alif-stars-140.png')
 p.locator('#stars-close').click();assert p.locator('#stars-window').is_hidden();assert p.locator('#stc').evaluate('(e)=>e===document.activeElement')
 p.locator('#stc').click();p.keyboard.press('Escape');assert p.locator('#stars-window').is_hidden()
 p.locator('#stc').click();p.mouse.click(2,2);assert p.locator('#stars-window').is_hidden()
 p.locator('#stc').focus();p.keyboard.press('Enter');assert p.locator('#stars-window').is_visible();p.keyboard.press('Shift+Tab');assert p.locator('#stars-window').evaluate('(e)=>e.contains(document.activeElement)');p.keyboard.press('Escape')
 assert p.locator('header .lgo img').evaluate('(e)=>e.complete&&e.naturalWidth>0')
 after=p.evaluate('JSON.stringify(Object.fromEntries(Object.entries(localStorage).filter(([k])=>k.startsWith("alifba.niv.")||k.startsWith("alifba.p."))))');assert before==after
 for w,h in [(320,568),(844,390),(1200,800)]:
  p.set_viewport_size({'width':w,'height':h});p.locator('#stc').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
  bounds=p.locator('.stars-panel').bounding_box();assert bounds['x']>0 and bounds['y']>0 and bounds['height']<h
  p.locator('#stars-close').click()
 p.set_viewport_size({'width':390,'height':844});p.locator('#prof').click();p.locator('#pqa [data-ok="1"]').click();p.locator('#pfl [data-id="adam"]').click();assert p.locator('#stc b').inner_text()=='1';p.locator('#stc').click();assert p.locator('#stars-total').inner_text().startswith('1 / ');assert p.locator('#stars-child').inner_text()=='Adam';p.locator('#stars-close').click()
 p.evaluate('async()=>{await navigator.serviceWorker.ready}');p.wait_for_function('navigator.serviceWorker.controller!==null')
 cached=p.evaluate('''async()=>{const c=await caches.open('alifba-1.40');return(await c.keys()).map(x=>new URL(x.url).pathname)}''');assert '/stars.css' in cached and '/images/alif-ba-logo.png' in cached
 c.set_offline(True);p.reload();p.wait_for_function('!document.querySelector("#spl")');p.locator('#stc').click();assert p.locator('#stars-total').inner_text().startswith('1 / ');assert p.locator('header .lgo img').evaluate('(e)=>e.complete&&e.naturalWidth>0')
 assert not errors,errors;b.close()
s.shutdown();print('PASS: real totals, 33 worlds, all games, no boss double count, read-only, child isolation, keyboard/backdrop/close, mobile sizes, logo and offline cache; no JS errors')
