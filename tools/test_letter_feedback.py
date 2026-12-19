"""Exercise the shared feedback through actual answers in similar letter games."""
import os, threading
from functools import partial
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from test_audio import ROOT, Quiet, INIT

server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=server.serve_forever,daemon=True).start()
selectors={
 'gm':'`#gch [data-id="${s.t[s.i].id}"]`',
 'bm':'`#bsky [data-k="${s.mx?s.t[s.i].l.id+s.t[s.i].v.k:s.ml?""+s.t[s.i].l.id:s.t[s.i].v.k}"]`',
 'am':'`#agd [data-id="${s.t[s.i].id}"]`',
 'vm':'`#vtr [data-k="${s.t[s.r].v.k}"]`',
 'lm':'`#lgr [data-k="${s.t[s.i].k}"]`',
 'fq':'`#tz [data-id="${s.t[s.i].id}"]`',
 'mm':'`#msc [data-k="${s.c.findIndex(l=>l.id===s.t[s.i].id)}"]`',
 'pc':'`#kch [data-c="${s.t[s.i].x}"]`',
 'vf':'s.t[s.i].ok?"#vfv":"#vff"',
 'sl':'"#slo [data-o="+JSON.stringify(s.t[s.i].ans)+"]"',
 'xp':'`#xp .fish[data-id="${r.l.id}"]`',
 'xt':'`#xt .wg[data-id="${r.odd}"]`',
 'xc':'`#xc .xb[data-id="${r.t}"]`',
 'xr':'`#xr .xb[data-key="${r.k}"]`',
 'xl':'`#xl [data-c="${r.m.path[r.k+1]}"]`',
 'xm':'`#xm .xb[data-id="${r.L[r.h[r.s]].id}"]`',
}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 page=b.new_page(viewport={'width':390,'height':844});page.emulate_media(reduced_motion='reduce')
 page.add_init_script(INIT+'localStorage.setItem("alifba.audio.v1",JSON.stringify({effects:false,music:false,nature:false}));')
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(f'http://localhost:{server.server_port}');page.wait_for_function('window.ABT && !document.querySelector("#spl")')
 for game,expr in selectors.items():
  page.evaluate('''g=>{ABT.xClose();ABT.hideAll();document.querySelectorAll('.ov').forEach(e=>e.hidden=true);ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose()}''',game)
  page.wait_for_timeout(350)
  selector=page.evaluate('g=>{const s=ABT.states[g],r=ABT.X?.t[ABT.X.i];return '+expr+'}',game)
  button=page.locator(selector)
  if game=='vm':button.click(force=True)
  else:button.dispatch_event('click')
  page.wait_for_function('g=>!!document.querySelector("#"+g+" .gtl.ex[data-word-ar]")',arg=game,timeout=10000)
  cue=page.locator(f'#{game} .gtl.ex').evaluate('''e=>({ar:e.dataset.wordAr,image:e.dataset.wordImage,visible:!!e.getBoundingClientRect().height,html:e.innerHTML})''')
  assert (cue['visible'] or game in ('vf','xm')) and cue['ar'] and cue['image'],(game,cue)
  expected=page.evaluate('i=>ABT.wordForImage(i)',cue['image'])
  assert expected['arabe']==cue['ar'],(game,cue,expected)
  print(game+': same component, matching word and thumbnail',flush=True)
  page.keyboard.press('Escape')
 # Complete a constructed word through real taps, then verify its spoken feedback.
 page.evaluate('ABT.lvOpen("cm");document.querySelector("#lvp").click();ABT.helpClose()')
 for _ in range(40):
  if page.evaluate('ABT.states.cm.busy'):break
  tile=page.evaluate('''() => {const slot=[...document.querySelectorAll('#csl .cs[data-c]:not(.ok)')].sort((a,b)=>a.dataset.i-b.dataset.i)[0];return slot?.dataset.c}''')
  if tile:page.locator('#ctr .ct').evaluate_all('(nodes,c)=>nodes.find(n=>n.dataset.c===c)?.dispatchEvent(new PointerEvent("pointerdown",{bubbles:true,pointerId:1,clientX:0,clientY:0}))',tile)
  if tile:page.locator('#ctr .ct').evaluate_all('(nodes,c)=>nodes.find(n=>n.dataset.c===c)?.dispatchEvent(new PointerEvent("pointerup",{bubbles:true,pointerId:1,clientX:0,clientY:0}))',tile)
  page.wait_for_timeout(120)
 page.wait_for_function('!!document.querySelector("#cwd.built-word.complete")',timeout=20000)
 cue=page.locator('#cwd.built-word.complete').inner_text()
 assert cue==page.evaluate('ABT.states.cm.t[ABT.states.cm.i].arabe')
 print('cm: completed word and its thumbnail use the shared component',flush=True)
 page.keyboard.press('Escape')
 page.evaluate('ABT.lvOpen("xw");document.querySelector("#lvp").click();ABT.helpClose()')
 for _ in range(40):
  if page.evaluate('ABT.X.busy'):break
  letter=page.evaluate('ABT.X.t[ABT.X.i].sel.l.id')
  page.locator(f'#xw .xwb[data-id="{letter}"]').dispatch_event('click')
 page.wait_for_function('!!document.querySelector("#xw > .gtl.ex")',timeout=10000)
 assert page.locator('#xw > .gtl.ex').get_attribute('data-word-ar')==page.evaluate('ABT.X.t[ABT.X.i].P[0].m.arabe')
 print('xw: completed crossword words use the shared component',flush=True)
 assert not errors,errors
 b.close()
server.shutdown()
