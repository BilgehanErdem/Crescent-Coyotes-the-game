const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:760}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));
const srv=http.createServer((q,r)=>{let f=q.url==='/'?'/page.html':decodeURIComponent(q.url.split('?')[0]);const fp=path.join(process.cwd(),f);
 if(!fs.existsSync(fp)){r.writeHead(404);return r.end()} r.writeHead(200,{'content-type':f.endsWith('.png')?'image/png':f.endsWith('.mp3')?'audio/mpeg':'text/html; charset=utf-8'});r.end(fs.readFileSync(fp))}).listen(8787);
fs.writeFileSync('page.html','<!doctype html><html><head><meta charset="utf-8"><style>[hidden]{display:none!important}body{margin:0}</style></head><body>'+fs.readFileSync('index.html','utf8')+'</body></html>');
await p.addInitScript(()=>{ window.__played=[]; const o=AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start=function(...a){ if(this.buffer&&this.buffer.length>1) window.__played.push(this.buffer); return o.apply(this,a) } });
await p.goto('http://localhost:8787/'); await p.waitForSelector('#pick-sharkboy'); await p.waitForTimeout(1500);
const names=()=>p.evaluate(()=>__played.splice(0).map(b=>Object.keys(BUF).filter(k=>BUF[k]===b).join('|')));
console.log('load', await p.evaluate(()=>AC.state));
// keyboard-only path: J joins, Enter... confirm with J, start with J again
for(const k of ['j','j','j']){ await p.keyboard.press(k); await p.waitForTimeout(250) }
await p.waitForTimeout(800); console.log('keyboard start', await p.evaluate(()=>[AC.state,running,P&&P.char]), await names());
await p.evaluate(()=>{ const e=ent('thug',P.x+30,P.y,true); e.hp=e.max=300; e.cool=1e9; ents.push(e); lock=cam });
for(const k of ['j','j','j','j']){ await p.keyboard.press(k); await p.waitForTimeout(220) } await p.waitForTimeout(400); console.log('punch combo', await names());
await p.evaluate(()=>{ P.sp=1 }); await p.keyboard.press('l'); await p.waitForTimeout(900); console.log('special', await names());
console.log('errors',JSON.stringify(errs)); await b.close(); srv.close() })();
