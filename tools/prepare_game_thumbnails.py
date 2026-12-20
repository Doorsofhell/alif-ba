"""Encode game atlases without resizing and preserve the original SVG icons as fallback."""
import json,sys
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'public/game-thumbnails'
OUT.mkdir(exist_ok=True)
if len(sys.argv)>1:
    batch=int(sys.argv[1])
    with Image.open(sys.argv[2]) as source:
        assert source.width==source.height
        source.convert('RGBA').save(OUT/f'atlas-{batch:02}.webp','WEBP',lossless=True,method=6)
    print(f'Game atlas {batch} packaged')
    sys.exit(0)
items=json.loads((ROOT/'docs/game-thumbnails-inventory.json').read_text())
manifest={item['id']:{'atlas':item.get('asset',f'game-thumbnails/atlas-{index//16+1:02}.webp'),'slot':0 if item.get('grid')==1 else index%16,'fr':item['fr'],**({'grid':item['grid']} if 'grid' in item else {})} for index,item in enumerate(items)}
(OUT/'manifest.json').write_text(json.dumps({'grid':4,'items':manifest},ensure_ascii=False,indent=2))
css=['svg.ab-game-art{background-repeat:no-repeat;background-size:400% 400%;background-origin:content-box;background-clip:content-box}svg.ab-game-art>*{visibility:hidden}']
for key,item in manifest.items():
    n=item['slot']
    if item.get('grid')==1:
        css.append(f'svg.ab-game-art[data-game-art="{key}"]{{background-image:url("{item["atlas"]}");background-size:contain;background-position:center}}')
        continue
    css.append(f'svg.ab-game-art[data-game-art="{key}"]{{background-image:url("{item["atlas"]}");background-position:{n%4*100/3:.6f}% {n//4*100/3:.6f}%}}')
(ROOT/'public/game-thumbnails.css').write_text('\n'.join(css)+'\n')
js="""/* Approved game thumbnails; original SVG paths and events are retained. */
(()=>{'use strict';const MAP=__MAP__,ready=new Set(),pending=new Map();
function update(svg){if(svg.tagName.toLowerCase()!=='svg')return;
 const id=svg.dataset.gameArt||svg.closest('#jx button.tile')?.id,asset=MAP[id];if(!asset)return;
 svg.dataset.gameArt=id;if(ready.has(asset)){svg.classList.add('ab-game-art');return}
 if(pending.has(asset))return;
 const image=new Image();pending.set(asset,image);
 image.onload=async()=>{try{if(image.decode)await image.decode()}catch{pending.delete(asset);return}ready.add(asset);document.querySelectorAll('svg[data-game-art]').forEach(node=>{if(MAP[node.dataset.gameArt]===asset)node.classList.add('ab-game-art')})};
 image.onerror=()=>pending.delete(asset);image.src=new URL(asset,document.baseURI).href;
}
function scan(node){if(node.nodeType!==1)return;if(node.tagName.toLowerCase()==='svg')update(node);node.querySelectorAll('svg').forEach(update)}
new MutationObserver(changes=>{for(const change of changes)change.addedNodes.forEach(scan)}).observe(document.documentElement,{subtree:true,childList:true});
document.querySelectorAll('#jx .tile .pic svg,svg[data-game-art]').forEach(update);
})();
""".replace('__MAP__',json.dumps({k:v['atlas'] for k,v in manifest.items()},separators=(',',':')))
(ROOT/'public/game-thumbnails.js').write_text(js)
print(f'{len(manifest)} game thumbnails mapped')
