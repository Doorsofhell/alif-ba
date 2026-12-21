/* One destination bank, sign renderer and letter-inspired path for place activities. */
window.AlifPlaces={create({data,esc}){
 const items=data.items,last=new Map();let serial=0,recent=new Set();
 const shuffle=a=>{const out=[...a];for(let i=out.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[out[i],out[j]]=[out[j],out[i]]}return out};
 let warming=null;const warmImages=[];
 function warm(){if(warming)return warming;const assets=[...new Set([...items.map(p=>p.atlas),...Object.values(data.scenery||{}).map(p=>p.atlas)])];warming=Promise.all(assets.map(src=>new Promise(resolve=>{const img=new Image();warmImages.push(img);img.onload=()=>{if(img.decode)img.decode().catch(()=>{}).then(resolve);else resolve()};img.onerror=()=>{warming=null;resolve()};img.src=src})));return warming}
 const key=p=>p.atlas+':'+p.slot;
 function word(p){return{...p,placeId:p.id}}
 function mission(letter,pool,count,round,difficulty){
  const allowed=new Set(pool.map(l=>l.id)),right=items.filter(p=>p.firstId===letter.id),fresh=right.filter(p=>p.id!==last.get(letter.id)&&!recent.has(key(p))),first=shuffle(fresh.length?fresh:right)[0];last.set(letter.id,first.id);
  count=Math.max(3,Math.min(4,count||3));const places=[first],used=new Set([key(first)]);
  const add=p=>{if(used.has(key(p)))return;places.push(p);used.add(key(p))};
  if(round%3===2&&right.length>1){const other=shuffle(right.filter(p=>p.id!==first.id))[0];if(other)add(other)}
  const preferFresh=pool=>shuffle(pool).sort((a,b)=>Number(recent.has(key(a)))-Number(recent.has(key(b))));
  const distractors=preferFresh(items.filter(p=>p.firstId!==letter.id&&allowed.has(p.firstId))).concat(preferFresh(items.filter(p=>p.firstId!==letter.id&&!allowed.has(p.firstId))));
  for(const p of distractors){if(places.length>=count)break;add(p)}
  recent=new Set(places.map(key));return{places:shuffle(places),preview:first,guided:false,variant:Math.random()*8|0}
 }
 function picture(p,{sign=true,letter='',color='#20b486',signSize=27,letterSize=40,french=false,frenchSize=18}={}){const x=p.slot%4*320,y=(p.slot/4|0)*320,id='place-clip-'+(++serial);
  return `<svg class="place-picture" width="190" height="${french?270:236}" viewBox="0 -36 200 ${french?284:250}" aria-hidden="true"><defs><pattern id="${id}" patternUnits="userSpaceOnUse" x="0" y="4" width="200" height="194" viewBox="${x+4} ${y+4} 312 312" preserveAspectRatio="xMidYMid meet"><image href="${esc(p.atlas)}" width="1280" height="1280"/></pattern></defs><rect x="0" y="4" width="200" height="194" fill="url(#${id})"/>${sign?`<g class="place-sign"><rect x="10" y="-30" width="180" height="43" rx="10" fill="#fff0c8" stroke="#9c6834" stroke-width="3"/><text x="100" y="0" text-anchor="middle" class="ar" direction="rtl" font-size="${signSize}" font-weight="800" fill="#2a1f3d">${esc(p.sign)}</text></g>`:''}${letter?`<circle cx="100" cy="183" r="26" fill="${color}" stroke="#fff6e4" stroke-width="4"/><text x="100" y="195" text-anchor="middle" class="ar house-letter" font-size="${letterSize}" font-weight="800" fill="#fff">${esc(letter)}</text>`:''}${french?`<foreignObject class="place-french" x="2" y="212" width="196" height="36"><div xmlns="http://www.w3.org/1999/xhtml" lang="fr" style="font-size:${frenchSize}px">${esc(p.signFr||p.francais)}</div></foreignObject>`:''}</svg>`
 }
 function road(start,end,letter,variant=0,bounds=null){
  const [sx,sy]=start,[ex,ey]=end,dx=ex-sx,dy=ey-sy,length=Math.hypot(dx,dy),nx=-dy/length,ny=dx/length,A=Math.min(58,Math.max(28,length*.14))*(variant%2?-1:1);
  const group='بتثني'.includes(letter)?'bowl':'سشصض'.includes(letter)?'teeth':'فوقهم'.includes(letter)?'loop':'جحخعغ'.includes(letter)?'hook':'stem';
  const motifs={bowl:[[0,0],[.2,.25],[.38,1],[.62,1],[.82,.25],[1,0]],teeth:[[0,0],[.23,0],[.31,.8],[.4,0],[.49,.8],[.58,0],[.67,.8],[.78,0],[1,0]],loop:[[0,0],[.3,0],[.45,-1],[.62,-.6],[.6,.7],[.43,.85],[.36,0],[.78,0],[1,0]],hook:[[0,0],[.23,0],[.38,-.6],[.58,-.8],[.7,.7],[.82,.5],[1,0]],stem:[[0,0],[.24,1],[.53,-.85],[.8,.9],[1,0]]};
  const points=motifs[group].map(([t,o],i,all)=>{let x=sx+dx*t+nx*A*o,y=sy+dy*t+ny*A*o;if(bounds&&i&&i<all.length-1){x=Math.max(bounds[0],Math.min(bounds[2],x));y=Math.max(bounds[1],Math.min(bounds[3],y))}return[x,y]});let d=`M${sx} ${sy}`;
  for(let i=0;i<points.length-1;i++){const a=points[Math.max(0,i-1)],b=points[i],c=points[i+1],e=points[Math.min(points.length-1,i+2)];d+=` C${b[0]+(c[0]-a[0])/6} ${b[1]+(c[1]-a[1])/6},${c[0]-(e[0]-b[0])/6} ${c[1]-(e[1]-b[1])/6},${c[0]} ${c[1]}`}
  return d
 }
 function journey(value){
  const point=a=>Array.isArray(a)&&a.length===2&&a.every(Number.isFinite);
  if(!value||!point(value.point))return{point:[0,0],camera:null,legs:[],steps:0,last:null,facing:1};
  return{point:[...value.point],facing:value.facing===-1?-1:1,camera:point(value.camera)?[...value.camera]:null,steps:Number.isSafeInteger(value.steps)&&value.steps>=0?value.steps:0,last:items.some(p=>p.id===value.last)?value.last:null,legs:(Array.isArray(value.legs)?value.legs:[]).filter(l=>point(l.from)&&point(l.to)&&typeof l.d==='string'&&/^M[-+\d.eE ,C]+$/.test(l.d)).slice(-12)}
 }
 function stage(travel,width,height,letters,variant,landscape,layout='letters'){
  const W=landscape?1100:520,H=W*height/width,n=letters.length,minSize=96*W/(190*width);
  let size,points;
  if(landscape){
   size=Math.min(1,Math.max(minSize,(H-110)/270));const y=12+250*size;
   points=(n===3?[180,550,920]:[150,410,690,950]).slice(0,n).map((x,k)=>[x,y+(n===3&&k===1?0:10)]);
  }else{
   size=Math.min(1,n===3?(H<720?.86:1):Math.max(minSize,(H-160)/500));const bh=270*size,top=bh+12;
   const side=n===3?(H<720?Math.max(top+110,H*.59):Math.max(2*bh+28,H*.59)):top+bh+22;
   points=n===3?[[H<720?90:100,side],[H<720?430:420,side],[260,top]]:[[100,side],[420,side],[140,top],[380,top]];
  }
  if(layout==='needs'){
   size=Math.max(minSize,Math.min(1,landscape?(H-110)/270:.82));const bh=270*size;
   points=landscape?[180,550,920].map((x,k)=>[x,12+250*size+(k===1?0:16)]):[86,260,434].map((x,k)=>[x,bh+10+(k===1?0:28)]);
  }
  const bw=190*size,bh=270*size,start=[W/2,H-26],lastY=Math.max(...points.map(p=>p[1])),forkY=Math.min(start[1]-30,Math.max(lastY+(landscape?24:44),start[1]-Math.max(45,H*.2))),forkLocal=[W/2+[-12,-5,7,14][variant%4],Math.max(lastY+18,Math.min(start[1]-24,forkY+(variant<4?-7:7)))];
  const camera=[travel.point[0]-start[0],travel.point[1]-start[1]],destinations=points.map(([x,y])=>({x:x+camera[0],y:y+camera[1],bx:x+camera[0]-bw/2,by:y+camera[1]-bh+20*size,bw,bh})),fork=[forkLocal[0]+camera[0],forkLocal[1]+camera[1]],stem=trunk(travel.point,fork,variant);
  const branches=destinations.map((p,k)=>branch(travel.point,fork,[p.x,p.y],letters[k],variant,k,[camera[0]+18,camera[1]+18,camera[0]+W-18,fork[1]-4]));
  return{W,H,size,actorScale:landscape&&layout!=='needs'?.72:1,camera,from:travel.camera||camera,start:[...travel.point],fork,destinations,signSize:Math.max(27,18*W/(width*size)),letterSize:Math.max(40,28*W/(width*size)),frenchSize:Math.max(18,14*W/(width*size)),stem,branches,roadPieces:[stem,...branches],paths:branches.map(d=>stem+d.slice(d.indexOf(' C')))}
 }
 function surface(stage,style='natural'){
  const stroke=(cls,width)=>stage.roadPieces.map(d=>`<path class="${cls}" d="${d}" fill="none" stroke-width="${width}" stroke-linecap="round" stroke-linejoin="round"/>`).join('');
  if(style!=='paved')return `<g class="city-road-surface natural" aria-hidden="true" pointer-events="none">${stroke('city-sand-edge',26)+stroke('city-sand-mid',23)+stroke('city-sand',19)}</g>`;
  let tiles='';for(const d of stage.roadPieces){const path=document.createElementNS('http://www.w3.org/2000/svg','path');path.setAttribute('d',d);const length=path.getTotalLength();for(let at=10;at<length;at+=20){const a=path.getPointAtLength(at);if(Math.hypot(a.x-stage.fork[0],a.y-stage.fork[1])<24)continue;const b=path.getPointAtLength(Math.min(length,at+1)),angle=Math.atan2(b.y-a.y,b.x-a.x)*180/Math.PI;tiles+=`<rect class="city-paver ${at%40<20?'light':'warm'}" x="-8" y="-12" width="16" height="24" rx="5" stroke-width="1.4" transform="translate(${a.x} ${a.y}) rotate(${angle})"/>`}}
  return `<g class="city-road-surface paved" aria-hidden="true" pointer-events="none">${stroke('city-paving-edge',31)+stroke('city-paving-bed',27)}${tiles}<ellipse class="city-paver light city-paver-junction" cx="${stage.fork[0]}" cy="${stage.fork[1]}" rx="16" ry="15" stroke-width="1.4"/></g>`
 }
 function trunk(start,end,variant){const [x,y]=start,[ex,ey]=end,dy=y-ey,bend=(variant%2?-1:1)*Math.min(18,dy*.2);return`M${x} ${y} C${x+bend} ${y-dy*.32},${ex-bend} ${ey+dy*.3},${ex} ${ey}`}
 function branch(start,fork,end,letter,variant,index,bounds){
  const [x,y]=fork,[ex,ey]=end,dx=ex-x,dy=ey-y,L=Math.hypot(dx,dy),ux=dx/L,uy=dy/L;
  const rise=start[1]-y,bend=(variant%2?-1:1)*Math.min(18,rise*.2),norm=Math.hypot(bend,rise*.3),tx=bend/norm,ty=-rise*.3/norm;
  const sway=Math.min(30,L*.09)*(.6+(letter.codePointAt(0)%5)*.1)*((variant+index)%2?-1:1),mx=Math.max(bounds[0],Math.min(bounds[2],x+dx*.52-uy*sway)),my=Math.max(bounds[1],Math.min(bounds[3],y+dy*.52+ux*sway));
  const takeoff=Math.min(28,L*.18),middle=L*.15,arrival=Math.min(28,L*.16,Math.max(6,(y-ey)*.6));
  return`M${x} ${y} C${x+tx*takeoff} ${y+ty*takeoff},${mx-ux*middle} ${my-uy*middle},${mx} ${my} C${mx+ux*middle} ${my+uy*middle},${ex} ${ey+arrival},${ex} ${ey}`
 }
 function walkFrames(path,back=false,facing=1){
  const length=path.getTotalLength(),points=Array.from({length:41},(_,i)=>path.getPointAtLength(length*(back?1-i/40:i/40))),positions=[],turns=[];let direction=facing===-1?-1:1;
  points.forEach((p,i)=>{const before=points[Math.max(0,i-1)],after=points[Math.min(40,i+1)],dx=after.x-before.x;if(Math.abs(dx)>.8)direction=dx<0?-1:1;positions.push({transform:`translate(${p.x}px,${p.y}px)`,offset:i/40});turns.push({transform:`scaleX(${direction})`,offset:i/40,easing:'steps(1,end)'})});
  return{positions,turns,facing:direction}
 }
 function sprite(art,x,y,w,h,cls=''){
  const id='city-decor-'+(++serial),grid=art.grid||4,cell=1280/grid,ax=art.slot%grid*cell,ay=(art.slot/grid|0)*cell;
  return `<g class="city-sprite ${cls}" aria-hidden="true"><defs><pattern id="${id}" patternUnits="userSpaceOnUse" x="${x}" y="${y}" width="${w}" height="${h}" viewBox="${ax+20} ${ay+20} ${cell-40} ${cell-40}" preserveAspectRatio="xMidYMid meet"><image href="${esc(art.atlas)}" width="1280" height="1280"/></pattern></defs><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="url(#${id})"/></g>`
 }
 function backdrop({W,H},steps,last,skyId='city-sky'){
  const coast=['beach','port','yacht'].includes(last),theme=coast?'coast':steps%6<3?'garden':'town',h=H*.18;
  return `<g class="city-landscape ${theme}" aria-hidden="true"><defs><linearGradient id="${skyId}" x2="0" y2="1"><stop stop-color="var(--city-sky-top,#bde8ff)"/><stop offset="1" stop-color="var(--city-sky-bottom,#edfbff)"/></linearGradient></defs><rect width="${W}" height="${H}" fill="url(#${skyId})"/><circle cx="${W*.84}" cy="${h*.42}" r="${Math.min(22,H*.06)}" fill="#ffe4a0" opacity=".85"/><path class="city-hill far" d="M0 ${h+22} Q${W*.23} ${h-45} ${W*.5} ${h+12} T${W} ${h+5} V${H} H0Z"/><path class="city-hill near" d="M0 ${h+48} Q${W*.35} ${h-15} ${W*.65} ${h+48} T${W} ${h+34} V${H} H0Z"/>`+
   (theme==='coast'?`<path class="city-water" d="M0 ${h+30} Q${W*.17} ${h+65} ${W*.3} ${h+27} V${H} H0Z"/>`:'')+
   `<g class="city-cloud"><path d="M${W*.14} 28q-12-3-10-12 2-10 15-8 8-16 22-6 13-5 19 7 18 0 15 12-1 8-15 7Z" fill="#fff" opacity=".8"/></g><g class="city-cloud second" transform="translate(${W*.47} 8) scale(.7)"><path d="M30 30Q10 32 10 20q0-12 15-12 7-16 21-6 12-3 17 8 16-1 16 11 0 9-18 9Z" fill="#fff" opacity=".7"/></g><path class="city-birds" d="M${W*.64} 26q7-7 14 0 7-7 14 0m18 9q5-5 10 0 5-5 10 0" fill="none" stroke="#637c99" stroke-width="2.5" stroke-linecap="round" opacity=".55"/></g>`
 }
 function scenery(stage,step,last){
  if(!data.scenery)return'';const {W,H,camera,destinations}=stage,decor=data.scenery,out=[],boxes=destinations.map(p=>[p.bx-camera[0]-18,p.by-camera[1]-18,p.bx-camera[0]+p.bw+18,p.by-camera[1]+p.bh+18]);boxes.push([stage.start[0]-camera[0]-60,stage.start[1]-camera[1]-115,stage.start[0]-camera[0]+60,stage.start[1]-camera[1]+25]);
  const coast=['beach','port','yacht'].includes(last),free=(x,y,w,h)=>{
   if(x<10||y<10||x+w>W-10||y+h>H-10||(coast&&x<W*.31)||boxes.some(b=>x<b[2]&&x+w>b[0]&&y<b[3]&&y+h>b[1]))return false;
   const px=x+w/2,py=y+h*.75,root=[stage.start[0]-camera[0],stage.start[1]-camera[1]],fork=stage.fork?[stage.fork[0]-camera[0],stage.fork[1]-camera[1]]:root;
   const segments=[[root,fork],...destinations.map(p=>[fork,[p.x-camera[0],p.y-camera[1]]])];
   return segments.every(([a,b])=>{const dx=b[0]-a[0],dy=b[1]-a[1],den=dx*dx+dy*dy,t=den?Math.max(0,Math.min(1,((px-a[0])*dx+(py-a[1])*dy)/den)):0;return Math.hypot(px-a[0]-dx*t,py-a[1]-dy*t)>w/2+44})
  };
  const candidates=[[.04,.35],[.88,.34],[.02,.69],[.85,.71],[.43,.52],[.62,.16]],scale=Math.min(1,W/520),tw=68*scale,th=86*scale;
  let trees=0,flowers=0;
  for(let i=0;i<candidates.length;i++){const [nx,ny]=candidates[(i+step)%candidates.length],x=nx*W,y=ny*H;if(trees<3&&free(x,y,tw,th)){out.push(sprite(decor.tree,x+camera[0],y+camera[1],tw,th));trees++}}
  for(const [nx,ny] of [[.28,.56],[.65,.53],[.04,.85],[.91,.88],[.53,.35],[.78,.38]]){const x=nx*W,y=ny*H;if(flowers<4&&free(x,y,26,34)){out.push(sprite(decor.flower,x+camera[0],y+camera[1],26,34));flowers++}}
  for(const bench of [[W*.16,H*.54],[W*.7,H*.52],[W*.43,H*.72]])if(free(...bench,72,58)){out.push(sprite(decor.bench,bench[0]+camera[0],bench[1]+camera[1],72,58));break}
  for(const [nx,ny] of [[.92,.42],[.42,.3],[.03,.5]]){const x=nx*W,y=ny*H;if(free(x,y,34,78)){out.push(sprite(decor.lamp,x+camera[0],y+camera[1],34,78));break}}
  return `<g class="city-scenery" aria-hidden="true" pointer-events="none">${out.join('')}</g>`
 }
 return{items,warm,word,mission,picture,road,journey,stage,surface,walkFrames,backdrop,scenery};
}};
