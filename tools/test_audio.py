"""Browser integration checks. Build first; requires playwright and Chromium.

CHROMIUM_PATH=/path/to/chromium python3 tools/test_audio.py
No network service, account or audio generation is needed.
"""
import json, os, re, threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *_): pass

INIT = """
localStorage.setItem('alifba.profils',JSON.stringify([{id:"amir",nom:"Amir",c:0,age:6,avatar:8}]));
localStorage.setItem('alifba.familySetup','true');
localStorage.setItem('alifba.profil','"amir"');
window.events=[];
const OriginalAudio=window.Audio;
window.Audio=function(...args){const a=new OriginalAudio(...args);
 for(const n of ['playing','ended','pause','error'])a.addEventListener(n,()=>events.push({n,src:a.src,t:performance.now()}));return a};
document.addEventListener('alifba:fox-audio',e=>events.push({...e.detail,t:performance.now()}));
"""

def run():
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://localhost:{server.server_port}/'
    checks=[]; errors=[]
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,
          args=['--no-sandbox','--autoplay-policy=no-user-gesture-required','--disable-dev-shm-usage'])
        context=browser.new_context(viewport={'width':390,'height':844})
        context.add_init_script(INIT)
        page=context.new_page();page.on('pageerror',lambda e: errors.append(str(e)))
        page.goto(url);page.wait_for_function('window.ABT && !document.querySelector("#spl")')
        page.keyboard.press('Shift')
        games=page.evaluate('Object.keys(ABT.games)')
        for width,height in ([] if os.environ.get('AUDIO_MIXER_ONLY') else [(360,640),(390,844),(844,390),(1200,800)]):
            page.set_viewport_size({'width':width,'height':height})
            for game in games:
                page.evaluate('''g=>{document.querySelector('#vcl').click();ABT.xClose();ABT.hideAll();document.querySelectorAll('.ov').forEach(e=>e.hidden=true);
                  ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose()}''',game)
                page.wait_for_timeout(70)
                screen=page.evaluate('g=>ABT.games[g].screen||g',game)
                assert page.locator('#'+screen).is_visible(), (game,width)
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2'), (game,width,'overflow')
            checks.append(f'{len(games)} games open at {width}x{height}, no horizontal overflow');print(checks[-1],flush=True)
        page.set_viewport_size({'width':390,'height':844})
        page.evaluate('''()=>{ABT.xClose();document.querySelectorAll('.ov').forEach(e=>e.hidden=true);ABT.lvOpen('gm');document.querySelector('#lvp').click();ABT.helpClose()}''')
        page.wait_for_function('AlifAudio.status.playing && AlifAudio.status.foreground===0')
        # All files decode in the actual browser, not just as filesystem metadata.
        decoded=page.evaluate('''async()=>{const c=new AudioContext(),out=[];
          for(const f of ['success','correct','error','surprise','victory','encourage','wait'].map(n=>'audio/fox/'+n+'.mp3').concat(Array.from({length:10},(_,i)=>'audio/music/world-'+i+'.ogg'))){
           const r=await fetch(f);if(!r.ok)throw Error(f);const b=await c.decodeAudioData(await r.arrayBuffer());out.push(b.duration)}await c.close();return out}''')
        assert len(decoded)==17 and all(d>0 for d in decoded)
        checks.append('7 reactions and 10 music loops decoded')
        # Real wrong answer, then retry: its teaching audio must wait for the fox.
        target=page.evaluate('ABT.states.gm.t[ABT.states.gm.i].id')
        wrong=page.locator(f'#gch button:not([data-id="{target}"])').first
        page.evaluate('events=[]');wrong.click();page.wait_for_timeout(1700)
        ev=page.evaluate('events'); starts=[e for e in ev if e.get('phase')=='start']
        assert len(starts)==1 and starts[0]['type']=='error', ev
        assert all(e['t']>=starts[0]['t']+900 for e in ev if e.get('n')=='playing'),ev
        checks.append('Wrong answer: one error reaction, then teaching audio')
        page.wait_for_function('!ABT.audioPending && ABT.states.gm.i===1 && !ABT.states.gm.busy')
        # Controlled recorded prompt for this mixer test; missing voices have separate coverage.
        page.evaluate('ABT.states.gm.t[ABT.states.gm.i]=ABT.ord().find(l=>l.audio.lettre);ABT.gRound()')
        page.wait_for_function('!ABT.audioPending')
        target=page.evaluate('ABT.states.gm.t[ABT.states.gm.i].id')
        page.evaluate("events=[];window.flights=0;new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(n=>{if(n.classList?.contains('fly'))flights++}))).observe(document.body,{childList:true})");page.locator(f'#gch button[data-id="{target}"]').click()
        page.wait_for_timeout(150)
        assert page.locator('.answer-halo,.answer-correct').count()==0
        assert page.evaluate('flights')==1
        assert page.evaluate('document.querySelector("#mas").classList.contains("voice-active")')
        page.screenshot(path=str(ROOT.parent/'alif-ba-success.png'))
        page.wait_for_timeout(3300)
        ev=page.evaluate('events'); starts=[e for e in ev if e.get('phase')=='start']
        assert starts and starts[0]['type']=='success',ev
        plays=[e for e in ev if e.get('n')=='playing']
        assert plays and plays[0]['t']>=starts[0]['t']+650,ev
        # The answer letter reaches ended rather than being cut by the next question.
        assert any(e.get('n')=='ended' and e['src']==plays[0]['src'] for e in ev),ev
        checks.append('Success: shared flying star from correct answer, fox animation, reaction before complete teaching audio')
        # Music keeps looping softly under pedagogy and restores its gain afterwards.
        page.wait_for_function('AlifAudio.status.foreground===0');page.evaluate('AlifAudio.foreground("test",true)');page.wait_for_timeout(350)
        low=page.evaluate('AlifAudio.status');assert low['playing'] and low['musicGain']<0.08,low
        page.evaluate('AlifAudio.foreground("test",false)');page.wait_for_timeout(500)
        normal=page.evaluate('AlifAudio.status');assert normal['playing'] and normal['musicGain']>0.15,normal
        for n in range(10):
            page.evaluate('n=>AlifAudio.world(n)',n)
            page.wait_for_function('n=>AlifAudio.status.musicTheme===n',arg=n)
        checks.append('Music ducking without stopping; ten world themes switch')
        # Independent controls persist and do not clear saved progress.
        page.evaluate('localStorage.setItem("alifba.test-progress","keep");AlifAudio.settings({effects:false,music:false})')
        assert not page.evaluate('AlifAudio.status.playing')
        page.reload();page.wait_for_function('window.ABT && !document.querySelector("#spl")')
        assert page.evaluate('AlifAudio.prefs.effects===false && AlifAudio.prefs.music===false && localStorage.getItem("alifba.test-progress")==="keep"')
        page.evaluate('ABT.ppOpen();ABT.ppTab("pre")');page.locator('#palegacy').click()
        assert not page.evaluate('AlifAudio.enabled()')
        checks.append('Audio controls persist; legacy fallback; saved sentinel preserved')
        page.emulate_media(reduced_motion='reduce')
        assert page.evaluate('''()=>{const e=document.createElement('span');e.className='answer-halo';document.body.append(e);const a=getComputedStyle(e).animationName;e.remove();return a==='none'}''')
        checks.append('Reduced-motion halo does not animate')
        # Service worker includes new assets in its real installed offline cache.
        page.evaluate('''async()=>{await navigator.serviceWorker.ready}''')
        cache_name=re.search(r'const CACHE = "([^"]+)"', (ROOT/'dist/sw.js').read_text())[1]
        cached=page.evaluate('''async(name)=>{const c=await caches.open(name);return (await c.keys()).map(r=>new URL(r.url).pathname)}''',cache_name)
        assert sum('/audio/fox/' in f and f.endswith('.mp3') for f in cached)==7
        assert sum('/audio/music/' in f and f.endswith('.ogg') for f in cached)==10
        assert '/family.css' in cached and '/images/family-avatars.png' in cached
        context.set_offline(True);page.reload();page.wait_for_function('window.ABT && window.AlifAudio')
        checks.append('New audio assets precached and app reloads offline')
        assert not errors,errors
        checks.append('No browser JavaScript errors')
        browser.close()
    server.shutdown()
    print(json.dumps({'checks':checks,'game_openings':0 if os.environ.get('AUDIO_MIXER_ONLY') else len(games)*4,'errors':errors},indent=2))

if __name__=='__main__': run()
