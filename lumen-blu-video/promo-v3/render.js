// Uso: node render.js [fps=30] [workers=4] [t1,t2,...  para fotogramas sueltos]
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
const FPS=+process.argv[2]||30,NW=+process.argv[3]||4,ONLY=process.argv[4];
(async()=>{
 const b=await chromium.launch();const url='file://'+path.join(__dirname,'promo.html');
 const out=path.join(__dirname,ONLY?'stills':'frames');fs.mkdirSync(out,{recursive:true});
 async function mk(){const c=await b.newContext({viewport:{width:1080,height:1920},deviceScaleFactor:1});const p=await c.newPage();p.on('pageerror',e=>console.error('PAGEERR',e.message));await p.goto(url);await p.waitForFunction('window.__ready===true');return p}
 const p0=await mk();const TOTAL=await p0.evaluate('TOTAL');
 if(ONLY){for(const t of ONLY.split(',')){await p0.evaluate(t=>render(t),+t);await p0.screenshot({path:`${out}/still_${(+t).toFixed(2)}.png`})}await b.close();return}
 const N=Math.round(TOTAL*FPS);console.log('frames',N,'dur',TOTAL.toFixed(2));
 const pages=[p0];for(let i=1;i<NW;i++)pages.push(await mk());
 let next=0,done=0;
 await Promise.all(pages.map(async p=>{while(true){const i=next++;if(i>=N)break;await p.evaluate(t=>render(t),i/FPS);await p.screenshot({path:`${out}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:94});if(++done%150===0)console.log(done,'/',N)}}));
 await b.close();
})();
