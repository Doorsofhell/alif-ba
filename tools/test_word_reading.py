"""The two word builders share exactly the same segmented reading animation."""
import os,threading
from functools import partial
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from test_audio import ROOT,Quiet,INIT
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');p.add_init_script(INIT);err=[];p.on('pageerror',lambda e:err.append(str(e)))
 p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 p.evaluate('ABT.lvOpen("xm");document.querySelector("#lvp").click();ABT.helpClose()');expected=p.evaluate('ABT.X.t[ABT.X.i].m.arabe')
 letter=p.evaluate('ABT.X.t[ABT.X.i].L[ABT.X.t[ABT.X.i].h[0]].id');p.locator(f'#xm .xb[data-id="{letter}"]').click()
 p.wait_for_selector('#xm .built-word .sy',timeout=8000);p.wait_for_selector('#xm .built-word.complete',timeout=15000)
 assert p.locator('#xm .built-word.complete').inner_text()==expected
 p.keyboard.press('Escape');p.evaluate('ABT.lvOpen("cm");document.querySelector("#lvp").click();ABT.helpClose()');expected=p.evaluate('ABT.states.cm.t[ABT.states.cm.i].arabe')
 for _ in range(45):
  if p.evaluate('ABT.states.cm.busy'):break
  tile=p.evaluate('''() => [...document.querySelectorAll('#csl .cs[data-c]:not(.ok)')].sort((a,b)=>a.dataset.i-b.dataset.i)[0]?.dataset.c''')
  if tile:
   for event in ('pointerdown','pointerup'):p.locator('#ctr .ct').evaluate_all('(nodes,x)=>nodes.find(n=>n.dataset.c===x.c)?.dispatchEvent(new PointerEvent(x.event,{bubbles:true,pointerId:1,clientX:0,clientY:0}))',{'c':tile,'event':event})
  p.wait_for_timeout(120)
 p.wait_for_selector('#cwd.built-word .sy',timeout=8000);p.wait_for_selector('#cwd.built-word.complete',timeout=15000)
 assert p.locator('#cwd.built-word.complete').inner_text()==expected
 assert not err,err
 print('PASS: word mystery and word construction use the same segmented animation, vocalized word and completion behavior',flush=True)
 b.close()
s.shutdown()
