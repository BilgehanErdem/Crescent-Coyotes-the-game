const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:760}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));
const srv=http.createServer((q,r)=>{let f=q.url==='/'?'/page.html':decodeURIComponent(q.url.split('?')[0]);const fp=path.join(process.cwd(),f);
 if(!fs.existsSync(fp)){r.writeHead(404);return r.end()} r.writeHead(200,{'content-type':f.endsWith('.png')?'image/png':f.endsWith('.mp3')?'audio/mpeg':'text/html; charset=utf-8'});r.end(fs.readFileSync(fp))}).listen(8788);
fs.writeFileSync('page.html','<!doctype html><html><head><meta charset="utf-8"><style>[hidden]{display:none!important}body{margin:0}</style></head><body>'+fs.readFileSync('index.html','utf8')+'</body></html>');
await p.goto('http://localhost:8788/'); await p.waitForSelector('#pick-sharkboy'); await p.waitForTimeout(800);
for(const roster of [['sharkboy'],['pinkluna'],['produck'],['wade'],['sharkboy','produck','pinkluna','wade']]){
  const r=await p.evaluate(async(roster)=>{
    const fake=roster.map((c,i)=>i===0?{char:c,inp:KB}:{char:c,inp:{id:'bot'+i,keys:{},pressed:[],gp:90+i}});
    startGame(fake); running=false; cancelAnimationFrame(raf);
    const log=[]; let bossesSeen=new Set(), maxLoop=0, stuckT=0, lastX=0, lastWave=0, lastHP=0, frames=0, err=null;
    try{
    for(let t=0;t<1500000;t+=16.67){           // up to 10 minutes of game time
      frames++;
      for(const pl of players){ pl.hp=Math.max(pl.hp,pl.max*.5);                    // bots never die, so the whole game gets played
        const I=pl.inp; for(const k of ['left','right','up','down']) I.keys[k]=false;
        const foes=ents.filter(e=>e.enemy&&e.hp>0); let T=null,bd=1e9; for(const e of foes){ const d=Math.abs(e.x-pl.x)+Math.abs(e.y-pl.y)*2; if(d<bd){bd=d;T=e} }
        if(T){ const dx=T.x-pl.x, dy=T.y-pl.y; if(Math.abs(dx)>30) I.keys[dx>0?'right':'left']=true; else if(dx*pl.face<0) I.keys[dx>0?'right':'left']=true;
          if(Math.abs(dy)>5) I.keys[dy>0?'down':'up']=true;
          if(Math.abs(dx)<40 && Math.abs(dy)<8 && frames%9===0) I.pressed.push(frames%4?'punch':'kick');
          if(pl.sp>=1 && frames%30===0) I.pressed.push('special');
          if(frames%170===0) I.pressed.push('jump') }
        else I.keys.right=true }
      update(16.67); if(frames%20===0) draw();
      for(const e of ents) if(e.boss) bossesSeen.add(e.char+'@'+loopN);
      maxLoop=Math.max(maxLoop,loopN);
      const fh=ents.filter(e=>e.enemy).reduce((s,e)=>s+e.hp,0); if(Math.abs(cam-lastX)<1 && wave===lastWave && fh>=lastHP-0.01) stuckT+=16.67; else stuckT=0; lastX=cam; lastWave=wave; lastHP=fh;
      if(stuckT>20000){ log.push('STUCK at wave '+wave+' cam '+Math.round(cam)+' foes '+ents.filter(e=>e.enemy).map(e=>e.char+':'+e.state+':'+Math.round(e.hp)+'@'+Math.round(e.x)).join(',')+' lock '+lock+' players '+players.map(p=>p.state+'@'+Math.round(p.x)).join(',')); break }
      if(loopN>=2 && wave>=2) break;
      for(const pl of players) if(pl.state==='special' && pl.st>5000){ log.push('special too long '+pl.char); }
    } }catch(e){ err=String(e)+' '+(e.stack||'').split('\n')[1] }
    running=true; last=performance.now(); raf=requestAnimationFrame(loop);
    return {roster:roster.join('+'), secs:Math.round(frames/60), loopN, wave, score, bosses:[...bossesSeen].join(' '), pow:JSON.stringify(POW), maxHP:players.map(p=>p.max).join('/'), log, err};
  },roster);
  console.log(JSON.stringify(r));
}
console.log('errors',JSON.stringify(errs)); await b.close(); srv.close() })();
