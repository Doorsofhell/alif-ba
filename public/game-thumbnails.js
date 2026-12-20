/* Approved game thumbnails; original SVG paths and events are retained. */
(()=>{'use strict';const MAP={"lets":"game-thumbnails/atlas-01.webp","play":"game-thumbnails/atlas-01.webp","play2":"game-thumbnails/atlas-01.webp","play3":"game-thumbnails/atlas-01.webp","play4":"game-thumbnails/atlas-01.webp","play5":"game-thumbnails/atlas-01.webp","mais":"game-thumbnails/atlas-01.webp","play6":"game-thumbnails/atlas-01.webp","loto":"game-thumbnails/atlas-01.webp","memo":"game-thumbnails/atlas-01.webp","kpt":"game-thumbnails/atlas-01.webp","trace":"game-thumbnails/atlas-01.webp","vrai":"game-thumbnails/atlas-01.webp","slt":"game-thumbnails/atlas-01.webp","xpe":"game-thumbnails/atlas-01.webp","xtr":"game-thumbnails/atlas-01.webp","xch":"game-thumbnails/atlas-02.webp","xmy":"game-thumbnails/atlas-02.webp","xcm":"game-thumbnails/atlas-02.webp","xlb":"game-thumbnails/atlas-02.webp","xnb":"game-thumbnails/atlas-02.webp","xbd":"game-thumbnails/atlas-02.webp","xkb":"game-thumbnails/atlas-02.webp","xjb":"game-thumbnails/atlas-02.webp","xfb":"game-thumbnails/atlas-02.webp","xwb":"game-thumbnails/atlas-02.webp","xub":"game-thumbnails/atlas-02.webp","xhb":"game-thumbnails/atlas-02.webp","bsb0":"game-thumbnails/atlas-02.webp","bsb1":"game-thumbnails/atlas-02.webp","bsb2":"game-thumbnails/atlas-02.webp","bsb3":"game-thumbnails/atlas-02.webp","bsb4":"game-thumbnails/atlas-03.webp","bsb5":"game-thumbnails/atlas-03.webp","bsb6":"game-thumbnails/atlas-03.webp","bsb7":"game-thumbnails/atlas-03.webp","bsb8":"game-thumbnails/atlas-03.webp","bsb9":"game-thumbnails/atlas-03.webp","need":"game-thumbnails/need.webp"},ready=new Set(),pending=new Map();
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
