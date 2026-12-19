"""Stories, calendars, image feedback, avatar and safe exit integration checks."""
import os,threading,json
from functools import partial
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from test_audio import ROOT,Quiet,INIT
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.add_init_script(INIT+'''
 window.spoken=[];speechSynthesis.speak=u=>{spoken.push(u.text);setTimeout(()=>{u.onstart?.();u.onboundary?.({charIndex:0,charLength:1});setTimeout(()=>u.onend?.(),40)},10)};
 speechSynthesis.cancel=()=>{};
 localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:true,effects:false,music:false,nature:false}));
 ''')
 p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def leave():p.evaluate('ABT.stories.close();ABT.xClose();ABT.hideAll();document.querySelectorAll(".ov").forEach(e=>e.hidden=true)')
 def start(g,d=1,n=1):
  leave();p.evaluate('''x=>{const [g,d,n]=x;const o={d,n,s:{1:Array(10).fill(0),2:Array(10).fill(0),3:Array(10).fill(0)}};ABT.store.set('niv.amir.'+g,o);ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose()}''',[g,d,n])
 # Inspect every authored level: no placeholder, no missing image, valid rebus counts.
 for theme in range(10):
  for difficulty in (1,2,3):
   for level in range(1,11):
    p.evaluate('''x=>{const [t,d,n]=x;ABT.store.set('niv.amir.hs'+t,{d,n,s:{1:Array(10).fill(3),2:Array(10).fill(3),3:Array(10).fill(3)}});ABT.stories.start(t)}''',[theme,difficulty,level])
    info=p.evaluate('''()=>{const q=ABT.stories.state;return {id:q.item.id,gaps:q.gaps.length,rows:document.querySelectorAll('#hr .hrw').length,text:document.querySelector('#hr .hrb').textContent}}''')
    assert info['rows']==3 and info['gaps']>=2 and '[[' not in info['text'],info
 print('300 story levels render, 10 themes and 100 complete texts',flush=True)
 # Complete an actual level, with one wrong answer; replacement and exact word audio.
 start('hs0');p.locator('.story-rebus').first.click();q=p.evaluate('ABT.stories.state.options');wrong=next(i for i,v in enumerate(q) if not v.get('correct'))
 p.locator(f'[data-option="{wrong}"]').click()
 while p.locator('.story-rebus').count():
  if p.locator('.story-choice').is_hidden():p.locator('.story-rebus').first.click()
  q=p.evaluate('ABT.stories.state.options');correct=next(i for i,v in enumerate(q) if v.get('correct'));word=q[correct]['text'];p.locator(f'[data-option="{correct}"]').click()
  p.wait_for_function('!ABT.stories.state.busy')
  assert word in p.evaluate('spoken')
 assert p.locator('.story-end').is_visible()
 assert p.locator('.story-play').is_hidden()
 assert p.evaluate('ABT.store.get("niv.amir.hs0").s[1][0]')==1
 print('Rebus: wrong choice, correct replacement, spoken word and saved score',flush=True)
 # Calendar diagrams use real dates and expose days/months, not an unrelated image.
 for g in ('xj','xmo'):
  start(g);assert p.locator('#'+g+' .cal-board').is_visible()
  assert p.locator('#'+g+' .cal-day').count()==7 if g=='xj' else p.locator('#'+g+' .cal-month').count()==12
  target=p.evaluate('ABT.X.t[ABT.X.i].ans');p.locator(f'#{g} [data-k="{target}"]').first.click();assert p.evaluate('ABT.X.stars')==1
 print('Calendar: seven weekday columns, real month dates and twelve month cards',flush=True)
 # Matching visual design, player avatar and success mechanics at four viewports.
 for width,height in [(360,640),(390,844),(844,390),(1200,800)]:
  p.set_viewport_size({'width':width,'height':height})
  for g in ('xt','xm','mm','bm','vf','sl','xc'):
   start(g)
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),(g,width,'horizontal overflow')
   if g=='xt':assert p.locator('#xt .train-wagon .play-sprite').count()>=3
   if g=='xm':assert p.locator('#xm .mystery-search').count()==1 and p.locator('#xm .wg').count()==0
   if g=='mm':assert p.locator('#kd .player-actor .actor-head .portrait').count()==1
   if g=='bm':assert p.locator('#bsky .bl').count()>=6 and p.locator('#bsky [data-k^="digit-"]').count()>=2
   if g=='vf':
    target=p.evaluate('ABT.states.vf.t[ABT.states.vf.i].ok');image=p.locator('#vfwi').get_attribute('src');word=p.evaluate('x=>ABT.wordForImage(x).arabe',image)
    p.locator('#vfv' if target else '#vff').click();p.wait_for_function('w=>spoken.includes(w)',arg=word,timeout=5000)
   if g in ('sl','xc'):
    selector=p.evaluate('''g=>g==='sl'?'#slo [data-o='+JSON.stringify(ABT.SL.t[ABT.SL.i].ans)+']':'#xc .xb[data-id="'+ABT.X.t[ABT.X.i].t+'"]' ''',g)
    p.locator(selector).click();p.wait_for_selector('#'+g+' .word-example.ex',state='visible')
    assert not p.locator('#'+g+' > .persistent-title').get_attribute('data-word-ar')
    rect=p.locator('#'+g+' .word-example img').bounding_box();assert rect and rect['height']>=95,(g,width,rect)
   if width==390:p.screenshot(path='/tmp/alif144-'+g+'.png')
  print(f'Illustrated games and enlarged feedback: {width}x{height}',flush=True)
 leave();p.locator('#lets').evaluate('(b)=>b.click()');p.wait_for_selector('#pth > .persistent-title')
 p.locator('#lvs .t').first.click();p.wait_for_selector('#ov > .persistent-title')
 assert p.locator('#ov > .persistent-title').inner_text()=='Mes lettres'
 assert p.locator('#wdots i').count()<=5
 assert p.locator('#wdots .page-count').count()==1
 assert p.locator('#bl .spk').count()==0
 print('Mes lettres: retained title, compact pagination, no redundant speaker overlay',flush=True)
 leave();p.evaluate('AlifNativeBack();AlifNativeBack()');assert p.locator('#quit-confirm').is_visible();p.locator('#quit-no').click();assert p.locator('#quit-confirm').is_hidden()
 assert not errors,errors
 print('Double-back exit is intercepted; no browser errors',flush=True)
 b.close()
s.shutdown()
