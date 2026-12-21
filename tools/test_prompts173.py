"""Every game's repeat path starts recorded media or the authorized language voice."""
import os, threading
from test_audio import *
from test_recorded_audio157 import SYNTH
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 html=(ROOT/'dist/index.html').read_text().replace('window.ABT={places:PLACES','window.ABT={repeat:g=>HELP[LVG[g].screen||g].say(),places:PLACES')
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'));p.add_init_script(INIT+SYNTH+"localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 games=p.evaluate('Object.keys(ABT.games)')
 for g in games:
  p.evaluate('''g=>{ABT.xClose();ABT.stQuit();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose()}''',g)
  p.wait_for_timeout(600);p.evaluate('g=>{ABT.vxStop();events=[];spoken=[];ABT.repeat(g)}',g)
  p.wait_for_function('events.some(e=>e.n==="playing")||spoken.length',timeout=20000)
  assert not p.evaluate('events.some(e=>e.n==="error")'),(g,p.evaluate('events'),p.evaluate('spoken'))
  print('PASS: replay starts audio:',g,flush=True)
 assert not errors,errors
 b.close()
s.shutdown();print('PASS: all',len(games),'game replay paths; no JavaScript or media errors')
