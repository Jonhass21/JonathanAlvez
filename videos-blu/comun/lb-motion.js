/* Lumen Blu · motor de reels "línea Reels 1" (v3, 18/12/2026)
   Grilla fija para que NADA se encime:
     rótulo + título ..... y 250-560   (zona A, solo texto)
     escenario ........... y 580-1380  (zona B, una imagen protagonista por escena; recortada a su zona)
     fuente .............. y 1392-1452 (zona C, texto chico)
     subtítulo ........... y 1478-1640 (zona D, palabra por palabra)
     Blu acompañante ..... esquina inferior derecha del escenario (las escenas dejan ese rincón libre)
   Todo es función pura de t: render(t) puede llamarse en cualquier orden (render en paralelo). */
const LB=(()=>{
const NS='http://www.w3.org/2000/svg';
const NI='#031236',AF='#2f5bff',CE='#1fdcff',CH='#b8f3ff',LV='#e6edff';
const C={coral:'#ff5a5f',menta:'#1fbf7a',amarillo:'#ffc83d',naranja:'#ff8a3d',violeta:'#8a5cff',crema:'#f5efe0',gris:'#dfe7f7',rojo:'#e23d3d',verde:'#17a167',dorado:'#f2b632'};
const clamp=(x,a=0,c=1)=>Math.min(c,Math.max(a,x)),P=(t,a,c)=>clamp((t-a)/(c-a)),lerp=(a,c,x)=>a+(c-a)*x;
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const eob=(x,c=1.4)=>{const y=x-1;return 1+(c+1)*y*y*y+c*y*y};
const spring=(x,f=3.2,d=5)=>x<=0?0:x>=1.6?1:1-Math.exp(-d*x)*Math.cos(f*Math.PI*x); // rebote amortiguado
const $=id=>document.getElementById(id);
function el(tag,at,parent,html){const e=document.createElementNS(NS,tag);for(const k in at)e.setAttribute(k,at[k]);if(html!==undefined)e.innerHTML=html;if(parent)parent.appendChild(e);return e}
const G=(p,at)=>el('g',at||{},p);
const hx=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16));
const mix=(a,b,k)=>{const A=hx(a),B=hx(b);return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('')};
const lt=(c,k)=>mix(c,'#ffffff',k),dk=(c,k)=>mix(c,'#000000',k);
let GID=0,DEFS=null;
function grad(type,stops,at){const id='g'+(GID++);const g=el(type,Object.assign({id},at||{}),DEFS);g.innerHTML=stops.map(([o,c,op])=>`<stop offset="${o}" stop-color="${c}"${op!==undefined?` stop-opacity="${op}"`:''}/>`).join('');return `url(#${id})`}
const V=(...c)=>grad('linearGradient',c.map((x,i)=>[i/(c.length-1),x]),{x1:0,y1:0,x2:0,y2:1});      // vertical
const H=(...c)=>grad('linearGradient',c.map((x,i)=>[i/(c.length-1),x]),{x1:0,y1:0,x2:1,y2:0});      // horizontal
const D=(...c)=>grad('linearGradient',c.map((x,i)=>[i/(c.length-1),x]),{x1:0,y1:0,x2:1,y2:1});      // diagonal
const R=(c1,c2,c3,cx=.35,cy=.3,r=.75)=>grad('radialGradient',[[0,c1],[.55,c2],[1,c3]],{cx,cy,r});
function filt(id,inner){if(!DEFS.querySelector('#'+id))el('filter',{id,x:'-60%',y:'-60%',width:'220%',height:'220%'},DEFS,inner);return `url(#${id})`}
const shadow=(p,cx,cy,rx,ry,op=.22)=>el('ellipse',{cx,cy,rx,ry,fill:NI,opacity:op,filter:filt('sb18','<feGaussianBlur stdDeviation="18"/>')},p);
const soft=(p,at)=>el(at.tag||'rect',Object.assign({filter:filt('sb10','<feGaussianBlur stdDeviation="10"/>')},at),p);
const txt=(p,x,y,s,at)=>el('text',Object.assign({x,y,'text-anchor':'middle','font-family':'Sora','font-weight':800,fill:NI},at||{}),p,s);
const mtxt=(p,x,y,s,at)=>el('text',Object.assign({x,y,'text-anchor':'middle','font-family':'Mont','font-weight':600,fill:NI},at||{}),p,s);
const tr=(e,s)=>e.setAttribute('transform',s);
const op=(e,v)=>e.setAttribute('opacity',v);

/* ---------- Blu (fantasmita): azul y feliz, o gris y triste ---------- */
const GPATH='M20,100 C20,56 56,20 100,20 C144,20 180,56 180,100 L180,196 C180,214 166,224 148,216 C126,206 112,190 90,196 C70,202 52,222 34,214 C24,210 20,204 20,196 Z';
function ghost(p,mood){const g=G(p),happy=mood!=='sad';const id='gc'+(GID++);el('clipPath',{id},DEFS,`<path d="${GPATH}"/>`);
 const body=happy?grad('linearGradient',[[0,CH],[.35,CE],[.7,'#2a74ff'],[1,AF]],{x1:.1,y1:0,x2:.9,y2:1}):grad('linearGradient',[[0,'#f2f5fa'],[.5,'#c9d1de'],[1,'#9aa5b8']],{x1:.1,y1:0,x2:.9,y2:1});
 const halo=happy?grad('radialGradient',[[0,CE,.5],[.5,'#2a74ff',.18],[1,AF,0]],{cx:.5,cy:.5,r:.5}):grad('radialGradient',[[0,'#b7c0cf',.35],[1,'#b7c0cf',0]],{cx:.5,cy:.5,r:.5});
 const hh=el('ellipse',{cx:100,cy:125,rx:175,ry:175,fill:halo},g);
 el('path',{d:GPATH,fill:happy?CE:'#aab4c4',opacity:.55,filter:filt('sb14','<feGaussianBlur stdDeviation="14"/>')},g);
 el('path',{d:GPATH,fill:body},g);
 el('ellipse',{cx:70,cy:60,rx:85,ry:70,fill:grad('radialGradient',[[0,'#fff',.85],[1,'#fff',0]],{cx:.3,cy:.22,r:.55}),'clip-path':`url(#${id})`},g);
 const eyes=G(g);el('circle',{cx:72,cy:96,r:10,fill:NI},eyes);el('circle',{cx:128,cy:96,r:10,fill:NI},eyes);
 if(happy)el('path',{d:'M82,122 Q100,140 118,122',fill:'none',stroke:NI,'stroke-width':7,'stroke-linecap':'round'},g);
 else{el('path',{d:'M84,134 Q100,122 116,134',fill:'none',stroke:NI,'stroke-width':7,'stroke-linecap':'round'},g);el('path',{d:'M58,80 L84,86 M142,80 L116,86',stroke:NI,'stroke-width':6,'stroke-linecap':'round'},g)}
 return {g,eyes,hh}}

/* ---------- configuración y DOM ---------- */
let CFG,WT,heads=[],subs=[],layers=[],srcs=[],bluSad,bluHappy;
const STAGE_Y=580,STAGE_H=800;
function css(){const s=document.createElement('style');s.textContent=`
@font-face{font-family:Sora;font-weight:800;src:url(../comun/fonts/sora-latin-800-normal.woff2)}
@font-face{font-family:Mont;font-weight:300;src:url(../comun/fonts/montserrat-latin-300-normal.woff2)}
@font-face{font-family:Mont;font-weight:500;src:url(../comun/fonts/montserrat-latin-500-normal.woff2)}
@font-face{font-family:Mont;font-weight:600;src:url(../comun/fonts/montserrat-latin-600-normal.woff2)}
html,body{margin:0;background:#fff}
#st{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:Mont,sans-serif;color:${NI}}
.a{position:absolute}
.halo{left:-420px;top:180px;width:1920px;height:1920px;border-radius:50%;background:radial-gradient(circle,${LV} 0%,rgba(230,237,255,.6) 38%,rgba(230,237,255,0) 70%)}
#stage{left:0;top:${STAGE_Y}px;width:1080px;height:${STAGE_H}px;overflow:hidden;-webkit-mask-image:linear-gradient(#0000 0,#000 34px,#000 calc(100% - 34px),#0000 100%)}
.layer{left:0;top:0;width:1080px;height:${STAGE_H}px;transform-origin:540px 420px;will-change:transform,filter,opacity}
#rotw{left:0;top:262px;width:1080px;height:40px}
.rot{left:0;top:0;width:1080px;text-align:center;font:600 28px Mont;letter-spacing:.34em;padding-left:.34em;color:${AF};white-space:nowrap}
#headw{left:40px;top:312px;width:1000px;height:250px}
.hd{left:0;top:0;width:1000px}
.ln{overflow:hidden;height:1.2em;text-align:center;font-family:Sora;font-weight:800;text-transform:uppercase;letter-spacing:-.015em;line-height:1.2;white-space:nowrap}
.ln>span{display:inline-block;will-change:transform}
.k{color:${AF}}
#srcw{left:90px;top:1394px;width:900px}
.src{left:0;top:0;width:900px;max-height:68px;overflow:hidden;text-align:center;font:500 25px/1.35 Mont;color:#66758c;letter-spacing:.01em}
#subw{left:60px;top:1480px;width:960px}
.sc{left:0;top:0;width:960px;text-align:center;font-family:Sora;font-weight:800;font-size:60px;line-height:1.18;color:${NI}}
.w{display:inline-block;margin:0 8px;will-change:transform,opacity}
#blu{left:880px;top:1206px;width:170px;height:190px;z-index:30}
#wipe{left:0;top:0;width:1080px;height:1920px;z-index:60;display:none}
#end{left:0;top:0;width:1080px;height:1920px;display:none;background:#fff;z-index:50}
`;document.head.appendChild(s)}
function build(cfg){CFG=cfg;WT=cfg.RAW.map(r=>r+cfg.VO);css();
 const st=$('st');st.innerHTML=`<svg width="0" height="0" style="position:absolute"><defs id="defs"></defs></svg>
 <div class="a halo"></div><div class="a" id="stage"></div><div class="a" id="rotw"></div><div class="a" id="headw"></div>
 <div class="a" id="srcw"></div><div class="a" id="subw"></div>
 <svg class="a" id="blu" viewBox="-40 -30 280 290"></svg>
 <div class="a" id="end"><div class="a halo" style="top:120px"></div><svg class="a" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920"><g id="endG"></g></svg>
  <div class="a" id="endT" style="left:0;top:972px;width:1080px;text-align:center;font:800 132px Sora;letter-spacing:-.02em">Lumen Blu</div>
  <div class="a" id="endS" style="left:0;top:1146px;width:1080px;text-align:center;font:300 40px Mont;letter-spacing:.34em;padding-left:.34em;white-space:nowrap">AGENCIA CREATIVA CON IA</div>
  <div class="a" id="endH" style="left:0;top:1222px;width:1080px;text-align:center;font:800 66px Sora;letter-spacing:-.02em;color:${AF}">Hagamos brillar tu marca.</div>
  <div class="a" id="endU" style="left:0;top:1346px;width:1080px;text-align:center;font:300 38px Mont;letter-spacing:.14em">@lumenblu_agencia</div></div>
 <svg class="a" id="wipe" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>`;
 DEFS=$('defs');
 // cortina de marca (degradé celeste-azul con borde curvo)
 const wp=$('wipe'),wg=grad('linearGradient',[[0,CH],[.4,CE],[1,AF]],{x1:0,y1:0,x2:0,y2:1});
 el('path',{id:'wpath',d:'',fill:wg},wp);
 // título por bloques (cada línea con máscara)
 cfg.HEADS.forEach(h=>{const d=document.createElement('div');d.className='a hd';d.style.display='none';
  h.lines.forEach((l,i)=>{const ln=document.createElement('div');ln.className='ln'+((h.key||[h.lines.length-1]).includes(i)?' k':'');ln.innerHTML=`<span>${l}</span>`;d.appendChild(ln)});
  $('headw').appendChild(d);const r=document.createElement('div');r.className='a rot';r.style.display='none';r.textContent=h.rot||'';$('rotw').appendChild(r);heads.push({h,d,r})});
 // fuentes
 (cfg.SOURCES||[]).forEach(s=>{const d=document.createElement('div');d.className='a src';d.style.display='none';d.innerHTML=s.text;$('srcw').appendChild(d);srcs.push({s,d})});
 // subtítulos por frase
 cfg.CHK.forEach((c,k)=>{const d=document.createElement('div');d.className='a sc';d.style.display='none';const ws=[];
  for(let i=c[0];i<=c[1];i++){const s=document.createElement('span');s.className='w'+((c[2]===i||(c[3]&&c[3].includes(i)))?' k':'');s.textContent=cfg.WORDS[i];d.appendChild(s);ws.push({s,i})}
  $('subw').appendChild(d);subs.push({c,d,ws})});
 // escenas
 cfg.SCENES.forEach(sc=>{const d=document.createElement('div');d.className='a layer';
  const svg=el('svg',{width:1080,height:STAGE_H,viewBox:`0 0 1080 ${STAGE_H}`},null);d.appendChild(svg);$('stage').appendChild(d);
  layers.push({sc,d,o:sc.build(G(svg))});d.style.display='none'});
 // Blu
 bluSad=ghost($('blu'),'sad');bluHappy=ghost($('blu'),'happy');
 const eg=ghost($('endG'),'happy');eg.g.id='endGhost';
}
function fitHeads(){heads.forEach(({d})=>{d.style.display='block';d.style.fontSize='88px';let w=0;d.querySelectorAll('.ln>span').forEach(s=>w=Math.max(w,s.offsetWidth));const fs=Math.min(88,Math.floor(88*960/Math.max(1,w)));d.style.fontSize=fs+'px';d.style.display='none'})}

/* ---------- render ---------- */
function headAt(t){heads.forEach(({h,d,r})=>{const first=h.t0<=0.01,last=h.t1>=CFG.T_END-0.01;const on=t>=h.t0&&t<h.t1;d.style.display=on?'block':'none';r.style.display=on&&h.rot?'block':'none';if(!on)return;
  // sin superposición: el título viejo sale ANTES de que entre el nuevo
  const out=last?0:P(t,h.t1-0.2,h.t1),ti=first?h.t0:h.t0+0.04;
  d.querySelectorAll('.ln>span').forEach((s,i)=>{const k=eo(P(t,ti+i*0.07,ti+0.45+i*0.07));const o=ei(out);s.style.transform=`translateY(${(1-k)*110-o*110}%)`});
  r.style.opacity=clamp(P(t,h.t0,h.t0+0.3)-out);r.style.transform=`translateY(${(1-eo(P(t,h.t0,h.t0+.4)))*14}px)`})}
function subAt(t){const T_END=CFG.T_END;let k=-1;subs.forEach((s,i)=>{if(t>=WT[s.c[0]]-0.06)k=i});
 subs.forEach((s,i)=>{const on=i===k&&t<T_END;s.d.style.display=on?'block':'none';if(!on)return;
  s.ws.forEach(({s:sp,i:wi})=>{const a=P(t,WT[wi]-0.05,WT[wi]+0.09);sp.style.opacity=a;sp.style.transform=`translateY(${(1-eo(a))*16}px)`})})}
function srcAt(t){srcs.forEach(({s,d})=>{const on=t>=s.t0&&t<s.t1;d.style.display=on?'block':'none';if(on)d.style.opacity=Math.min(P(t,s.t0,s.t0+.35),1-P(t,s.t1-.25,s.t1))})}
function layersAt(t){layers.forEach(({sc,d,o})=>{const t0=sc.t0,t1=sc.t1,vis=t>=t0-0.06&&t<t1+0.14;d.style.display=vis?'block':'none';if(!vis)return;
  const inK=sc.noIn?1:eo(P(t,t0-0.06,t0+0.5)),inO=sc.noIn?1:P(t,t0-0.06,t0+0.22),outK=sc.noOut?0:P(t,t1-0.16,t1+0.14);
  const cam=sc.cam?sc.cam(t):{s:1,x:0,y:0};const s=(cam.s||1)*lerp(.93,1,inK)*(1+0.05*ei(outK));
  d.style.transform=`translate(${cam.x||0}px,${cam.y||0}px) scale(${s})`;
  const bl=(1-inK)*12+outK*10;d.style.filter=bl>0.05?`blur(${bl.toFixed(2)}px)`:'none';d.style.opacity=Math.min(inO,1-outK);
  sc.draw(o,t)})}
function bluAt(t){const b=CFG.BLU,happy=t>=b.happyAt,show=t>=b.t0&&t<CFG.T_END;$('blu').style.display=show?'block':'none';if(!show)return;
 const sw=P(t,b.happyAt-0.1,b.happyAt+0.25),pop=eob(P(t,b.t0,b.t0+0.5),2);
 const fl=Math.sin(t*2.6)*7,sq=1+0.12*Math.sin(Math.PI*clamp(sw))*(1-sw);
 [[bluSad,1-sw],[bluHappy,sw]].forEach(([g,o])=>{op(g.g,o);tr(g.g,`translate(100,${200+fl}) scale(${0.82*pop*sq},${0.82*pop/sq}) translate(-100,-200)`);
  const bk=(t%3.1)<0.12?0.15:1;tr(g.eyes,`translate(0,96) scale(1,${bk}) translate(0,-96)`)});
 op(bluHappy.hh,.4+.6*clamp(sw))}
function wipeAt(t){const ws=CFG.WIPES||[],w=$('wipe'),p=$('wpath');let on=false;
 ws.forEach(tw=>{const a=P(t,tw-0.3,tw),b=P(t,tw,tw+0.32);if(t>=tw-0.3&&t<tw+0.32){on=true;
  // sube desde abajo (cubre) y sigue hacia arriba (descubre); borde superior curvo
  const top=t<tw?lerp(1920,-80,eio(a)):-80,bot=t<tw?2000:lerp(2000,-120,eio(b));const bulge=t<tw?140*(1-a):-140*b;
  p.setAttribute('d',`M0,${top+bulge} Q540,${top-bulge} 1080,${top+bulge} L1080,${bot} Q540,${bot-80} 0,${bot}Z`)}});
 w.style.display=on?'block':'none'}
function endAt(t){const T=CFG.T_END,e=$('end');e.style.display=t>=T?'block':'none';if(t<T)return;const u=t-T;
 const g=$('endGhost');tr(g,`translate(540,${720+Math.sin(t*2.6)*6}) scale(${1.45*(.8+.2*eob(P(u,0.05,.55),2))}) translate(-100,-120)`);op(g,eo(P(u,0.02,.3)));
 [['endT',.3],['endS',.48],['endH',.66],['endU',.84]].forEach(([id,d])=>{const x=$(id);x.style.opacity=clamp((u-d)*6);x.style.transform=`translateY(${(1-eo(clamp((u-d)*2.6)))*28}px)`;x.style.filter=`blur(${(1-clamp((u-d)*4))*6}px)`})}
function render(t){layersAt(t);headAt(t);subAt(t);srcAt(t);bluAt(t);endAt(t);wipeAt(t)}
function start(cfg){window.TOTAL=cfg.TOTAL;window.render=render;
 Promise.all(['800 20px Sora','300 20px Mont','500 20px Mont','600 20px Mont'].map(f=>document.fonts.load(f))).then(()=>{build(cfg);fitHeads();render(0);window.__ready=true})}
return {start,el,G,V,H,D,R,grad,filt,shadow,soft,txt,mtxt,tr,op,lt,dk,mix,ghost,clamp,P,lerp,eo,ei,eio,eob,spring,C,NI,AF,CE,CH,LV,W:i=>WT[i],get WT(){return WT}};
})();
