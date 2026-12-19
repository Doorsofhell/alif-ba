"""Real recorded playback, exact vowel matching, fallback, cancellation and offline cache.

Build first. CHROMIUM_PATH=/path/to/chromium python3 tools/test_recorded_audio157.py
"""
import json,os,threading
from functools import partial
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from test_audio import ROOT,Quiet,INIT

SYNTH='''
const registerSW=navigator.serviceWorker.register.bind(navigator.serviceWorker);navigator.serviceWorker.register=()=>Promise.resolve(null);window.enableSW=()=>registerSW('sw.js');
window.spoken=[];window.testVoices=[{lang:'ar-SA',name:'Arabic test voice'}];
window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}};
speechSynthesis.getVoices=()=>testVoices;
speechSynthesis.speak=u=>{spoken.push({text:u.text,lang:u.lang});u.onstart?.();setTimeout(()=>u.onend?.(),40)};
speechSynthesis.cancel=()=>{};
'''
def run():
 server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
 threading.Thread(target=server.serve_forever,daemon=True).start()
 errors=[]
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required','--disable-dev-shm-usage'])
  ctx=browser.new_context(viewport={'width':390,'height':844});ctx.add_init_script(INIT+SYNTH)
  page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.goto(f'http://localhost:{server.server_port}/');page.wait_for_function('window.ABT && !document.querySelector("#spl")')
  page.evaluate('AlifAudio.settings({effects:false,music:false,nature:false});ABT.vxStop();events=[];spoken=[]')
  coverage=page.evaluate('''()=>Object.fromEntries(['CK','JD','FM','TB'].map(k=>[k,ABT[k].map(x=>({text:x[0],recorded:ABT.recordingSources(x[0]).length>0}))]))''')
  for key in ['CK','JD','FM']:assert all(x['recorded'] for x in coverage[key]),(key,coverage[key])
  assert page.evaluate('ABT.recordingSources("عَلَم").length>0 && ABT.recordingSources("عِلْم").length===0 && ABT.recordingSources("بَنْ").length===0 && ABT.recordingSources("بَابًا").length===0')
  assert page.evaluate('ABT.recordingSources("بَ")[0]!==ABT.recordingSources("بِ")[0] && ABT.recordingSources("ثَ").length===0 && ABT.recordingSources("ثَاء").length===0 && ABT.recordingSources("تَاء").length===0')
  # Actual media events: same colors/days used by all games; no synthesizer called.
  for word in ['أَحْمَر','الإِثْنَيْن','أَب','بَقَرَة','أُذُن','ثَلَاثَةَ عَشَر','شَجَرَة','بَالُون','حَمَامَة','أَبِي']:
   page.evaluate('w=>{ABT.say(w);events=[];spoken=[]}',word)
   page.wait_for_function('events.some(e=>e.n==="playing")',timeout=20000)
   page.wait_for_function('events.some(e=>e.n==="ended")',timeout=20000)
   assert page.evaluate('spoken.length===0'),word
  print('PASS: colors, days, family, exact vowels and recorded replay without synthesis',flush=True)
  # Read-fill callbacks follow a real recording to completion.
  page.evaluate('''()=>{const el=document.createElement('span');el.id='recorded-read-test';document.body.append(el);window.readDone=0;ABT.readFill(el,'أَحْمَر',()=>readDone++)}''')
  page.wait_for_function('readDone===1',timeout=20000);assert page.locator('#recorded-read-test').evaluate("e=>e.classList.contains('read-done')")
  # A browser autoplay denial is transient, not a bad recording or a reason to synthesize.
  page.evaluate('''()=>{const O=window.Audio;window.Audio=function(...args){const a=new O(...args);a.play=()=>Promise.reject(new DOMException('Blocked','NotAllowedError'));return a};spoken=[];ABT.say('حَمَامَة');window.Audio=O}''')
  page.wait_for_timeout(200);assert page.evaluate('spoken.length===0 && ABT.recordingSources("حَمَامَة").length>0')
  page.evaluate('events=[];ABT.say("حَمَامَة")');page.wait_for_function('events.some(e=>e.n==="playing")');page.wait_for_function('events.some(e=>e.n==="ended")')
  if os.environ.get('AUDIO_AUTOPLAY_ONLY'):
   assert not errors,errors
   browser.close();server.shutdown();print('PASS: autoplay denial preserves native recording and retry without synthesis',flush=True);return
  # One failed recording invokes precisely one authorized Arabic fallback.
  src=page.evaluate('ABT.recordingSources("بَقَرَة")[0]');page.route('**/'+src,lambda route:route.abort())
  page.evaluate('()=>{events=[];spoken=[];ABT.say("بَقَرَة")}')
  page.wait_for_function('spoken.length===1',timeout=20000);assert page.evaluate('spoken[0].lang==="ar-SA" && spoken[0].text==="بَقَرَة"')
  assert not page.evaluate('ABT.recordingSources("بَقَرَة").length')
  page.unroute('**/'+src)
  # Missing recordings keep genuine Arabic synthesis; French instructions stay available.
  page.evaluate('spoken=[];ABT.say("نَصّ غَيْر مُسَجَّل")');page.wait_for_function('spoken.length===1 && spoken[0].lang==="ar-SA"')
  page.evaluate('ABT.say("أَحْمَر");events=[]');page.wait_for_function('events.some(e=>e.n==="playing")',timeout=10000)
  page.evaluate('ABT.voix("Bonjour")');page.wait_for_function('spoken.some(u=>u.lang==="fr-FR")')
  page.evaluate('testVoices=[{lang:"fr-FR",name:"French only"}];spoken=[];ABT.say("نَصّ غَيْر مُسَجَّل")');page.wait_for_timeout(200);assert page.evaluate('spoken.length===0')
  # Cancel during first item: second item can never start later.
  page.evaluate('ABT.seqSay(["أَحْمَر","أَزْرَق"]);events=[]');page.wait_for_function('events.some(e=>e.n==="playing")');page.evaluate('ABT.vxStop();events=[]');page.wait_for_timeout(2500);assert page.evaluate('!events.some(e=>e.n==="playing")')
  # Parent information remains responsive and does not change children/progress.
  page.evaluate('ABT.store.set("audio157-check","keep");ABT.ppOpen();ABT.ppTab("pre")')
  for size in [(360,640),(844,390)]:
   page.set_viewport_size(dict(zip(['width','height'],size)));assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
  print('PASS: failure handling, Arabic-only fallback, retained fallback, cancellation and responsive settings',flush=True)
  # Decode every newly bundled file, including nonempty waveforms.
  manifest=json.loads((ROOT/'data/prononciations.json').read_text());files=sorted({e['audio'] for e in manifest['entries'] if e['audio'].startswith('audio/speech/')})
  decoded=page.evaluate('''async files=>{const c=new AudioContext(),out=[];for(const f of files){const r=await fetch(f);if(!r.ok)throw Error(f);const b=await c.decodeAudioData(await r.arrayBuffer());let peak=0;for(const v of b.getChannelData(0))peak=Math.max(peak,Math.abs(v));if(b.duration<.15||peak<.01)throw Error('Empty audio '+f);out.push(f)}await c.close();return out.length}''',files)
  assert decoded==len(files)
  page.evaluate('async()=>{await enableSW();await navigator.serviceWorker.ready}');page.reload();page.wait_for_function('window.ABT && !document.querySelector("#spl")')
  assert page.evaluate('ABT.store.get("audio157-check")==="keep" && ABT.store.get("profil")==="amir"')
  await_cache='''async()=>{const names=await caches.keys();for(const n of names){const c=await caches.open(n);if(await c.match('audio/speech/credits.json'))return true}return false}'''
  page.wait_for_function(await_cache,timeout=30000)
  ctx.set_offline(True)
  assert page.evaluate('''async files=>{for(const f of files){const r=await fetch(f);if(!r.ok)return false}return (await fetch('audio/speech/credits.json')).ok}''',files)
  assert not errors,errors
  print(f'PASS: {decoded} new recordings decoded, attributed and cached offline; settings persist; no JavaScript errors',flush=True)
  print(json.dumps(coverage,ensure_ascii=False))
  browser.close()
 server.shutdown()
if __name__=='__main__':run()
