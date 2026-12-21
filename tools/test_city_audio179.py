"""Reproduce background replay/locked destinations, delayed callbacks and retired dolphin."""
import threading
from test_audio import *
from test_recorded_audio157 import SYNTH
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 html=(ROOT/'dist/index.html').read_text().replace('function play(src,fallback,done){','function play(src,fallback,done){window.wordCalls.push({src,text:fallback});')
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
 p.add_init_script(INIT+SYNTH+'''window.wordCalls=[];window.holdSpeech=false;window.holdMedia=false;
 speechSynthesis.speak=u=>{window.lastSpeech=u;spoken.push({text:u.text,lang:u.lang});if(!holdSpeech){u.onstart?.();setTimeout(()=>u.onend?.(),40)}};
 const oldAudio=window.Audio;window.Audio=function(...args){const a=holdMedia?new oldAudio():new oldAudio(...args),play=a.play.bind(a);a.play=()=>{window.lastMedia=a;return holdMedia?Promise.resolve():play()};return a};
 localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));''')
 p.goto(f'http://localhost:{server.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")');p.emulate_media(reduced_motion='reduce')
 def start(g):
  p.evaluate('''g=>{ABT.vxStop();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);spoken=[];wordCalls=[];ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()}''',g)
 # Hold the French instruction and tap roads repeatedly. Old behavior restarted it.
 p.evaluate('holdSpeech=true');start('nb');p.wait_for_function('spoken.length===1');p.evaluate('window.firstSpeech=lastSpeech')
 for _ in range(8):p.locator('#ndsc .city-walk-path').first.dispatch_event('click')
 assert p.evaluate('spoken.length===1 && ABT.states.nb.awaiting')
 p.evaluate('holdSpeech=false;firstSpeech.onend()');p.wait_for_function('!ABT.states.nb.awaiting',timeout=20000)
 assert p.evaluate('spoken.filter(u=>u.lang==="fr-FR").length===1')
 # Explicit speaker replay stays Arabic; an old callback cannot restart the French prompt.
 p.evaluate('wordCalls=[];spoken=[]');p.locator('#ndsp').click();p.locator('#ndsp').click();p.evaluate('firstSpeech.onend()')
 p.wait_for_function('!ABT.states.nb.awaiting',timeout=20000)
 assert p.evaluate('!spoken.some(u=>u.lang==="fr-FR") && wordCalls.every(w=>w.text===ABT.states.nb.t[ABT.states.nb.i].ar)')
 print('PASS: background taps never restart the prompt; explicit replay is Arabic; stale completion ignored',flush=True)
 # A stalled media element no longer locks destinations indefinitely, in either city.
 p.clock.install();p.clock.pause_at("2030-01-01T00:00:00Z")
 for g in ['mm','nb']:
  p.evaluate('holdMedia=true');start(g)
  
  if g=='nb':p.locator('#ndsp').dispatch_event('click')
  assert p.evaluate('wordCalls.length>0')
  p.evaluate('()=>{window.staleEnd=lastMedia.onended}')
  assert p.evaluate('g=>ABT.states[g].awaiting',g),p.evaluate('g=>({g,awaiting:ABT.states[g].awaiting,wordCalls,holdMedia,spoken})',g)
  p.clock.fast_forward(20001)
  assert p.evaluate('g=>!ABT.states[g].awaiting && document.querySelector("#"+g).dataset.cityReady==="1"',g)
  p.evaluate('holdMedia=false;staleEnd?.()')
  prefix='m' if g=='mm' else 'nd'
  k=p.evaluate('''g=>{const m=ABT.states[g],q=m.t[m.i];return m.places.findIndex((p,k)=>g==='nb'?q.answers.includes(p.id):m.c[k].id===q.id)}''',g)
  p.locator(f'#{prefix}sc .hs[data-k="{k}"]').dispatch_event('click')
  p.wait_for_function('g=>ABT.states[g].score9.a[0]===true',arg=g)
  print('PASS:',g,'stalled audio releases choices and accepts a correct destination',flush=True)
 # Reject the flagged file in both implicit lookup and explicit playback paths.
 p.evaluate('ABT.vxStop();ABT.hideAll();spoken=[];ABT.say("دُلْفِين")')
 p.wait_for_function('spoken.length===1')
 assert p.evaluate('ABT.recordingSources("دُلْفِين").length===0 && spoken[0].lang==="ar-SA"')
 p.evaluate('spoken=[];ABT.play("audio/speech/lingua-fjmustak/008.mp3","دُلْفِين")')
 p.wait_for_function('spoken.length===1');assert p.evaluate('spoken[0].text==="دُلْفِين" && spoken[0].lang==="ar-SA"')
 assert not errors,errors
 b.close()
server.shutdown()
print('PASS: retired dolphin uses Arabic TTS everywhere; no JS errors',flush=True)
