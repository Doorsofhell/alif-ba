"""A missed answer stays hollow after success, across themes and quiz configurations."""
import os, threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 html=(ROOT/'dist/index.html').read_text();i=html.index('function answerNext(');j=html.index('function mark(',i)
 html=html[:i]+'function answerNext(fn){window.nextQuestion=fn}\n'+html[j:]
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
 p.add_init_script(INIT+"localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));speechSynthesis.speak=u=>setTimeout(()=>u.onend?.(),1);speechSynthesis.cancel=()=>{};")
 p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 p.evaluate('ABT.lvOpen("gm");document.querySelector("#lvp").click();ABT.helpClose()')
 p.evaluate('''()=>{const r=ABT.states.gm;[...document.querySelectorAll('#gch button')].find(e=>+e.dataset.id!==r.t[0].id).click()}''')
 assert p.locator('#gpr [data-answer=incorrect]').count()==1
 p.evaluate('nextQuestion()')
 p.evaluate('''()=>{const r=ABT.states.gm;[...document.querySelectorAll('#gch button')].find(e=>+e.dataset.id===r.t[1].id).click()}''')
 for w,h in [(320,568),(390,844),(844,390)]:
  p.set_viewport_size({'width':w,'height':h})
  for theme in ['light','dark']:
   p.evaluate('t=>document.documentElement.dataset.theme=t',theme)
   rail=p.locator('#gpr');assert rail.locator('svg').count()==9
   assert rail.locator('[data-answer=incorrect]').count()==1
   assert rail.locator('[data-answer=correct]').count()==1
   assert rail.locator('[data-answer=pending]').count()==7
   empty=rail.locator('[data-answer=incorrect]');assert empty.is_visible()
   assert empty.locator('path').evaluate("e=>getComputedStyle(e).fill==='none'&&parseFloat(getComputedStyle(e).strokeWidth)>=2")
   assert empty.bounding_box()['width']>=14
   print('PASS: hollow failure after success,',theme,w,h,flush=True)
 # The same nine-question configuration has nine stars, at all difficulties.
 quizzes=['gm','cm','lm','zt','xc','xm','bm','am','fq','vm','mm','nb','pc','vf','sl','xp','xt','xr','xn','xq','xk','xj','xmo','xf','xu']
 checked=0
 for d in [1,2,3]:
  for n in [1,5,10]:
   for g in quizzes:
    p.wait_for_timeout(20)
    info=p.evaluate('''([g,d,n])=>{if(ABT.X)ABT.xClose();ABT.stQuit();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.store.set('niv.amir.'+g,{d,n,s:{1:Array(10).fill(3),2:Array(10).fill(3),3:Array(10).fill(3)}});ABT.lvOpen(g);document.querySelector('#lvd [data-d="'+d+'"]').click();document.querySelector('#lvg [data-n="'+n+'"]').click();document.querySelector('#lvp').click();ABT.helpClose();const sc=document.getElementById(g),state=ABT.states[g]||ABT.X,quiz=sc.classList.contains('score-nine')||sc.classList.contains('pilot-score');return{quiz,rounds:state.t.length,stars:sc.querySelectorAll('.xpr>svg,#gpr>svg,#cpr>svg,#lpr>svg,#zpr>svg,#bpr>svg,#apr>svg,#tpr>svg,#vpr>svg,#mpr>svg,#ndpr>svg,#kpr>svg,#vfpr>svg,#slpr>svg').length}}''',[g,d,n])
    if g=='zt':
     p.wait_for_function("document.querySelectorAll('#zpr>svg').length===9")
     info['stars']=p.locator('#zpr>svg').count()
    if info['quiz']:
     assert info['rounds']==info['stars']==9,(g,d,n,info);checked+=1
 print('PASS:',checked,'quiz configurations each have nine questions and nine stars',flush=True)
 assert not errors,errors
 b.close()
s.shutdown()
