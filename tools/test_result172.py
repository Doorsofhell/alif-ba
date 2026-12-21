"""Personalized endings retain stars, timing, records and existing replay/next actions."""
import os,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 html=(ROOT/'dist/index.html').read_text();i=html.index('function answerNext(');j=html.index('function mark(',i);html=html[:i]+'function answerNext(fn){setTimeout(fn,15)}\n'+html[j:]
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'));p.add_init_script(INIT+"localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def start(d=1,n=1):p.evaluate('''([d,n])=>{ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.store.set('niv.amir.gm',{d,n,s:{1:Array(10).fill(3),2:Array(10).fill(3),3:Array(10).fill(3)}});ABT.lvOpen('gm');document.querySelector('#lvp').click();ABT.helpClose()}''',[d,n])
 def finish(score):
  for i in range(9):
   p.evaluate('''good=>{const g=ABT.states.gm;[...document.querySelectorAll('#gch button')].find(e=>(+e.dataset.id===g.t[g.i].id)===good).click()}''',i<score)
   p.wait_for_function('i=>i===8?!document.querySelector("#gend").hidden:ABT.states.gm.i>i',arg=i)
  p.wait_for_function('document.querySelector("#gend h2").textContent.includes("Amir")')
 for score in [0,4,9]:
  start();finish(score);box=p.locator('#gend')
  assert p.locator('#gpr [data-answer=correct]').count()==score
  assert p.locator('#gpr [data-answer=incorrect]').count()==9-score
  assert box.locator('[data-answer=correct]').count()==score
  assert box.locator('[data-answer=incorrect]').count()==9-score
  assert box.locator('.result-summary').count()==box.locator('.result-encouragement').count()==1
  assert str(score)+'/9' in box.locator('.result-summary').inner_text() and 'Temps :' in box.inner_text()
  assert box.get_attribute('data-result-mood')==('celebrate' if score==9 else 'encourage')
  assert box.locator('.again .result-label').inner_text()=='Rejouer'
  assert box.locator('.lvnx .result-label').inner_text()=='Suivant'
  for w,h in [(320,568),(390,844),(844,390)]:
   p.set_viewport_size({'width':w,'height':h});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   for selector in ['.again','.lvnx']:
    button=box.locator(selector);button.scroll_into_view_if_needed();rect=button.bounding_box();assert rect['width']>=48 and rect['height']>=48
  p.set_viewport_size({'width':390,'height':844});box.evaluate('e=>e.scrollTop=0');p.screenshot(path='/tmp/alif-result172-'+str(score)+'.png')
  box.locator('.again').click();assert p.evaluate('ABT.states.gm.cf.n')==1
  finish(score);box.locator('.lvnx').click();assert p.evaluate('ABT.states.gm.cf.n')==2
  print('PASS:',score,'/9, personalized message, nine stars, timing, three sizes, replay and next',flush=True)
 start(3,10);finish(9);assert p.locator('#gend .lvnx').is_hidden()
 assert not errors,errors
 b.close()
s.shutdown();print('PASS: last level does not offer a nonexistent next level; no JavaScript errors.')
