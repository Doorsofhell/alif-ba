"""Phonetic word selection, reveal lifecycle and non-square train atlas crops."""
import io, os, threading, unicodedata
from test_audio import *
from PIL import Image

server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844}); errors=[]
    page.on('pageerror',lambda e:errors.append(e.stack))
    page.add_init_script(INIT+"speechSynthesis.speak=u=>setTimeout(()=>u.onend?.(),20);speechSynthesis.cancel=()=>{};localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
    html=(ROOT/'dist/index.html').read_text();i=html.index('function answerNext(');j=html.index('function mark(',i)
    html=html[:i]+'function answerNext(fn){window.nextQuestion=fn}\n'+html[j:]
    page.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
    page.goto(f'http://localhost:{server.server_port}/index.html');page.wait_for_function('window.ABT && !document.querySelector("#spl")')
    page.evaluate('ABT.vOpen()')
    # Validate selected text independently of the JS matcher, including all random alternatives.
    rows=page.evaluate('''()=>ABT.states.vm.p.flatMap(l=>ABT.VOY.flatMap(v=>Array.from({length:25},()=>({id:l.id,letter:l.lettre,vowel:v.k,mark:v.m,word:ABT.soundWord(l,v)}))))''')
    assert len(rows)==26*4*25,len(rows)
    for r in rows:
        w=r['word'];assert w,(r['id'],r['vowel'],'no matching illustration')
        text=unicodedata.normalize('NFC',w['arabe']); matches=[]
        for i,c in enumerate(text):
            if c!=r['letter']:continue
            marks='';j=i+1
            while j<len(text) and unicodedata.combining(text[j]):marks+=text[j];j+=1
            if r['mark'] in marks or (r['vowel']=='soukoun' and j==len(text) and not marks):matches.append(i)
        assert matches,(r,w)
        assert (ROOT/'public'/w['image']).is_file()
        if w['audio']:assert (ROOT/'public'/w['audio']).is_file()
    def start(g,d=1):
        page.evaluate('''([g,d])=>{if(ABT.X)ABT.xClose();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.store.set('niv.amir.'+g,{d,n:1,s:{1:Array(10).fill(3),2:Array(10).fill(3),3:Array(10).fill(3)}});ABT.lvOpen(g);document.querySelector('#lvd [data-d="'+d+'"]').click();document.querySelector('#lvp').click();ABT.helpClose()}''',[g,d])
    for width,height in [(390,844),(844,390)]:
        page.set_viewport_size({'width':width,'height':height})
        for d in [1,2,3]:
            start('xt',d);page.wait_for_timeout(200)
            clips=page.locator('#xt .play-sprite clipPath').evaluate_all('es=>es.map(e=>e.id)')
            assert len(clips)>1 and len(set(clips))==len(clips)
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
            page.screenshot(path=f'/tmp/train158-{width}-{d}.png')
        start('vm',2)
        # Force three previously missing sounds through the actual question/reveal path.
        for letter,vowel in [(13,'i'),(15,'ou'),(28,'i')]:
            word=page.evaluate('''([id,k])=>{const s=ABT.states.vm;s.r=0;s.t[0]={l:s.p.find(l=>l.id===id),v:ABT.VOY.find(v=>v.k===k)};ABT.vRound();return s.t[0].word}''',[letter,vowel])
            pair=page.locator('#vm .letter-pair'); assert pair.locator('.letter-question').is_visible()
            assert pair.locator('.word-example:visible').count()==0
            assert pair.locator('.letter-hint img').get_attribute('src')==word['image']
            page.locator('#vtr [data-k="'+vowel+'"]').click(force=True)
            page.wait_for_selector('#vm .revealed .word-example:not([hidden])')
            assert pair.locator('.word-example b').inner_text()==word['arabe']
            page.wait_for_function('document.querySelector("#vm .word-example img").classList.contains("ab-art")')
            page.screenshot(path=f'/tmp/vowel158-{width}-{letter}.png')
        # Free mode: a new vowel clears the previous example, then a letter change clears it.
        page.evaluate('ABT.games.vm.free()');page.locator('#vtr [data-k="i"]').click(force=True)
        page.wait_for_selector('#vm .gtl.ex')
        assert page.locator('#vm .letter-pair').count()==0
        assert 'Voyelle magique' in page.locator('#vm>.persistent-title').inner_text()
        rect=page.locator('#vm .word-example.ex').bounding_box();assert rect['x']>=0 and rect['x']+rect['width']<=width+1 and rect['y']+rect['height']<=height,(width,rect)
        assert page.locator('#vm .word-example.ex').evaluate("e=>getComputedStyle(e).position==='relative'")
        page.screenshot(path=f'/tmp/vowel158-free-{width}.png')
        page.locator('#vtr [data-k="a"]').click(force=True)
        page.wait_for_selector('#vm .gtl.ex')
        current=page.evaluate('ABT.states.vm.l.lettre')
        text=page.locator('#vm .gtl.ex b').inner_text();assert current+'َ' in unicodedata.normalize('NFC',text),text
        page.locator('#vnx').click(force=True)
        assert page.locator('#vm .gtl.ex').count()==0
    # Browser-decoding all eight new recordings checks real media compatibility.
    decoded=page.evaluate('''async()=>{const c=new AudioContext(),names=['apricots','bone','clothes','cucumber','eggs','good','juice','winter'];return Promise.all(names.map(async n=>{const r=await fetch('audio/speech/examples158/'+n+'.mp3'),b=await c.decodeAudioData(await r.arrayBuffer());return b.duration}))}''')
    assert all(0.1<d<8 for d in decoded),decoded
    # A red lower row must never leak into either upper sprite in a tall or wide viewport.
    for slot in [0,1]:
        for width,height in [(100,240),(240,100)]:
            page.evaluate('''([slot,w,h])=>{ABT.hideAll();const el=document.createElement('div');el.id='crop-test';el.style='position:fixed;left:0;top:0;z-index:99999;background:white;width:'+w+'px;height:'+h+'px';el.innerHTML=ABT.playSprite(slot);document.body.append(el);const svg=el.querySelector('svg');svg.style='width:100%;height:100%';const atlas='<svg xmlns="http://www.w3.org/2000/svg" width="1254" height="1254"><path fill="blue" d="M0 0h1254v627H0z"/><path fill="red" d="M0 627h1254v627H0z"/></svg>';svg.querySelector('image').setAttribute('href','data:image/svg+xml;base64,'+btoa(atlas))}''',[slot,width,height])
            page.wait_for_timeout(80);im=Image.open(io.BytesIO(page.locator('#crop-test').screenshot())).convert('RGB')
            assert not any(r>200 and g<50 and b<50 for r,g,b in im.get_flattened_data()),(slot,width,height)
            assert any(b>200 and r<50 for r,g,b in im.get_flattened_data())
            page.locator('#crop-test').evaluate('e=>e.remove()')
    assert not errors,errors
    browser.close()
server.shutdown()
print('PASS: 104 sounds × 25 selections, matching images/audio, mystery and free-mode lifecycle, 8 audio decodes, three train difficulties in both orientations, no atlas leaks.')
