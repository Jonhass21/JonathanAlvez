// Uso: node render.js <pieza.html> [fps=30] [workers=4] [t1,t2,... fotogramas sueltos -> stills/]
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
const ARG=process.argv[2],FILE=path.resolve(ARG.split('?')[0]),QS=ARG.includes('?')?'?'+ARG.split('?')[1]:'',DIR=path.dirname(FILE),SUB=process.env.OUTSUB||'';
const FPS=+process.argv[3]||30,NW=+process.argv[4]||4,ONLY=process.argv[5];
const VW=+process.env.VW||1080,VH=+process.env.VH||1920;
(async()=>{
 const b=await chromium.launch();const url='file://'+FILE+QS;
 const out=path.join(DIR,(ONLY?'stills':'frames')+SUB);fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
 async function mk(){const c=await b.newContext({viewport:{width:VW,height:VH},deviceScaleFactor:1});const p=await c.newPage();p.on('pageerror',e=>console.error('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.error('CONSOLE',m.text())});await p.goto(url);await p.waitForFunction('window.__ready===true',null,{timeout:30000});return p}
 const p0=await mk();const TOTAL=await p0.evaluate('TOTAL');
 if(ONLY){for(const t of ONLY.split(',')){await p0.evaluate(t=>render(t),+t);await p0.screenshot({path:`${out}/still_${(+t).toFixed(2)}.png`})}await b.close();return}
 const N=Math.round(TOTAL*FPS);console.log('frames',N,'dur',TOTAL.toFixed(3));
 const pages=[p0];for(let i=1;i<NW;i++)pages.push(await mk());
 let next=0,done=0;
 await Promise.all(pages.map(async p=>{while(true){const i=next++;if(i>=N)break;await p.evaluate(t=>render(t),i/FPS);await p.screenshot({path:`${out}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:94});if(++done%100===0)console.log(done,'/',N)}}));
 await b.close();
})();
