"""Exercise every selected portrait and pose in the actual shared renderer."""
import os, threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox'])
 p=b.new_page(viewport={'width':1000,'height':900});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.add_init_script(INIT)
 html=(ROOT/'dist/index.html').read_text().replace('games:LVG,chime','playerActor,ACTOR_HEADS,games:LVG,chime').replace('const child=prof()||{avatar:8},girl=','const child=window.testChild||prof()||{avatar:8},girl=')
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
 p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 p.emulate_media(reduced_motion='reduce')
 p.evaluate('''()=>{document.body.insertAdjacentHTML('beforeend','<main id="gallery"></main>');const g=document.querySelector('#gallery');g.style='display:grid;grid-template-columns:repeat(8,1fr);background:#fff6e4;width:100%;height:auto;position:absolute;top:0;left:0;z-index:9999';for(let a=0;a<16;a++){window.testChild={nom:'Avatar '+a,avatar:a,sexe:a<8?'fille':'garcon'};for(const pose of ['stand','walk','run','water','shoot','catch','fish']){const d=document.createElement('div');d.style='width:115px;height:135px;text-align:center';d.innerHTML=ABT.playerActor(pose)+'<small>'+a+' '+pose+'</small>';g.append(d)}}}''')
 assert p.locator('.player-actor').count()==112
 assert p.locator('.actor-head .av img').count()==0
 # Attachment and portrait identity, independent of screen dimensions.
 for w,h in [(390,844),(844,390)]:
  p.set_viewport_size({'width':w,'height':h})
  out=p.evaluate('''()=>[...document.querySelectorAll('.player-actor')].map((e,i)=>{const a=Math.floor(i/7),head=e.querySelector('.actor-head'),portrait=head.querySelector('.av'),[hx,hy]=ABT.ACTOR_HEADS[a],pose=e.className.match(/pose-(\\w+)/)[1],expected=pose==='fish'?[a<8?29:30,42]:pose==='water'?[44,28]:pose==='shoot'?[34,30]:pose==='catch'?[52,25]:[54,33];return {a,pose,dx:Math.abs(parseFloat(head.style.left)+hx*parseFloat(head.style.width)/100-expected[0]),dy:Math.abs(parseFloat(head.style.top)+hy*parseFloat(head.style.height)/100-expected[1]),clip:getComputedStyle(portrait).clipPath,ax:portrait.style.getPropertyValue('--ax')}})''')
  for x in out:
   assert x['dx']<.001 and x['dy']<.001,x
   assert x['clip'].startswith('polygon('),x
   assert abs(float(x['ax'].strip('%'))-(x['a']%4)*100/3)<.001,x
 p.set_viewport_size({'width':1000,'height':2200});p.locator('#gallery').screenshot(path='/tmp/alif-actors.png')
 assert not errors,errors
 print('112 avatar/pose combinations; neck attachment, portrait identity, proportional square stage and valid clipping at 390x844 and 844x390; no JavaScript errors.')
 b.close()
s.shutdown()
