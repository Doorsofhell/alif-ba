"""Actual selections in all quiz families; maze movement and balloon loss of air."""
import os,re,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 # Only waiting/audio are shortened in this functional suite. Production timing is checked separately.
 html=(ROOT/'dist/index.html').read_text();a=html.index('function answerNext(');z=html.index('function mark(',a)
 html=html[:a]+'function answerNext(fn){setTimeout(fn,window.testBalloon?1700:20)}\n'+html[z:]
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
 p.add_init_script(INIT+"speechSynthesis.speak=u=>setTimeout(()=>u.onend?.(),1);speechSynthesis.cancel=()=>{};localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def start(g,d=1,n=1):
  p.evaluate('''([g,d,n])=>{if(ABT.X)ABT.xClose();ABT.stQuit();ABT.hideAll();document.querySelectorAll('.ov').forEach(e=>e.hidden=true);ABT.store.set('niv.amir.'+g,{d,n,s:{1:Array(10).fill(3),2:Array(10).fill(3),3:Array(10).fill(3)}});ABT.lvOpen(g);document.querySelector('#lvd [data-d="'+d+'"]').click();document.querySelector('#lvg [data-n="'+n+'"]').click();document.querySelector('#lvp').click();ABT.helpClose()}''',[g,d,n])
 # Use each game's real answer controls, including calendar, family and fishing.
 SELECT='''([g,good])=>{const state=ABT.states[g]||ABT.X,r=state.t[g==='vm'?state.r:state.i],root=document.querySelector('#'+g);let all,ok;
 if(g==='gm'){all=[...root.querySelectorAll('.gc')];ok=b=>+b.dataset.id===r.id}
 else if(g==='lm'){all=[...root.querySelectorAll('.lc:not(.on)')];ok=b=>state.c[+b.dataset.k]===r}
 else if(g==='xc'||g==='xm'){all=[...root.querySelectorAll('.xa [data-id]')];ok=b=>+b.dataset.id===(g==='xc'?r.t:r.L[r.h[r.s]].id)}
 else if(g==='bm'){all=[...root.querySelectorAll('.bl')];const k=state.mx?r.l.id+r.v.k:r.v.k;ok=b=>b.dataset.k===k}
 else if(g==='am'||g==='fq'||g==='xp'){all=[...root.querySelectorAll(g==='am'?'.fl':g==='fq'?'.tf':'.fish')];ok=b=>+b.dataset.id===(r.l||r).id}
 else if(g==='vm'){all=[...root.querySelectorAll('.vv')];ok=b=>b.dataset.k===r.v.k}
 else if(g==='mm'){all=[...root.querySelectorAll('.hs')];ok=b=>state.c[+b.dataset.k].id===r.id}
 else if(g==='pc'){all=[...root.querySelectorAll('.ko')];ok=b=>b.dataset.c===r.x}
 else if(g==='vf'){all=[root.querySelector('#vfv'),root.querySelector('#vff')];ok=b=>(b.id==='vfv')===r.ok}
 else if(g==='sl'){all=[...root.querySelectorAll('#slo button')];ok=b=>b.dataset.o===r.ans}
 else if(g==='xt'){all=[...root.querySelectorAll('[data-id]')];ok=b=>+b.dataset.id===r.odd}
 else if(g==='xr'){all=[...root.querySelectorAll('[data-key]')];ok=b=>b.dataset.key===r.k}
 else if(g==='xn'){all=[...root.querySelectorAll('[data-v]')];ok=b=>+b.dataset.v===r.v}
 else {all=[...root.querySelectorAll('.xa [data-k]:not(:disabled)')];ok=b=>+b.dataset.k===(g==='xj'||g==='xmo'?r.ans:r.k)}
 const target=all.find(b=>ok(b)===good);if(!target)throw Error('Missing answer '+g);document.querySelectorAll('[data-test-answer]').forEach(e=>e.removeAttribute('data-test-answer'));target.setAttribute('data-test-answer','');return true}'''
 quizzes=[] if os.environ.get('QUIZ_PART')=='movement' else ['gm','lm','xc','xm','bm','am','fq','vm','mm','pc','vf','sl','xp','xt','xr','xn','xq','xk','xj','xmo','xf','xu']
 if os.environ.get('QUIZ_ONLY'):quizzes=[g for g in quizzes if g in os.environ['QUIZ_ONLY'].split(',')]
 for g in quizzes:
  start(g);assert p.evaluate('g=>(ABT.states[g]||ABT.X).t.length',g)==9,g
  rail=p.locator('#'+g+' :is(.xpr,#gpr,#lpr,#bpr,#apr,#tpr,#vpr,#mpr,#kpr,#vfpr,#slpr)')
  assert rail.locator('svg').count()==9,(g,'nine stars before any choice')
  for i in range(9):

   if g=='mm':p.wait_for_function('!ABT.states.mm.moving&&!ABT.states.mm.awaiting')
   p.evaluate(SELECT,[g,i%2==1]);p.locator('[data-test-answer]').click(force=True)
   p.wait_for_function('''([g,i])=>{const s=ABT.states[g]||ABT.X;return i===8?!!document.querySelector('#'+g+' .level-result:not([hidden])'):(g==='vm'?s.r:s.i)>i}''',arg=[g,i],timeout=15000)
   if i<8:
    assert rail.locator('svg').evaluate_all('es=>es.map(e=>e.dataset.answer)')==['correct' if j%2 else 'incorrect' for j in range(i+1)]+['pending']*(8-i),(g,i,'answer history')

  assert rail.locator('svg').evaluate_all('es=>es.map(e=>e.dataset.answer)')==['incorrect','correct']*4+['incorrect'],(g,'final header matches result')
  result=p.locator('#'+g+' .level-result:visible');stars=result.locator('.stars>svg');assert stars.count()==9,(g,stars.count())
  filled=stars.evaluate_all('es=>es.filter(e=>e.querySelector("path").getAttribute("fill")!=="none").length')
  assert filled==4,(g,filled)
  # Failures must remain visibly hollow even after later correct answers.
  assert stars.evaluate_all('es=>es.map(e=>e.dataset.answer)')==['incorrect','correct']*4+['incorrect'],g
  empty=stars.filter(has=p.locator('path[fill="none"]'))
  assert empty.count()==5,(g,'five visible empty stars')
  assert empty.evaluate_all("es=>es.every(e=>getComputedStyle(e).opacity==='1'&&getComputedStyle(e.querySelector('path')).fill==='none'&&parseFloat(getComputedStyle(e.querySelector('path')).strokeWidth)>=2)"),(g,'empty star contrast')

  text=result.inner_text();assert '4/9' in text or '4 / 9' in text,(g,text)
  assert 'Temps :' in text,(g,text)
  print(g,': nine selections, five failures skipped, four full stars, time and result passed',flush=True)
 if os.environ.get('QUIZ_ONLY'):
  assert not errors,errors
  b.close();s.shutdown();raise SystemExit(0)
 # Adapted activities are not converted into nine single-answer questions.
 for g in ['ym','xw']:
  start(g);assert not p.locator('#'+g).evaluate("e=>e.classList.contains('score-nine')||e.classList.contains('pilot-score')"),g
 for g,d,n in [('xq',3,6),('xk',3,6),('xf',3,6)]:
  start(g,d,n);assert p.locator('#'+g).evaluate("e=>e.classList.contains('score-nine')"),g
 # A real maze: connected spanning tree, blocked walls, backtracking and exit.
 for d in [1,2,3]:
  start('xl',d);assert p.locator('#xl .maze-walls').count()==1
  topology=p.evaluate('''()=>{const r=ABT.X.t[0],m=r.m,seen=new Set([0]),todo=[0];while(todo.length){const a=todo.pop();for(const c of m.near(a))if(!seen.has(c)&&m.E.has(m.ek(c,a))){seen.add(c);todo.push(c)}}return{reached:seen.size,cells:m.R*m.C,edges:m.E.size,path:m.path.length,letters:Object.keys(m.lt).length}}''')
  assert topology['reached']==topology['cells'] and topology['edges']==topology['cells']-1 and topology['path']>topology['letters'],topology
  # Follow one legal step and return to the entrance using actual buttons.
  first=p.evaluate('ABT.X.t[0].m.path[1]');p.locator(f'#xl [data-c="{first}"]').click();p.locator('#xl [data-c="0"]').click();assert p.evaluate('ABT.X.t[0].pos')==0
  path=p.evaluate('ABT.X.t[0].m.path.slice(1)')
  for c in path:p.locator(f'#xl [data-c="{c}"]').click()
  assert p.locator('#xl .level-result:visible .stars>svg').count()==3
  assert 'pas de détour' in p.locator('#xl .maze-result').inner_text()
 # Balloons: continuous multidirectional motion and no burst on a wrong answer.
 p.evaluate('window.testBalloon=true');p.emulate_media(reduced_motion='no-preference');start('bm');p.wait_for_timeout(100)
 frames=p.locator('#bsky .bl').evaluate_all('es=>es.map(e=>e.getAnimations()[0].effect.getKeyframes().map(k=>k.transform))')
 assert len(frames)==6 and all(len(set(f))>5 for f in frames),frames
 p.evaluate(SELECT,['bm',False]);p.locator('[data-test-answer]').click(force=True);assert p.locator('#bsky .bl.deflating').count()==1
 assert p.locator('#bsky .bl.deflating.yes').count()==0
 assert p.locator('#bsky .bl.deflating').evaluate("e=>e.getAnimations().some(a=>a.effect.getKeyframes().at(-1).transform.includes('scale')&&a.effect.getKeyframes().at(-1).opacity==='0')")
 assert not errors,errors
 b.close()
s.shutdown();print('PASS: quiz coverage, appropriate exceptions, maze traversal, balloon flight and deflation; no JS errors')
