# Paul from Muse's art: cut poses -> game scale -> animation sheets in the game's format
from PIL import Image, ImageFilter, ImageDraw
import numpy as np, json, math, os
S=84/598; OUT=(18,14,24,255); GROUND=89
def small(i):
    im=Image.open(f'fig{i}.png'); w,h=im.size
    a=np.array(im).astype(float); al=a[...,3:4]/255; a[...,:3]*=al
    r=Image.fromarray(a.astype(np.uint8),'RGBA').resize((max(1,round(w*S)),max(1,round(h*S))),Image.LANCZOS)
    r=np.array(r).astype(float); al=r[...,3:4]/255; rgb=np.where(al>0,r[...,:3]/np.maximum(al,1e-3),0); alpha=r[...,3]>110
    o=np.zeros(r.shape,np.uint8); o[...,:3]=np.clip(rgb,0,255); o[...,3]=alpha*255
    o=np.array(Image.fromarray(o).filter(ImageFilter.UnsharpMask(radius=1,percent=60,threshold=2))); o[...,3]=alpha*255
    return Image.fromarray(o)
BOX={0:(8,19),1:(288,9),2:(580,100),3:(925,102),4:(1212,424)}   # top-left of each cut in the source
CENTER={0:147,1:462,2:760,3:1010,4:1420}                       # body centre x in the source
FIG={i:small(i) for i in range(5)}
def outline(img):
    a=np.array(img); A=a[...,3]>0; ring=np.zeros_like(A)
    for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)): ring|=np.roll(np.roll(A,dy,0),dx,1)
    ring&=~A; a[ring]=OUT; return Image.fromarray(a)
def place(cell_w,pivot,i,dx=0,dy=0,mirror=False):
    c=Image.new('RGBA',(cell_w,96)); f=FIG[i]
    if mirror: f=f.transpose(Image.FLIP_LEFT_RIGHT)
    x0,y0=BOX[i]; bottom_src=618 if i!=4 else 619
    fx=(CENTER[i]-x0)*S; 
    if mirror: fx=f.width-fx
    x=round(pivot-fx)+dx; y=GROUND+1-f.height+dy
    c.alpha_composite(f,(x,y)); return c, (x,y)
def src2cell(i,sx,sy,org): return round(org[0]+(sx-BOX[i][0])*S), round(org[1]+(sy-BOX[i][1])*S)
def claws(c,fx,fy,ang,n=3,L=11):
    d=ImageDraw.Draw(c); ux,uy=math.cos(ang),math.sin(ang); vx,vy=-uy,ux
    for k in (-2,0,2)[:n]:
        x0,y0=fx+k*vx,fy+k*vy; x1,y1=x0+L*ux,y0+L*uy
        d.line([(x0+1,y0+1),(x1+1,y1+1)],fill=OUT); d.line([(x0,y0),(x1,y1)],fill=(214,218,228,255)); c.putpixel((round(x1),round(y1)),(255,255,255,255))
def spark(c,x,y,d=1):
    for dx,dy in ((2,0),(3,0),(1,-4),(2,-5),(1,4),(2,5),(4,-2),(4,2)): c.putpixel((x+d*dx,y+dy),(255,224,102,255))
    for dx,dy in ((5,0),(3,-6),(3,6)): c.putpixel((x+d*dx,y+dy),(255,255,255,255))
def slash(c,cx,cy,r,a0,a1):
    for k,col in enumerate([(255,255,255,255),(154,216,255,255),(154,216,255,255)]):
        for t in range(41):
            a=math.radians(a0+(a1-a0)*t/40); rr=r-k*2; x,y=round(cx+rr*math.cos(a)),round(cy+rr*math.sin(a))
            if 0<=x<c.width and 0<=y<96: c.putpixel((x,y),col)
# fists in source coords
PFIST=(912,262); FLEX_L=(345,70); FLEX_R=(570,75)
ANIMS={}
def sheet(name,frames,w,p,durs,loop=False):
    im=Image.new('RGBA',(w*len(frames),96))
    for k,f in enumerate(frames): im.alpha_composite(outline(f) if not getattr(f,'_done',False) else f,(k*w,0))
    os.makedirs('out',exist_ok=True); im.save(f'out/{name}.png'); ANIMS[name]=dict(w=w,n=len(frames),d=durs,p=p,loop=loop)
def idle(w=64,p=32,dx=0,dy=0): return place(w,p,0,dx,dy)[0]
def punch(w=88,p=32,clawed=False,sp=False,big=False,dx=0):
    c,o=place(w,p,2,dx); fx,fy=src2cell(2,*PFIST,o)
    if clawed: claws(c,fx-1,fy,0,L=12)
    c=outline(c); c._done=True
    if sp: spark(c,fx+(12 if clawed else 1),fy); 
    if big: spark(c,fx+14,fy-3); spark(c,fx+14,fy+3)
    return c
def flex(w=112,p=40,dy=0):
    c,o=place(w,p,1,0,dy); 
    for s_ in (FLEX_L,FLEX_R): x,y=src2cell(1,*s_,o); claws(c,x,y-1,-math.pi/2,L=10)
    c=outline(c); c._done=True; return c
# idle: breathing
sheet('idle',[idle(),idle(dy=1)],64,32,[380,380],True)
# walk: body bobs, legs shuffle (lower half shifted)
def walkf(k):
    c=idle(dy=[0,-1,-2,-1,0,-1][k]); a=np.array(c); cut=58
    sh=[-2,-1,1,2,1,-1][k]; low=a[cut:].copy(); a[cut:]=0
    a[cut:]=np.roll(low,sh,axis=1); return Image.fromarray(a)
sheet('walk',[walkf(k) for k in range(6)],64,32,[110]*6,True)
sheet('portrait',[idle()],64,32,[100])
sheet('punch',[idle(88,32),punch(),punch(sp=True),idle(88,32,dx=2)],88,32,[120,50,120,130])
sheet('kick',[idle(88,32),punch(),punch(sp=True),idle(88,32,dx=2)],88,32,[120,50,130,130])
sheet('punch_finisher',[idle(96,32,dx=-2),punch(96,32,clawed=True),punch(96,32,clawed=True,sp=True,big=True),idle(96,32)],96,32,[110,45,170,150])
sheet('kick_finisher',[idle(128,64,dx=-2),punch(128,64),punch(128,64,clawed=True),punch(128,64,clawed=True,sp=True,big=True),idle(128,64)],128,64,[100,70,45,180,150])
sheet('hurt',[place(88,40,3)[0],place(88,40,3,dx=-2)[0]],88,40,[80,140])
sheet('knockdown',[place(136,104,3,dx=-4)[0],place(136,104,4,dx=-34,mirror=True)[0],idle(136,104)],136,104,[110,500,220])
# special: SNIKT! claws out over the head, then a lunging double slash
sp=[flex(),flex(dy=1)]
f2=punch(112,40,clawed=True); f3=punch(112,40,clawed=True); slash(f3,40+30,46,24,-70,60)
f4=punch(112,40,clawed=True,dx=-2); f5=punch(112,40,clawed=True,dx=2); slash(f5,40+34,48,26,70,-60); slash(f5,40+30,46,20,-70,60)
f6=outline(idle(112,40)); f6._done=True
sheet('special',sp+[f2,f3,f4,f5,f6],112,40,[160,140,60,120,60,140,180])
# jumps are never used by a boss; keep simple copies so the table is complete
for j in ('jump','jump_forward','jump_back'): sheet(j,[idle(96,40)]*5,96,40,[100,70,180,90,110])
json.dump(ANIMS,open('out/anims.json','w'))
# preview
bg=(58,64,92,255); rows=[('idle',64),('walk',64),('punch',88),('punch_finisher',96),('hurt',88),('knockdown',136),('special',112)]
Wd=max(ANIMS[n]['w']*ANIMS[n]['n'] for n,_ in rows); pv=Image.new('RGBA',(Wd,96*len(rows)),bg)
for r,(n,w) in enumerate(rows): pv.alpha_composite(Image.open(f'out/{n}.png'),(0,r*96))
pv.resize((pv.width*2,pv.height*2),Image.NEAREST).save('preview.png'); print('ok')
