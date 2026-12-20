"""Package generated atlases for the web app, without resizing or modifying their pixels.

Usage: python3 tools/prepare_illustrations.py /absolute/path/generated-atlases.json
The input is [{"batch":1,"path":"...png"}, ...]. Artwork is generated separately.
"""
import json,sys
from pathlib import Path
from PIL import Image,ImageChops
ROOT=Path(__file__).resolve().parents[1]
ITEMS=json.loads((ROOT/'docs/illustrations-inventory.json').read_text())
OUT=ROOT/'public/illustrations'
OUT.mkdir(exist_ok=True)
if len(sys.argv)>1:
 sources = ([{'batch':int(sys.argv[2]),'path':sys.argv[3]}] if sys.argv[1]=='--atlas' else json.loads(Path(sys.argv[1]).read_text()))
 for source in sources:
  destination=OUT/f"atlas-{source['batch']:02}.webp"
  if destination.exists():continue
  with Image.open(source['path']) as im:
   assert im.width==im.height,source
   original=im.convert('RGBA')
   assert original.getextrema()[3][0]==0, 'Atlas must have transparent padding'
   original.save(destination,'WEBP',lossless=True,method=6)
   with Image.open(destination) as decoded:
    assert ImageChops.difference(original,decoded.convert('RGBA')).getbbox() is None
if len(sys.argv)>1 and sys.argv[1]=='--atlas':
 print(f'Atlas {sources[0]["batch"]} packaged')
 sys.exit(0)
manifest={item['file']:{'atlas':item.get('atlas',f'illustrations/atlas-{index//16+1:02}.webp'),'slot':item.get('slot',index%16),'fr':item['fr'],'ar':item['ar']} for index,item in enumerate(ITEMS)}
(OUT/'manifest.json').write_text(json.dumps({'grid':4,'items':manifest},ensure_ascii=False,indent=2))
css=['/* New illustrations: the original img source remains the fallback. No artwork is cropped or redrawn by this stylesheet. */',
'''img.ab-art{content:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='128' height='128' viewBox='0 0 128 128'%3E%3C/svg%3E");background-repeat:no-repeat;background-size:400% 400%;background-origin:content-box;background-clip:content-box}''']
for file,item in manifest.items():
 slot=item['slot'];key=file.rsplit('/',1)[1]
 css.append(f'img.ab-art[data-art-key="{key}"]{{background-image:url("{item["atlas"]}");background-position:{slot%4*100/3:.6f}% {slot//4*100/3:.6f}%}}')
(ROOT/'public/illustrations.css').write_text('\n'.join(css)+'\n')
# Keep source attributes, event listeners, alt text, layout and original assets intact.
# Enable the atlas skin only after its complete bitmap has decoded successfully.
js='''/* Alif-Ba illustrated word assets: progressive CSS skin with original SVG fallback. */
(()=>{'use strict';
const MAP=__MAP__,ready=new Set(),pending=new Map();
function key(img){try{const p=new URL(img.getAttribute('src'),document.baseURI).pathname;const i=p.lastIndexOf('/img/');return i>=0?'img/'+p.slice(i+5):null}catch{return null}}
function update(img){const k=key(img),asset=MAP[k];if(!asset){img.classList.remove('ab-art');delete img.dataset.artKey;return}
 img.dataset.artKey=k.slice(4);
 if(ready.has(asset)){img.classList.add('ab-art');return}
 img.classList.remove('ab-art');
 if(pending.has(asset))return;
 const image=new Image();pending.set(asset,image);
 image.onload=async()=>{try{if(image.decode)await image.decode()}catch{return}ready.add(asset);document.querySelectorAll('img[data-art-key]').forEach(node=>{if(MAP[key(node)]===asset)node.classList.add('ab-art')})};
 image.onerror=()=>pending.delete(asset);image.src=new URL(asset,document.baseURI).href;
}
function scan(node){if(node.nodeType!==1)return;if(node.matches('img'))update(node);node.querySelectorAll('img').forEach(update)}
new MutationObserver(changes=>{for(const change of changes){if(change.type==='attributes')update(change.target);else change.addedNodes.forEach(scan)}}).observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});
document.querySelectorAll('img').forEach(update);
})();
'''.replace('__MAP__',json.dumps({k:v['atlas'] for k,v in manifest.items()},separators=(',',':')))
(ROOT/'public/illustrations.js').write_text(js)
print(f'{len(manifest)} illustrations mapped; {len(list(OUT.glob("atlas-*.webp")))} atlases packaged')
