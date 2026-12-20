"""Semantic city: valid choices, written requests, no scroll, score and independent journey."""
import os,threading,json
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 html=(ROOT/'dist/index.html').read_text();i=html.index('function answerNext(');j=html.index('function mark(',i);html=html[:i]+'function answerNext(fn){window.nextCity=fn}\n'+html[j:]
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
 p.add_init_script(INIT+"window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}};speechSynthesis.getVoices=()=>[{lang:'ar-SA',name:'Arabic'}];speechSynthesis.speak=u=>{window.held=u;setTimeout(()=>u.onend?.(),40)};speechSynthesis.cancel=()=>{};localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def start(d=1,n=1,g='nb'):
  p.evaluate('''([d,n,g])=>{ABT.vxStop();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.store.set('niv.amir.'+g,{d,n,s:{1:Array(10).fill(3),2:Array(10).fill(3),3:Array(10).fill(3)}});ABT.lvOpen(g);document.querySelector('#lvd [data-d="'+d+'"]').click();document.querySelector('#lvg [data-n="'+n+'"]').click();document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()}''',[d,n,g]);p.wait_for_function('ABT.states.'+g+' && !ABT.states.'+g+'.awaiting');p.wait_for_timeout(80)
 def layout():
  assert p.locator('#nb').evaluate('e=>e.scrollHeight<=e.clientHeight+1&&e.scrollWidth<=e.clientWidth+1'),p.locator('#nb').evaluate('e=>[e.scrollHeight,e.clientHeight]')
  w,h=p.viewport_size.values();area=p.locator('#ndsc').bounding_box()
  assert area['y']>=0 and area['y']+area['height']<=h-65,(w,h,area)
  boxes=p.locator('#ndsc .hs').evaluate_all('es=>es.map(e=>e.getBoundingClientRect().toJSON())')
  for a in boxes:
   assert a['width']>=95 and a['height']>=110,(w,h,'small target',a)
   assert a['x']>=-1 and a['right']<=w+1 and a['y']>=area['y']-1 and a['bottom']<=area['y']+area['height']+2,(w,h,'clipped target',a,area)
  for i,a in enumerate(boxes):
   for c in boxes[i+1:]:assert a['right']<=c['x']+1 or c['right']<=a['x']+1 or a['bottom']<=c['y']+1 or c['bottom']<=a['y']+1,(w,h,'overlap',a,c)
  for sel in ['#nb .need-prompt','#nb .persistent-title','#ndpr','#ndsp']:
   a=p.locator(sel).bounding_box();assert a and a['x']>=-1 and a['y']>=0 and a['x']+a['width']<=w+1 and a['y']+a['height']<=h,(w,h,sel,a)
  prompt=p.locator('#nb .need-prompt').bounding_box()
  assert prompt['y']+prompt['height']<=area['y']+1 or prompt['x']+prompt['width']<=area['x']+1,(w,h,'prompt obscures scene')
  assert p.locator('#ndq').inner_text()==p.evaluate('ABT.states.nb.t[ABT.states.nb.i].ar')
  assert p.locator('#ndsc .house-letter,#nb .letter-pair,#nb .word-example').count()==0
 for w,h in [(320,568),(360,640),(390,844),(667,375),(844,390),(1024,768)]:
  p.set_viewport_size({'width':w,'height':h});start(3,9);layout();p.screenshot(path=f'/tmp/needs-{w}.png');p.evaluate('''()=>{const q=ABT.states.nb.t[0];q.ar="أُرِيدُ أَنْ أَشْرَبَ الْحَلِيبَ";document.querySelector('#ndq').textContent=q.ar;ABT.mDraw()}''');layout();print('Layout',w,h,'written prompt and three choices fit',flush=True)
 p.set_viewport_size({'width':390,'height':844})
 for d in range(1,4):
  for n in range(1,11):
   start(d,n)
   assert p.evaluate('ABT.states.nb.t.length')==9
   for r in range(9):
    result=p.evaluate('''()=>{const m=ABT.states.nb,q=m.t[m.i],ps=m.places;return {count:ps.length,right:ps.filter(p=>q.answers.includes(p.id)).length,ambiguous:ps.some(p=>q.avoid.includes(p.id)),art:new Set(ps.map(p=>p.atlas+':'+p.slot)).size}}''')
    assert result=={'count':3,'right':1,'ambiguous':False,'art':3},(d,n,r,result)
    if r<8:p.evaluate('ABT.states.nb.i++;ABT.mRound()')
 print('All 30 levels: nine requests, three distinct illustrations, one valid answer, no ambiguous distractors',flush=True)
 start(2,1);old=p.evaluate('ABT.store.get("cityJourney.amir.1",null)');previous=p.evaluate('ABT.states.nb.stage.start')
 for r in range(9):
  p.wait_for_function('!ABT.states.nb.awaiting');assert p.evaluate('ABT.states.nb.i')==r
  good=r!=0;k=p.evaluate('''good=>{const s=ABT.states.nb,q=s.t[s.i];return s.places.findIndex(l=>q.answers.includes(l.id)===good)}''',good)
  end=p.evaluate('k=>{const d=ABT.states.nb.stage.destinations[k];return[d.x,d.y]}',k)
  p.locator(f'#ndsc .hs[data-k="{k}"]').click();p.wait_for_function('!!window.nextCity')
  assert p.evaluate('ABT.states.nb.travel.point')==end
  assert p.evaluate('ABT.states.nb.travel.legs.at(-1).from')==previous
  assert p.evaluate('ABT.store.get("cityJourney.amir.nb.2").point')==end
  layout();previous=end;p.evaluate('const fn=nextCity;nextCity=null;fn()')
 assert '8/9' in p.locator('#nb .level-result:visible').inner_text()
 assert p.evaluate('ABT.store.get("cityJourney.amir.1",null)')==old
 p.locator('#nb .lvnx').click();p.wait_for_timeout(120);assert p.evaluate('ABT.states.nb.cf.n')==2
 assert p.evaluate('ABT.states.nb.stage.start')==previous
 assert p.evaluate('ABT.states.nb.score9.a.length')==0
 start(g='mm');start(2,2);assert p.evaluate('ABT.states.nb.stage.start')==previous
 duplicates=p.evaluate('''(()=>{const ids=[...document.querySelectorAll('#nb [id],#nb,#mm [id],#mm')].map(e=>e.id);return ids.filter((id,i)=>ids.indexOf(id)!==i)})()''');assert not duplicates,duplicates
 assert p.evaluate('ABT.worlds.every(w=>w.g.includes("nb"))')
 p.evaluate("ABT.store.set('boss.amir.0',true);ABT.store.set('integration167.amir',false)")
 assert p.evaluate('ABT.legacyWorld(0)')
 assert p.evaluate('ABT.store.get("score9.amir.nb.1.1",null)') is None
 p.keyboard.press('Escape');assert p.locator('#nb').is_hidden()
 # The visible tile really belongs to Letters and opens the common level picker.
 p.locator('#nvj').click();p.locator('#jpill').click();p.locator('#jpan button').filter(has_text='Lettres').first.click()
 p.locator('#need').scroll_into_view_if_needed();p.locator('#need').click();assert p.locator('#lvt').inner_text()=='Comprendre le besoin';p.locator('#lvx').click()

 for w,h in [(320,568),(667,375),(844,390)]:
  p.set_viewport_size({'width':w,'height':h});start();p.evaluate('ABT.states.nb.first=8;ABT.states.nb.stars=8;ABT.states.nb.score9.a=Array(9).fill(true);ABT.finish.nb()');p.wait_for_timeout(80)
  assert p.locator('#nb').evaluate('e=>e.scrollHeight<=e.clientHeight+1')
  for button in p.locator('#nb .level-result .row button:visible').all():
   a=button.bounding_box();assert a['x']>=0 and a['y']>=0 and a['x']+a['width']<=w+1 and a['y']+a['height']<=h,(w,h,a)
 assert not errors,errors
 print('PASS: shared city, independent travel/progress, 8/9 and next level, no-scroll results, parcours integration, no duplicate IDs or JS errors.')
 b.close()
s.shutdown()
