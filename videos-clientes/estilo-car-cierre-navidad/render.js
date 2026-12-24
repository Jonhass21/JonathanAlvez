// node render.js fotos <carpeta> t1 t2 ...   |   node render.js cuadros <carpeta> <parte> <total>
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(__dirname,path.normalize(decodeURI(q.url)));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,f.endsWith('.html')?{'content-type':'text/html'}:{});r.end(d)})}).listen(0);
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.error(e));
await p.goto(`http://localhost:${s.address().port}/animacion.html`);await p.evaluate(()=>window.lista);
const cuadro=async t=>Buffer.from((await p.evaluate(t=>{render(t);return C.toDataURL('image/jpeg',.97)},t)).split(',')[1],'base64');
const [m,o,...a]=process.argv.slice(2);
if(m=='fotos')for(const t of a)fs.writeFileSync(`${o}/${t}.jpg`,await cuadro(+t));
else{ // cuadros <carpeta> <parte> <total>: se corren varias partes a la vez; después codificar.sh
const n=Math.round(await p.evaluate(()=>DUR)*30);for(let i=+a[0];i<n;i+=+a[1])fs.writeFileSync(`${o}/${String(i).padStart(4,'0')}.png`,Buffer.from((await p.evaluate(t=>{render(t);return C.toDataURL('image/png')},i/30)).split(',')[1],'base64'))}
await b.close();s.close()})();
