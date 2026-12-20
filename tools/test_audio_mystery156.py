"""Validated audio mystery panel across all letter/syllable listening games."""
import ast,os,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
SELECT=next(ast.literal_eval(n.value) for n in ast.walk(ast.parse((ROOT/'tools/test_quiz153.py').read_text())) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='SELECT' for t in n.targets))
# The city uses direct signs instead of a mystery panel (test_city163.py).
GAMES=['gm','bm','am','fq','lm','xp','xr','sl']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce',color_scheme=os.environ.get('MYSTERY_THEME','light'));errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.add_init_script(INIT+"speechSynthesis.speak=u=>setTimeout(()=>u.onend?.(),40);speechSynthesis.cancel=()=>{};")
 html=(ROOT/'dist/index.html').read_text();i=html.index('function answerNext(');j=html.index('function mark(',i);html=html[:i]+'function answerNext(fn){window.nextMysteryQuestion=fn}\n'+html[j:]
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'));p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def start(g):
  p.evaluate('''g=>{ABT.hideAll();if(ABT.X)ABT.xClose();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()}''',g);p.wait_for_timeout(450)
 def pick(g,good):
  if g=='lm':p.evaluate('''good=>{const s=ABT.states.lm,t=s.t[s.i],buttons=[...document.querySelectorAll('#lgr .lc')];document.querySelectorAll('[data-test-answer]').forEach(e=>e.removeAttribute('data-test-answer'));buttons.find(b=>(+b.dataset.k===t.k)===good).setAttribute('data-test-answer','')}''',good)
  else:p.evaluate(SELECT,[g,good])
  p.locator('[data-test-answer]').click(force=True)
 for g in GAMES:
  if os.environ.get('MYSTERY_ONLY') and g not in os.environ['MYSTERY_ONLY'].split(','):continue
  for good in [False,True]:
   start(g);root=p.locator('#'+g);pair=root.locator('.audio-mystery');assert pair.count()==1,(g,'duplicate panel');assert pair.locator('.audio-listen').is_visible(),g
   assert pair.locator('.audio-answer').is_hidden(),g;assert pair.locator('.letter-question').is_visible(),g
   image=pair.locator('.letter-hint img').get_attribute('src');assert image,g
   pick(g,good)
   if good:
    pair.locator('.word-example:not([hidden])').wait_for(timeout=4000);assert pair.locator('.audio-answer').is_visible(),g
    assert pair.locator('.word-example img').get_attribute('src')==image,(g,'changed example')
    assert pair.locator('.audio-listen').is_visible(),g
    answer=pair.locator('.audio-answer').inner_text();assert answer,(g,'no answer')
    button=pair.locator('.audio-listen').bounding_box();assert button['width']>=48 and button['height']>=48,(g,button)
    # The exposed replay remains actionable after success.
    pair.locator('.audio-listen').click(force=True)
   else:
    p.wait_for_timeout(700);assert pair.locator('.audio-answer').is_hidden(),g;assert pair.locator('.letter-question').is_visible(),g;assert pair.locator('.word-example:visible').count()==0,g
  # Reflow the actual screen, including grids and moving game scenes.
  for w,h in [(360,640),(390,844),(844,390)]:
   p.set_viewport_size({'width':w,'height':h});start(g);pair=p.locator('#'+g+' .audio-mystery');r=pair.bounding_box()
   assert r and r['x']>=-1 and r['y']>=0 and r['x']+r['width']<=w+1 and r['y']+r['height']<=h,(g,w,r)
   assert r['height']>=125,(g,w,'panel too short',r)
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),(g,w,'horizontal overflow')
   if g in ['gm','bm','am','fq','mm','lm','xp','xr']:
    target={'gm':'#gch','bm':'#bsky','am':'#agd','fq':'#tz','mm':'#msc','lm':'#lgr','xp':'#xp .pond','xr':'#xr .rch'}[g];t=p.locator(target).bounding_box();assert t and t['width']>=100 and t['height']>=60,(g,w,'game area too small',t)
   if g in ['gm','bm','am','fq','mm','lm','xp','xr','sl'] and w in [390,844]:p.screenshot(path=f'/tmp/alif156-{g}-{w}.png')
  print(g,': hidden-before / matching reveal / wrong-answer privacy / usable replay / three layouts passed',flush=True)
  p.set_viewport_size({'width':390,'height':844})
 assert not errors,errors
 print('PASS: all listening mystery panels; preserved scenes and answers; no JavaScript errors.')
 b.close()
s.shutdown()
