// node render.js fotos <carpeta> t1 t2 ...   |   node render.js video salida.mp4 [audio.wav]
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(__dirname,path.normalize(decodeURI(q.url)));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,f.endsWith('.html')?{'content-type':'text/html'}:{});r.end(d)})}).listen(0);
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.error(e));
await p.goto(`http://localhost:${s.address().port}/animacion.html`);await p.evaluate(()=>window.lista);
const cuadro=async t=>Buffer.from((await p.evaluate(t=>{render(t);return C.toDataURL('image/jpeg',.97)},t)).split(',')[1],'base64');
const [m,o,...a]=process.argv.slice(2);
if(m=='fotos')for(const t of a)fs.writeFileSync(`${o}/${t}.jpg`,await cuadro(+t));
else{const n=Math.round(await p.evaluate(()=>DUR)*30),f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-',...(a[0]?['-i',a[0]]:[]),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','15','-preset','slow','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',o],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<n;i++)if(!f.stdin.write(await cuadro(i/30)))await new Promise(r=>f.stdin.once('drain',r));f.stdin.end();await new Promise(r=>f.on('close',r))}
await b.close();s.close()})();
