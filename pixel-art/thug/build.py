import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
from pixelstudio import Sprite

SKIN="#d9a67e"; SKIN_S="#b07a56"
HOOD="#8e2f3a"; HOOD_S="#64202a"; HOOD_H="#b04452"
SLV=HOOD_H; SLV_S=HOOD_S; BODY=HOOD_S; BODY_S="#4a161e"
JN="#5a5c66"; JN_S="#3e4049"; JN_H="#787a86"
SH="#3a2a20"; SH_H="#6a5040"; OUT="#120e18"
CAP="#22283c"; CAP_S="#161a2a"; STUB="#8a6a54"; EYE="#1a1418"
L1, L2 = 15, 15
ARM_U, ARM_F = 10, 9

s = Sprite(64, 96)
oy = 0; ox = 0
def R(x0,y0,x1,y1,c): s.rect(x0+ox,y0+oy,x1+ox,y1+oy,c)
def P(pts,c): s.polygon([(x+ox,y+oy) for x,y in pts],c)
def px(x,y,c): s.px(x+ox,y+oy,c)
def pts(lst,c):
    for x,y in lst: px(x,y,c)



import math, json
from PIL import Image
BX = 0                                   # where the body sits inside the cell
NEAR_HIP, FAR_HIP = 28, 37               # facing right: the leg on screen-left is nearer to the camera
NEAR_SH,  FAR_SH  = 20, 46

def seg(x0,y0,w0,x1,y1,w1,c):
    dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L
    s.polygon([(round(x0+nx*w0/2),round(y0+ny*w0/2)),(round(x0-nx*w0/2),round(y0-ny*w0/2)),
               (round(x1-nx*w1/2),round(y1-ny*w1/2)),(round(x1+nx*w1/2),round(y1+ny*w1/2))],c)

def leg_pts(hx,hy,th,kn):
    a=math.radians(th); b=math.radians(th-kn)
    kx,ky=hx+L1*math.sin(a),hy+L1*math.cos(a)
    return kx,ky,kx+L2*math.sin(b),ky+L2*math.cos(b)

def leg(hx,hy,th,kn,far,light=False):
    kx,ky,ax,ay=leg_pts(hx,hy,th,kn)
    dark = far and not light
    base = JN_S if dark else JN
    seg(hx,hy,10,kx,ky,9,base); seg(kx,ky,9,ax,ay,8,base)
    s.circle(round(kx),round(ky),3 if kn>20 else 2,base,fill=True)
    if not dark and abs(th)<45:
        s.line(round(hx-4),round(hy+3),round(kx-4),round(ky),JN_S); s.line(round(kx-4),round(ky),round(ax-4),round(ay),JN_S)
        s.line(round(hx+2),round(hy+5),round(kx+2),round(ky),JN_H); s.line(round(kx+2),round(ky),round(ax+1),round(ay-2),JN_H)
    x,y=round(ax),round(ay)
    shin=math.degrees(math.atan2(ax-kx,ay-ky))
    if shin<-50:                                  # leg thrown backward (back kick)
        s.rect(x-5,y-7,x,y+4,SH); s.rect(x-5,y-7,x-5,y+4,SH_H); tip=(x-6,y-1)
    elif shin>50:                                 # leg thrown forward: sole faces the target
        s.rect(x,y-7,x+5,y+4,SH); s.rect(x+5,y-7,x+5,y+4,SH_H); tip=(x+6,y-1)
    else:
        s.rect(x-4,y,x+7,y+5,SH); s.rect(x-4,y+5,x+7,y+5,SH_H); s.px(x+3,y+1,SH_H); s.px(x+4,y+1,SH_H); tip=(x+8,y+3)
    return tip

def arm(sx,sy,al,far,bend=None,front=False):
    if bend is None: bend = 14 + max(0,al)*0.7
    a=math.radians(al); b=math.radians(al+bend)
    ex,ey=sx+ARM_U*math.sin(a),sy+ARM_U*math.cos(a)
    wx,wy=ex+ARM_F*math.sin(b),ey+ARM_F*math.cos(b)
    dark = far and not front
    c = SLV_S if dark else SLV
    seg(sx,sy,8,ex,ey,7,c); seg(ex,ey,7,wx,wy,7,c)
    s.circle(round(ex),round(ey),2,c,fill=True); s.circle(round(sx),round(sy+1),3,c,fill=True)
    wx,wy=wx-0.5*math.sin(b),wy-0.5*math.cos(b)
    seg(wx-1.5*math.sin(b),wy-1.5*math.cos(b),7,wx+1.5*math.sin(b),wy+1.5*math.cos(b),7,BODY_S if dark else BODY)
    cx,cy=round(wx+4*math.sin(b)),round(wy+4*math.cos(b))
    s.rect(cx-2,cy-2,cx+2,cy+2,SKIN_S if dark else SKIN)
    if not dark: s.rect(cx-2,cy+2,cx+2,cy+2,SKIN_S)
    return cx,cy

def torso():
    P([(24,27),(42,27),(44,31),(44,53),(22,53),(22,31)],HOOD)          # baggy hoodie
    R(22,31,23,52,HOOD_S); R(22,51,44,53,HOOD_S)
    R(27,25,40,29,HOOD_S); R(29,26,38,28,HOOD)                         # hood bunched at the neck
    R(30,40,37,46,HOOD_S); R(31,41,36,41,HOOD)                         # front pocket
    px(32,30,"#d8d0c0"); px(32,31,"#d8d0c0"); px(32,32,"#d8d0c0"); px(35,30,"#d8d0c0"); px(35,31,"#d8d0c0"); px(35,32,"#d8d0c0"); px(35,33,"#d8d0c0")   # drawstrings
    R(38,34,41,44,HOOD_H)

def head():
    R(31,23,35,27,SKIN_S)
    s.ellipse(25+ox,9+oy,39+ox,25+oy,SKIN)
    R(25,14,26,20,SKIN_S); pts([(24,16),(24,17)],SKIN); px(24,18,SKIN_S)
    pts([(29,13),(30,14),(31,14),(32,15)],EYE); pts([(38,13),(37,14),(36,14),(35,15)],EYE)   # angry brows
    px(30,16,"#f0ece4"); px(31,16,EYE); px(36,16,EYE); px(37,16,"#f0ece4")
    px(35,18,SKIN_S); px(36,19,SKIN_S)
    R(32,22,37,22,"#6a3a34"); px(31,23,"#6a3a34"); px(38,23,"#6a3a34")                         # scowl
    pts([(28,22),(29,23),(30,24),(33,24),(36,24),(38,22),(27,20)],STUB)
    P([(24,14),(24,9),(27,5),(34,4),(39,6),(41,10),(41,13),(24,13)],CAP)                       # beanie
    R(24,12,41,14,CAP_S); pts([(28,7),(31,6),(35,6),(38,8)],"#343c58")

def spark_at(x,y,d=1):
    for dx,dy in ((2,0),(3,0),(1,-4),(2,-5),(1,4),(2,5),(4,-2),(4,2)): s.px(x+d*dx,y+dy,"#ffe066")
    for dx,dy in ((5,0),(3,-6),(3,6)): s.px(x+d*dx,y+dy,"#ffffff")

FRONT=False
def pose(lean=0, near=(0,0), far=(0,0), arm_n=(0,None), arm_f=(0,None), far_front=None,
         kick=False, air=False, breath=0, head_dx=0, spark=None, reach=0):
    """one frame. legs = (thigh angle, knee bend); arms = (angle, elbow bend). the lower foot stays on
    the ground and the body height follows from that, unless the character is in the air."""
    global ox, oy
    if far_front is None: far_front=FRONT
    ay_n=leg_pts(0,53,*near)[3]; ay_f=leg_pts(0,53,*far)[3]
    bob = 0 if air else round(84-max(ay_n,ay_f))
    hy=53+bob; b2=bob+breath; hipx=BX+lean//2; shx=BX+lean
    ox=shx; oy=b2
    if not far_front: arm(FAR_SH+shx,30+b2,arm_f[0],True,bend=arm_f[1])
    tip_f=leg(FAR_HIP+hipx,hy,far[0],far[1],True,light=kick)
    s.rect(23+hipx,hy,42+hipx,hy+4,JN)
    tip_n=leg(NEAR_HIP+hipx,hy,near[0],near[1],False)
    torso()
    ox=shx+head_dx; head(); ox=shx
    nf=arm(NEAR_SH+shx+reach,30+b2,arm_n[0],False,bend=arm_n[1])
    fist=None
    if far_front: fist=arm(FAR_SH+shx,30+b2,arm_f[0],True,bend=arm_f[1],front=True)
    ox=0; oy=0
    s.outline(OUT, where="outside")
    if spark=="fist": spark_at(fist[0]+3,fist[1])
    if spark=="foot": spark_at(tip_f[0],tip_f[1])
    if spark=="foot_back":
        spark_at(tip_f[0],tip_f[1],-1); spark_at(tip_f[0]-2,tip_f[1]-3,-1); spark_at(tip_f[0]-2,tip_f[1]+3,-1)
    if spark=="foot_big":
        spark_at(tip_n[0],tip_n[1]); spark_at(tip_n[0]+2,tip_n[1]-3); spark_at(tip_n[0]+2,tip_n[1]+3)
    if spark=="big":
        spark_at(nf[0]+3,nf[1]); spark_at(nf[0]+5,nf[1]-3); spark_at(nf[0]+5,nf[1]+3)

from PIL import ImageOps
def frames(lst):
    for i,(kw,ms) in enumerate(lst):
        if i: s.add_frame(copy=False)
        kw=dict(kw); flip=kw.pop('flip',False)
        pose(**kw); s.set_duration(ms)
        if flip: s.frames[s._f].cels[s._l]=ImageOps.mirror(s._img())     # body turned the other way

STANCE = dict(near=(-12,6), far=(14,10))
ANIMS = {}
def export(name, sprite, pivot_x, loop):
    sprite.save_spritesheet(name+".png", layout="horizontal")
    ANIMS[name]=dict(file=name+".png", frame_w=sprite.w, frame_h=sprite.h, frames=sprite.n_frames,
                     durations_ms=[f.duration for f in sprite.frames], pivot_x=pivot_x, pivot_y=GROUND, loop=loop)
GROUND=89

# ---- portrait (the approved standing pose, hands in pockets feel) ----
s=Sprite(64,96); portrait=s
pose(near=(-3,0),far=(3,0),arm_n=(-4,None),arm_f=(6,None)); export("portrait",s,32,False)

FRONT=True
# ---- idle: fighting stance, breathing ----
s=Sprite(64,96); idle=s
frames([(dict(arm_n=(15,95),arm_f=(28,108),**STANCE),380),
        (dict(arm_n=(15,98),arm_f=(28,111),breath=1,**STANCE),380)])
export("idle",s,32,True)

FRONT=False
# ---- walk ----
s=Sprite(64,96); walk=s
LEG=[(21,0),(11,8),(0,0),(-21,4),(-8,40),(14,38)]; ARM=[-22,-12,0,22,12,2]
frames([(dict(near=LEG[i],far=LEG[(i+3)%6],arm_n=(ARM[i],None),arm_f=(ARM[(i+3)%6],None)),110) for i in range(6)])
export("walk",s,32,True)

FRONT=True
# ---- actions use a wider cell so nothing is clipped ----
BX=0
s=Sprite(88,96); punch=s
frames([(dict(lean=-1,near=(-14,6),far=(16,10),arm_n=(25,95),arm_f=(35,112),far_front=True),120),
        (dict(lean=3,near=(-20,0),far=(20,14),arm_n=(-15,105),arm_f=(86,4),far_front=True),50),
        (dict(lean=4,near=(-21,0),far=(21,16),arm_n=(-18,105),arm_f=(88,2),far_front=True,spark="fist"),120),
        (dict(lean=1,near=(-16,4),far=(17,12),arm_n=(15,100),arm_f=(55,70),far_front=True),130)])
export("punch",s,32,False)

s=Sprite(96,96); finisher=s
frames([(dict(lean=-3,near=(-10,10),far=(14,12),arm_n=(-45,125),arm_f=(30,105),far_front=True),110),
        (dict(lean=7,near=(-24,0),far=(24,18),arm_n=(84,6),arm_f=(20,120),reach=14),45),
        (dict(lean=9,near=(-26,0),far=(26,22),arm_n=(88,2),arm_f=(20,120),reach=19,spark="big"),170),
        (dict(lean=3,near=(-18,4),far=(18,14),arm_n=(40,90),arm_f=(20,105)),150)])
export("punch_finisher",s,32,False)

s=Sprite(88,96); kick=s
frames([(dict(lean=-2,near=(-6,8),far=(70,95),arm_n=(20,90),arm_f=(30,100),kick=True),120),
        (dict(lean=-4,near=(-4,4),far=(86,0),arm_n=(10,100),arm_f=(25,105),kick=True),50),
        (dict(lean=-5,near=(-3,4),far=(88,0),arm_n=(8,100),arm_f=(22,105),kick=True,spark="foot"),130),
        (dict(lean=-2,near=(-6,8),far=(60,90),arm_n=(15,90),arm_f=(25,95),kick=True),130)])
export("kick",s,32,False)

# kick finisher: spinning back kick. he turns his back (the frame is mirrored), then the leg shoots out behind him
BX=32
s=Sprite(128,96); kfin=s
frames([(dict(lean=-1,near=(10,22),far=(-4,12),arm_n=(40,90),arm_f=(50,90)),100),
        (dict(lean=2,near=(4,26),far=(22,62),arm_n=(30,100),arm_f=(40,100),flip=True),70),
        (dict(lean=6,near=(4,6),far=(-84,6),arm_n=(25,100),arm_f=(35,100),kick=True,flip=True),45),
        (dict(lean=8,near=(4,6),far=(-90,0),arm_n=(25,100),arm_f=(35,100),kick=True,spark="foot_back",flip=True),180),
        (dict(lean=-2,near=(-6,8),far=(50,90),arm_n=(15,90),arm_f=(25,95),kick=True),150)])
export("kick_finisher",s,64,False)
BX=0

FRONT=False
# ---- jumps: straight up, forward, backward. the engine moves the sprite; frames keep one ground point ----
BX=8
def crouch(lean): return dict(lean=lean,near=(30,70),far=(35,75),arm_n=(-30,10),arm_f=(-25,10))
s=Sprite(96,96); jump=s
frames([(crouch(0),100),
        (dict(near=(4,0),far=(9,4),arm_n=(-150,20),arm_f=(150,10),air=True),70),
        (dict(near=(55,95),far=(65,100),arm_n=(30,80),arm_f=(60,60),air=True),180),
        (dict(near=(8,8),far=(18,14),arm_n=(-140,20),arm_f=(140,10),air=True),90),
        (crouch(0),110)])
export("jump",s,40,False)

s=Sprite(96,96); jumpf=s
frames([(crouch(3),100),
        (dict(lean=5,near=(-28,12),far=(32,45),arm_n=(-45,20),arm_f=(100,20),air=True),70),
        (dict(lean=6,near=(60,100),far=(75,105),arm_n=(55,50),arm_f=(80,40),air=True),180),
        (dict(lean=3,near=(32,8),far=(44,14),arm_n=(-35,20),arm_f=(-20,25),air=True),90),
        (crouch(2),110)])
export("jump_forward",s,40,False)

s=Sprite(96,96); jumpb=s
frames([(crouch(-3),100),
        (dict(lean=-5,near=(14,4),far=(36,22),arm_n=(65,20),arm_f=(90,20),air=True),70),
        (dict(lean=-6,near=(50,90),far=(65,95),arm_n=(40,60),arm_f=(60,60),air=True),180),
        (dict(lean=-4,near=(-22,10),far=(-6,22),arm_n=(60,30),arm_f=(80,30),air=True),90),
        (crouch(-2),110)])
export("jump_back",s,40,False)
BX=0

s=Sprite(88,96); hurt=s
BX=8
frames([(dict(lean=-3,head_dx=-1,near=(-8,10),far=(10,18),arm_n=(-35,25),arm_f=(-25,30)),80),
        (dict(lean=-6,head_dx=-2,near=(-10,14),far=(8,22),arm_n=(-50,30),arm_f=(-40,35)),140)])
export("hurt",s,40,False)

# ---- knockdown: fall back, lie flat, get up. the flat frame is the stunned pose turned 90 degrees ----
BX=0; s=Sprite(64,96)
pose(near=(-4,2),far=(6,4),arm_n=(-20,10),arm_f=(25,10))
flat=s.composite(1).rotate(90,expand=True)            # 96 x 64, head to the left
BX=72; s=Sprite(136,96); knock=s
pose(lean=-10,head_dx=-2,near=(-14,20),far=(4,30),arm_n=(-60,30),arm_f=(-50,35),air=True); s.set_duration(110)
bb=flat.getbbox()
for ms in (500,):
    s.add_frame(copy=False); s._img().alpha_composite(flat,(BX+28-bb[2]+4, GROUND+1-bb[3])); s.set_duration(ms)
s.add_frame(copy=False)
pose(lean=-8,near=(35,80),far=(40,85),arm_n=(20,40),arm_f=(30,40)); s.set_duration(220)
export("knockdown",s,104,False)

json.dump(dict(character="thug", facing="right", note="flip the sprite horizontally to face left", combos=dict(punch=["punch","punch","punch","punch_finisher"],kick=["kick","kick","kick","kick_finisher"]),
               animations=ANIMS), open("thug_manifest.json","w"), indent=1)

# ---- one overview picture and one demo GIF with every animation on a shared ground point ----
BG=(58,64,92,255); FL=(40,44,64,255); SC=4
order=[("idle",idle,32,3),("walk",walk,32,2),("punch",punch,32,3),("punch_finisher",finisher,32,1),("kick",kick,32,3),("kick_finisher",kfin,64,1),("jump",jump,40,1),("jump_forward",jumpf,40,1),("jump_back",jumpb,40,1),("hurt",hurt,40,2),("knockdown",knock,104,1)]
W,H=180,116; PX,PY=106,104
gf=[];gd=[]
UP=[0,12,22,12,0]; MOVE={"jump":[0]*5,"jump_forward":[0,7,14,21,26],"jump_back":[26,19,12,5,0]}
for name,sp,pv,reps in order:
    for r in range(reps):
        for i,f in enumerate(sp.frames):
            im=Image.new("RGBA",(W,H),BG); 
            for yy in range(PY,H):
                for xx in range(W): im.putpixel((xx,yy),FL)
            up = UP[i] if name in MOVE else 0; mv = MOVE[name][i] if name in MOVE else 0
            im.alpha_composite(sp.composite(i+1),(PX-pv+mv,PY-GROUND-up))
            gf.append(im.convert("RGB").resize((W*SC,H*SC),Image.NEAREST)); gd.append(f.duration)
gf[0].save("thug_all_moves.gif",save_all=True,append_images=gf[1:],duration=gd,loop=0,disposal=1)

rows=[(n,sp) for n,sp,_,_ in order]
SW=max(sp.w*sp.n_frames for _,sp in rows); sheet=Image.new("RGBA",(SW+4,(96+4)*len(rows)+4),BG)
for r,(n,sp) in enumerate(rows):
    for i in range(sp.n_frames): sheet.alpha_composite(sp.composite(i+1),(2+i*sp.w,4+r*100))
sheet.resize((sheet.width*2,sheet.height*2),Image.NEAREST).convert("RGB").save("thug_all_frames.png")
print("ok", {k:v["frames"] for k,v in ANIMS.items()})
