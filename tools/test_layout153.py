"""Responsive header rails and playable maze bounds on portrait and landscape screens."""
import os,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox'])
 p=b.new_page();p.add_init_script(INIT);p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def start(g,d=1):
  p.evaluate('''([g,d])=>{if(ABT.X)ABT.xClose();ABT.stQuit();ABT.hideAll();document.querySelectorAll('.ov').forEach(e=>e.hidden=true);ABT.store.set('niv.amir.'+g,{d,n:1,s:{1:Array(10).fill(0),2:Array(10).fill(0),3:Array(10).fill(0)}});ABT.lvOpen(g);document.querySelector('#lvd [data-d="'+d+'"]').click();document.querySelector('#lvp').click();ABT.helpClose()}''',[g,d])
 for w,h in [(360,640),(390,844),(844,390)]:
  p.set_viewport_size({'width':w,'height':h})
  for g in (['bm'] if os.environ.get('LAYOUT_PART')=='balloons' else ['bm','am','fq','vm','mm','pc','vf','sl','xp','xt','xr','xn','xq','xk','xj','xmo','xf','xu']):
   start(g)
   bar=p.locator('#'+g+' :is(.xpr,#bpr,#apr,#tpr,#vpr,#mpr,#kpr,#vfpr,#slpr)');r=bar.bounding_box();assert r and r['y']>=0 and r['x']>=0 and r['x']+r['width']<=w+1,(g,w,r)
   assert bar.locator('svg').count()==9,g
   stars=bar.locator('svg').all();rows=[round(x.bounding_box()['y'],1) for x in stars];assert len(set(rows))==1,(g,w,rows)
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),(g,w,'horizontal scroll')
  for d in [1,2,3]:
   start('xl',d);r=p.locator('#xl .maze-wrap').bounding_box();assert r['x']>=0 and r['y']>=0 and r['x']+r['width']<=w+1 and r['y']+r['height']<=h,(w,h,d,r)
  for g in ['xl','bm']:
   start(g,3 if g=='xl' else 1);p.screenshot(path=f'/tmp/alif153-{g}-{w}.png')
  print(w,h,': quiz rails in one row and all maze difficulties within screen',flush=True)
 b.close()
s.shutdown()
