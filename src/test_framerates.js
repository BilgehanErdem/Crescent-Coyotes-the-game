const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:760}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));
const srv=http.createServer((q,r)=>{let f=q.url==='/'?'/page.html':decodeURIComponent(q.url.split('?')[0]);const fp=path.join(process.cwd(),f);
 if(!fs.existsSync(fp)){r.writeHead(404);return r.end()} r.writeHead(200,{'content-type':f.endsWith('.png')?'image/png':f.endsWith('.mp3')?'audio/mpeg':'text/html; charset=utf-8'});r.end(fs.readFileSync(fp))}).listen(8781);
fs.writeFileSync('page.html','<!doctype html><html><head><meta charset="utf-8"><style>[hidden]{display:none!important}body{margin:0}</style></head><body>'+fs.readFileSync('index.html','utf8')+'</body></html>');
await p.goto('http://localhost:8781/'); await p.waitForSelector('#pick-wade');
const bad=[];
for(const c of ['sharkboy','produck','pinkluna','wade']){
  await p.evaluate(()=>showSelect()); await p.click('#pick-'+c); await p.waitForTimeout(300);
  for(const dt of [8.33,16.67,20,25,33.33,40,50]){
    const r=await p.evaluate(([dt])=>{ running=false; cancelAnimationFrame(raf);           // drive the game by hand at a fixed frame time
      P.hp=P.max=500; P.inv=0; P.state='idle'; setAnim(P,'idle'); P.z=0; P.vz=0; ents=ents.filter(e=>!e.enemy); lock=cam;
      const e=ent('thug',P.x+50,P.y,true); e.hp=e.max=500; e.cool=1e9; e.dmg=0; ents.push(e);
      const out={};
      // special
      P.sp=1; P.inp.pressed.push('special'); let t=0; for(;t<8000;t+=dt){ update(dt); if(t>100 && P.state==='idle') break } out.special=Math.round(t);
      // punch combo, kick combo, jumps
      for(const [name,acts] of [['punch',['punch','punch','punch','punch']],['kick',['kick','kick','kick','kick']],['jump',['jump']]]){
        P.state='idle'; setAnim(P,'idle'); P.chainT=0; let k=0; t=0;
        for(;t<8000;t+=dt){ if(k<acts.length && t>k*90){ P.inp.pressed.push(acts[k]); k++ } update(dt); if(k>=acts.length && t>400 && P.state==='idle') break }
        out[name]=Math.round(t) }
      running=true; last=performance.now(); raf=requestAnimationFrame(loop); return out },[dt]);
    const stuck=Object.entries(r).filter(([k,v])=>v>=7900).map(([k])=>k);
    console.log(c.padEnd(9),('dt '+dt).padEnd(9),JSON.stringify(r),stuck.length?'STUCK: '+stuck:'');
    if(stuck.length) bad.push(c+' @'+dt+'ms: '+stuck) }
}
console.log('BAD',JSON.stringify(bad)); console.log('errors',JSON.stringify(errs)); await b.close(); srv.close() })();
