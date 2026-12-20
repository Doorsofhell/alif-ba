"""Native city words, immediate scenery and delayed selection and winding roads using the shared components."""
import os,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.add_init_script(INIT+"const trackedAudio=window.Audio;window.Audio=function(...args){const a=new trackedAudio(...args);window.lastAudio164=a;return a};window.spoken=[];window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}};speechSynthesis.getVoices=()=>[{lang:'ar-SA',name:'Arabic'}];speechSynthesis.speak=u=>{spoken.push(u.text);setTimeout(()=>u.onend?.(),30)};speechSynthesis.cancel=()=>{};localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 initial=p.evaluate("()=>{ABT.hideAll();ABT.lvOpen('mm');document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync();ABT.states.mm.t[0]=ABT.ord().find(l=>l.id===2);ABT.mRound();return{awaiting:ABT.states.mm.awaiting,visible:[...document.querySelectorAll('#msc .hs')].every(e=>getComputedStyle(e).visibility!=='hidden'),blocked:[...document.querySelectorAll('#msc .hs')].every(e=>getComputedStyle(e).pointerEvents==='none')}}")
 assert initial['awaiting'] and initial['visible'] and initial['blocked'],initial
 p.wait_for_function('!ABT.states.mm.awaiting');assert p.locator('#msc .hs:visible').count()==3
 assert p.evaluate("events.some(e=>e.n==='ended'&&e.src.includes('lettre_'))")
 # Retry while the question is playing: the cancelled first callback cannot unlock choices.
 assert p.evaluate('()=>{ABT.mRound();document.querySelector("#msp").click();return [...document.querySelectorAll("#msc .hs")].every(e=>getComputedStyle(e).pointerEvents==="none")}')
 p.wait_for_function('!ABT.states.mm.awaiting')
 # Every family/difficulty/round has several distinct choices, including formerly guided rounds.
 report=p.evaluate('''()=>{let rounds=0;const P=ABT.places,L=ABT.ord();for(const d of[1,2,3])for(const l of L)for(let r=0;r<9;r++){const m=P.mission(l,L,d===1?3:4,r,d);if(m.guided||m.places.length!==(d===1?3:4)||!m.places.some(p=>p.firstId===l.id))throw Error('Bad mission');if(new Set(m.places.map(p=>p.atlas+':'+p.slot)).size!==m.places.length)throw Error('Repeated image');rounds++}return rounds}''');assert report==756
 # Every path bends away from its direct chord, even alif and short lower branches.
 bends=p.evaluate('''()=>{const P=ABT.places,L=ABT.ord();let min=Infinity,count=0;for(const [w,h,land]of[[360,410,false],[390,614,false],[844,216,true]])for(const l of L)for(const v of[0,1]){const stage=P.stage(P.journey(null),w,h,[l.lettre,l.lettre,l.lettre,l.lettre],v,land);for(let k=0;k<stage.paths.length;k++){const el=document.createElementNS('http://www.w3.org/2000/svg','path');el.setAttribute('d',stage.paths[k]);const len=el.getTotalLength(),a=stage.start,z=stage.destinations[k],dx=z.x-a[0],dy=z.y-a[1],chord=Math.hypot(dx,dy);let max=0;for(let i=0;i<=100;i++){const p=el.getPointAtLength(len*i/100);max=Math.max(max,Math.abs((p.x-a[0])*dy-(p.y-a[1])*dx)/chord)}min=Math.min(min,max);if(max<6)throw Error('Direct road '+l.lettre+' '+k+' '+max);count++}}return{min,count}}''')
 manifest=json.loads((ROOT/'data/prononciations.json').read_text());new=[e for e in manifest['entries'] if '/city164/' in e['audio']];assert len(new)==17
 for e in new:
  assert e['source'] in ['antura','shtooka','lingua-fjmustak'] and (ROOT/'public'/e['audio']).is_file()
  p.evaluate("([src,text])=>{ABT.vxStop();events=[];spoken=[];ABT.play(src,text)}",[e['audio'],e['text']]);p.wait_for_function("events.some(e=>e.n==='playing')");p.wait_for_function("events.some(e=>e.n==='ended')");assert p.evaluate('spoken.length')==0,e['text']
 # Audio completion callbacks fire once; cancellation does not unlock an old scene.
 p.evaluate("window.done164=0;ABT.play(null,'مَصْنَع',()=>done164++);ABT.vxStop()");p.wait_for_timeout(150);assert p.evaluate('done164')==0
 p.evaluate("ABT.play(null,'مَصْنَع',()=>done164++)");p.wait_for_function('done164===1');p.evaluate("lastAudio164.dispatchEvent(new Event('ended'))");p.wait_for_timeout(50);assert p.evaluate('done164')==1
 decoded=p.evaluate('''async files=>{const c=new AudioContext();for(const f of files){const r=await fetch(f);if(!r.ok)throw Error(f);const b=await c.decodeAudioData(await r.arrayBuffer());if(b.duration<.15)throw Error('Empty '+f);let peak=0;for(const v of b.getChannelData(0))peak=Math.max(peak,Math.abs(v));if(peak<.01)throw Error('Silent '+f)}await c.close();return files.length}''',[e['audio'] for e in new]);assert decoded==17
 files=['places.js','game-ui.css','illustrations/decor-town.webp']+[e['audio'] for e in new]
 sw=(ROOT/'dist/sw.js').read_text();assert all('./'+f in sw for f in files)
 assert p.locator('#msc .city-landscape').count()==1 and p.locator('#msc .city-scenery').count()==1
 assert p.locator('#msc .city-cloud').evaluate_all('es=>es.every(e=>e.getAnimations().length===0)')
 # Shared scenery is listed once; install and fetch the new assets fully offline.
 precache=json.loads(re.search(r'const FILES = (\[.*?\]);',sw).group(1));assert len(precache)==len(set(precache))
 p.evaluate('async()=>{await navigator.serviceWorker.register("./sw.js");await navigator.serviceWorker.ready}');p.reload();p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 p.wait_for_function("async()=>{for(const n of await caches.keys()){const c=await caches.open(n);if(await c.match('illustrations/decor-town.webp'))return true}return false}",timeout=30000)
 p.context.set_offline(True)
 assert p.evaluate('''async files=>{for(const f of files){const r=await fetch(f);if(!r.ok)return false}return (await fetch('audio/speech/credits.json')).ok}''',files)
 assert not errors,errors
 print('PASS:',report,'multiple-choice missions;',bends,'winding roads; actual question end before choices; 17 native files played/decoded with no synthesis; callback cancellation; scenery, reduced motion and precache.')
 b.close()
s.shutdown()
