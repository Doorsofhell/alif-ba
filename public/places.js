/* One destination bank, sign renderer and letter-inspired path for place activities. */
window.AlifPlaces={create({data,esc}){
 const items=data.items,last=new Map();let serial=0;
 const shuffle=a=>{const out=[...a];for(let i=out.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[out[i],out[j]]=[out[j],out[i]]}return out};
 const key=p=>p.atlas+':'+p.slot;
 function word(p){return{...p,placeId:p.id}}
 function mission(letter,pool,count,round,difficulty){
  const allowed=new Set(pool.map(l=>l.id)),right=items.filter(p=>p.firstId===letter.id),fresh=right.filter(p=>p.id!==last.get(letter.id)),first=shuffle(fresh.length?fresh:right)[0];last.set(letter.id,first.id);
  const guided=difficulty<3&&round%4===3,places=[first],used=new Set([key(first)]);
  const add=p=>{if(used.has(key(p)))return;places.push(p);used.add(key(p))};
  if(!guided){if(round%3===2&&right.length>1){const other=shuffle(right.filter(p=>p.id!==first.id))[0];if(other)add(other)}for(const p of shuffle(items.filter(p=>p.firstId!==letter.id&&allowed.has(p.firstId)))){if(places.length>=count)break;add(p)}}
  return{places:shuffle(places),preview:first,guided:places.length===1,variant:Math.random()*8|0}
 }
 function picture(p,{sign=true,letter='',color='#20b486',signSize=27}={}){const x=p.slot%4*320,y=(p.slot/4|0)*320,id='place-clip-'+(++serial);
  return `<svg class="place-picture" width="190" height="236" viewBox="0 -36 200 250" aria-hidden="true"><defs><pattern id="${id}" patternUnits="userSpaceOnUse" x="0" y="4" width="200" height="194" viewBox="${x+4} ${y+4} 312 312" preserveAspectRatio="xMidYMid meet"><image href="${esc(p.atlas)}" width="1280" height="1280"/></pattern></defs><rect x="0" y="4" width="200" height="194" fill="url(#${id})"/>${sign?`<g class="place-sign"><rect x="10" y="-30" width="180" height="43" rx="10" fill="#fff0c8" stroke="#9c6834" stroke-width="3"/><text x="100" y="0" text-anchor="middle" class="ar" direction="rtl" font-size="${signSize}" font-weight="800" fill="#2a1f3d">${esc(p.sign)}</text></g>`:''}${letter?`<circle cx="100" cy="183" r="26" fill="${color}" stroke="#fff6e4" stroke-width="4"/><text x="100" y="195" text-anchor="middle" class="ar house-letter" font-size="40" font-weight="800" fill="#fff">${esc(letter)}</text>`:''}</svg>`
 }
 function road(start,end,letter,variant=0){
  const [sx,sy]=start,[ex,ey]=end,dx=ex-sx,dy=ey-sy,length=Math.hypot(dx,dy),nx=-dy/length,ny=dx/length,A=Math.min(40,length*.08)*(variant%2?-1:1);
  const group='بتثني'.includes(letter)?'bowl':'سشصض'.includes(letter)?'teeth':'فوقهم'.includes(letter)?'loop':'جحخعغ'.includes(letter)?'hook':'stem';
  const motifs={bowl:[[0,0],[.2,.25],[.38,1],[.62,1],[.82,.25],[1,0]],teeth:[[0,0],[.23,0],[.31,.8],[.4,0],[.49,.8],[.58,0],[.67,.8],[.78,0],[1,0]],loop:[[0,0],[.3,0],[.45,-1],[.62,-.6],[.6,.7],[.43,.85],[.36,0],[.78,0],[1,0]],hook:[[0,0],[.23,0],[.38,-.6],[.58,-.8],[.7,.7],[.82,.5],[1,0]],stem:[[0,0],[.25,0],[.62,variant%3?.18:-.18],[.85,0],[1,0]]};
  const points=motifs[group].map(([t,o])=>[sx+dx*t+nx*A*o,sy+dy*t+ny*A*o]);let d=`M${sx} ${sy}`;
  for(let i=0;i<points.length-1;i++){const a=points[Math.max(0,i-1)],b=points[i],c=points[i+1],e=points[Math.min(points.length-1,i+2)];d+=` C${b[0]+(c[0]-a[0])/6} ${b[1]+(c[1]-a[1])/6},${c[0]-(e[0]-b[0])/6} ${c[1]-(e[1]-b[1])/6},${c[0]} ${c[1]}`}
  return d
 }
 function journey(value){
  const point=a=>Array.isArray(a)&&a.length===2&&a.every(Number.isFinite);
  if(!value||!point(value.point))return{point:[0,0],camera:null,legs:[],steps:0,last:null};
  return{point:[...value.point],camera:point(value.camera)?[...value.camera]:null,steps:Number.isSafeInteger(value.steps)&&value.steps>=0?value.steps:0,last:items.some(p=>p.id===value.last)?value.last:null,legs:(Array.isArray(value.legs)?value.legs:[]).filter(l=>point(l.from)&&point(l.to)&&typeof l.d==='string'&&/^M[-+\d.eE ,C]+$/.test(l.d)).slice(-12)}
 }
 function stage(travel,width,height,letters,variant,landscape){
  const W=landscape?1100:520,H=W*height/width,size=Math.min(1,Math.max(.5,landscape?(H-28)/236:(H-54)/507)),bw=190*size,bh=236*size;
  const start=landscape?[60,H-15]:[260,H-14],n=letters.length;let points;
  if(landscape){const y=14+bh-20*size;points=(n===1?[650]:n===2?[380,780]:n===3?[260,590,920]:[250,490,730,970]).map(x=>[x,y])}
  else{const top=bh+12,bottom=H-40;points=n===1?[[260,Math.max(top,H*.42)]]:n===2?[[140,Math.max(top,H*.45)],[380,Math.max(top,H*.45)]]:n===3?[[100,bottom],[420,bottom],[260,top]]:[[100,bottom],[420,bottom],[140,top],[380,top]]}
  const camera=[travel.point[0]-start[0],travel.point[1]-start[1]],destinations=points.map(([x,y])=>({x:x+camera[0],y:y+camera[1],bx:x+camera[0]-bw/2,by:y+camera[1]-bh+20*size,bw,bh}));
  return{W,H,size,camera,from:travel.camera||camera,start:[...travel.point],destinations,signSize:Math.max(27,18*W/(width*size)),paths:destinations.map((p,k)=>road(travel.point,[p.x,p.y],letters[k],variant+k))}
 }
 return{items,word,mission,picture,road,journey,stage};
}};
