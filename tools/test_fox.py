"""Voluntary Arabic repeat and absence of automatic fox help (Playwright)."""
import os,threading
from test_audio import ROOT,Quiet,INIT
from functools import partial
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);page=b.new_page(viewport={'width':390,'height':844});page.add_init_script(INIT);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto(f'http://localhost:{s.server_port}/');page.wait_for_function('window.ABT && !document.querySelector("#spl")');page.evaluate('ABT.lvOpen("gm")');page.locator('#lvp').click();assert not page.locator('#hp').is_visible();page.wait_for_timeout(1600);page.wait_for_function('AlifAudio.status.foreground===0');page.evaluate('events=[]');page.locator('#mas').dblclick(delay=85);page.wait_for_function('events.some(e=>e.n==="playing")');assert not page.locator('#hp').is_visible();assert not page.locator('#mbar').is_visible();print('Double tap: question Arabic repeats, no help or menu')
 page.wait_for_function('AlifAudio.status.foreground===0');page.locator('#mas').click();page.wait_for_function('!document.querySelector("#mbar").hidden');print('Single tap: original menu retained')
 page.evaluate('''()=>{const e=document.querySelector('#gch button');let n=0;window.tst=setInterval(()=>{e.classList.toggle('no');if(++n===16)clearInterval(tst)},30)}''');page.wait_for_timeout(2800);assert page.locator('#masb [data-o=y]').count()==0;assert not page.locator('#hp').is_visible();print('Repeated errors: no unsolicited help')
 page.evaluate('document.querySelector("#gcl").click()');assert page.locator('.fly,.answer-halo').count()==0;assert not err,err;print('Navigation cleanup and no JavaScript errors');b.close()
s.shutdown()
