"""Word illustrations: coverage, original attributes, dynamic sources, fallback, offline."""
import json, os, re, threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
ITEMS = json.loads((ROOT/'public/illustrations/manifest.json').read_text())['items']

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass

server = ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT/'dist')))
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f'http://localhost:{server.server_port}/'
SEED = """localStorage.setItem('alifba.profils',JSON.stringify([{id:'lina',nom:'Lina',age:6,sexe:'fille',avatar:0,c:0}]));localStorage.setItem('alifba.profil','"lina"');localStorage.setItem('alifba.familySetup','true');"""

def gallery(page, files):
    page.evaluate('''files=>{document.querySelector('#art-audit')?.remove();const b=document.createElement('div');b.id='art-audit';b.style='position:fixed;inset:0;z-index:500;overflow:auto;background:#fff6e4;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:20px';b.innerHTML=files.map(file=>`<div><img src="${file}" alt="${file}" style="width:128px;height:128px"><small>${file}</small></div>`).join('');document.body.appendChild(b)}''', files)

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'), headless=True, args=['--no-sandbox'])
    context = browser.new_context(viewport={'width':390,'height':844})
    context.add_init_script(SEED)
    page = context.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(url)
    page.wait_for_function('!document.querySelector("#spl")')
    files = list(ITEMS)
    assert len(files) == 280
    page.wait_for_function('document.querySelectorAll("#jx .tile:not(#xmb) .pic svg.ab-game-art").length===38', timeout=120000)
    game_items = json.loads((ROOT/'public/game-thumbnails/manifest.json').read_text())['items']
    tile_ids = page.locator('#jx .tile').evaluate_all('(nodes)=>nodes.map(n=>n.id)')
    assert set(tile_ids) == set(game_items) | {"xmb"}
    assert page.locator('#map svg.ab-game-art').count() > 0
    page.locator('#nvj').click()
    page.screenshot(path='/tmp/alif-games-new-art.png')
    page.locator('#jxh').evaluate('(button)=>button.click()')
    gallery(page, files)
    page.wait_for_function('document.querySelectorAll("#art-audit img.ab-art").length===280', timeout=120000)
    rows = page.locator('#art-audit img').evaluate_all('''nodes=>nodes.map(e=>({src:e.getAttribute('src'),alt:e.alt,key:e.dataset.artKey,bg:getComputedStyle(e).backgroundImage,content:getComputedStyle(e).content}))''')
    for row, file in zip(rows, files):
        assert row['src'] == file and row['alt'] == file and row['key'] == file[4:]
        assert ITEMS[file]['atlas'] in row['bg'] and row['content'].startswith('url(')
    first = page.locator('#art-audit img').first
    first.evaluate('(e)=>e.src="img/28_10.svg"')
    page.wait_for_function('document.querySelector("#art-audit img").dataset.artKey==="28_10.svg"')
    assert 'atlas-18.webp' in first.evaluate('(e)=>getComputedStyle(e).backgroundImage')
    first.evaluate('(e)=>e.src="images/alif-ba-logo.png"')
    page.wait_for_function('!document.querySelector("#art-audit img").classList.contains("ab-art")')
    first.evaluate('(e)=>e.src="img/01.svg"')
    page.wait_for_function('document.querySelector("#art-audit img").classList.contains("ab-art")')
    page.evaluate('document.querySelector("#art-audit").remove()')
    for _ in range(3): page.locator('#brand-button').click()
    page.evaluate('async()=>{await navigator.serviceWorker.ready}')
    page.wait_for_function('navigator.serviceWorker.controller!==null')
    cache_name = re.search(r'const CACHE = "([^"]+)"', (ROOT/'dist/sw.js').read_text())[1]
    cached = page.evaluate('''async(name)=>{return(await(await caches.open(name)).keys()).map(r=>new URL(r.url).pathname)}''', cache_name)
    assert sum('/illustrations/atlas-' in n and n.endswith('.webp') for n in cached) == 18
    assert sum('/game-thumbnails/atlas-' in n and n.endswith('.webp') for n in cached) == 3
    context.set_offline(True)
    page.reload()
    page.wait_for_function('!document.querySelector("#spl")')
    gallery(page, files)
    page.wait_for_function('document.querySelectorAll("#art-audit img.ab-art").length===280', timeout=120000)
    page.wait_for_function('document.querySelectorAll("#jx .tile:not(#xmb) .pic svg.ab-game-art").length===38', timeout=120000)
    assert not errors, errors
    # A missing atlas must leave its original SVG visible.
    fallback = browser.new_context(service_workers='block')
    fallback.add_init_script(SEED)
    fallback.route('**/illustrations/atlas-02.webp', lambda route: route.abort())
    fallback.route('**/game-thumbnails/atlas-01.webp', lambda route: route.abort())
    other = fallback.new_page()
    other.goto(url)
    other.wait_for_function('!document.querySelector("#spl")')
    blocked = [file for file,item in ITEMS.items() if item['atlas'].endswith('atlas-02.webp')]
    gallery(other, blocked)
    other.wait_for_timeout(500)
    assert other.locator('#art-audit img.ab-art').count() == 0
    assert other.locator('#art-audit img').first.evaluate('(e)=>e.complete&&e.naturalWidth>0')
    assert other.locator('#play .pic svg.ab-game-art').count() == 0
    assert other.locator('#play .pic svg path').first.evaluate('(e)=>getComputedStyle(e).visibility') == 'visible'
    browser.close()
server.shutdown()
print('PASS: 280 word images, 38 game tiles and map thumbnails, original paths/labels, dynamic sources, logos, offline rendering, SVG fallback; no JS errors')
