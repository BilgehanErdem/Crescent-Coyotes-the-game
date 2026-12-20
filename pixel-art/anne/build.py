import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
from pixelstudio import Sprite

HAIR="#7a4a30"; HAIR_H="#b07a4a"; HAIR_S="#553220"; SKIN="#f0c4a2"; SKIN_S="#d49a78"
PUR="#6b3f73"; PUR_S="#4f2c57"; PUR_H="#8d5f96"; YEL="#e0b83a"; YEL_S="#b08a24"
SLV="#7d4f87"; SLV_S="#5a3463"; BODY=PUR_S; BODY_S="#3c2143"
JN="#6f9fd0"; JN_S="#5078a8"; JN_H="#9cc0e6"
SH="#5c4c60"; SH_H="#e8e4dc"; OUT="#120e18"
LIP="#c8606a"; TEETH="#f8f6f0"; EYE="#2a1c18"; EYEW="#f6f2ea"; BLUSH="#e8a08c"
L1, L2 = 14, 13
ARM_U, ARM_F = 9, 8                    # shorter arms to match                         # shorter legs: she stands about 4 px lower than BabaVoss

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
NEAR_HIP, FAR_HIP = 30, 35               # facing right: the leg on screen-left is nearer to the camera
NEAR_SH,  FAR_SH  = 23, 43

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
    seg(hx,hy,8,kx,ky,7,base); seg(kx,ky,7,ax,ay,6,base)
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
    seg(sx,sy,6,ex,ey,6,c); seg(ex,ey,6,wx,wy,5,c)
    s.circle(round(ex),round(ey),2,c,fill=True); s.circle(round(sx),round(sy+1),3,c,fill=True)
    wx,wy=wx-0.5*math.sin(b),wy-0.5*math.cos(b)
    seg(wx-1.5*math.sin(b),wy-1.5*math.cos(b),7,wx+1.5*math.sin(b),wy+1.5*math.cos(b),7,BODY_S if dark else BODY)
    cx,cy=round(wx+4*math.sin(b)),round(wy+4*math.cos(b))
    s.rect(cx-2,cy-2,cx+2,cy+2,SKIN_S if dark else SKIN)
    if not dark: s.rect(cx-2,cy+2,cx+2,cy+2,SKIN_S)
    return cx,cy

def torso():
    R(20,35,24,49,YEL); R(20,35,20,49,YEL_S); R(20,49,24,49,YEL_S)       # backpack behind her
    P([(26,27),(40,27),(42,30),(41,40),(40,46),(41,52),(25,52),(26,46),(25,40),(24,30)],PUR)   # fitted jacket with a waist
    for y in (33,38,43,48): R(26,y,40,y,PUR_S)
    for y in (30,35,40,45): R(36,y,39,y,PUR_H)
    R(25,31,25,39,PUR_S); R(26,41,26,50,PUR_S)
    P([(31,27),(37,27),(36,52),(32,52)],"#2f5a3c"); R(34,30,34,50,"#3d7350")   # open over the green sweatshirt
    R(31,28,31,52,PUR_S); R(37,28,37,52,PUR_H)
    R(28,25,30,28,PUR); R(38,25,39,28,PUR); R(31,26,37,28,"#2f5a3c")
    R(25,51,41,53,PUR_S)
    R(27,28,28,38,YEL); px(27,39,YEL_S); px(28,39,YEL_S)

def head():
    ROOT="#6e4c32"; MID="#a67c4c"; END="#d6ad6e"; IRIS="#4f86b8"; LID="#3a261c"; ROSE="#d2607a"; ROSE_L="#eea0ac"
    # hair behind: long, wavy, widening below the ear, lighter toward the ends
    P([(23,11),(27,11),(28,24),(28,38),(20,38),(19,30),(20,22),(22,16)],MID)
    pts([(19,27),(18,31),(18,34),(19,36),(21,39),(23,39),(26,39),(28,39)],MID)
    pts([(20,35),(21,36),(22,35),(23,37),(24,36),(25,38),(26,36),(27,37),(28,35),(19,34),(21,39),(24,39),(27,39),(22,32),(25,33),(20,37),(22,38),(26,38)],END)
    pts([(21,24),(22,28),(24,22),(25,27),(23,31),(26,20)],ROOT)
    P([(40,12),(42,13),(43,22),(43,33),(40,34),(40,24)],MID)                       # far side of the hair
    pts([(44,28),(44,31),(43,34),(41,35)],MID); pts([(41,31),(42,32),(43,31),(40,33),(42,34),(44,31)],END)
    s.ellipse(25+ox,5+oy,41+ox,22+oy,MID)                                           # hair mass behind the head
    R(38,20,40,31,MID)
    R(31,22,36,27,SKIN_S)                                                           # neck, so the jaw reads as a jaw
    # face: wide at the forehead, tapering to a small chin
    P([(27,10),(37,10),(39,13),(39,18),(38,21),(36,23),(34,24),(32,24),(29,22),(27,19),(26,15)],SKIN)
    R(26,14,27,18,SKIN_S); px(28,20,SKIN_S); px(29,21,SKIN_S)
    R(29,13,31,13,ROOT); px(28,14,ROOT); R(35,13,37,13,ROOT); px(38,14,ROOT)
    R(29,15,31,15,LID); px(28,15,LID); px(29,16,EYEW); px(30,16,IRIS); px(31,16,LID)
    R(35,15,37,15,LID); px(38,15,LID); px(35,16,EYEW); px(36,16,IRIS); px(37,16,LID)
    px(29,18,"#f4b8a8"); px(38,18,"#f4b8a8")
    px(34,18,SKIN_S); px(35,18,SKIN_S)                                                # nose
    R(33,20,35,20,ROSE); px(32,19,ROSE); px(36,19,ROSE); R(33,21,35,21,ROSE_L)        # small smile, corners up
    # hair on top: swept back from a high forehead, darker at the roots
    P([(25,15),(25,9),(28,6),(33,5),(38,6),(41,10),(41,13),(39,10),(35,8),(30,9),(28,11),(27,15)],ROOT)
    pts([(29,6),(31,5),(34,5),(36,6),(39,8),(26,10),(26,13)],MID)
    pts([(30,7),(33,6),(36,7),(38,8),(27,9),(26,12),(40,11),(41,15),(41,20),(23,15),(22,20),(23,25)],END)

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
    s.rect(26+hipx,hy,39+hipx,hy+4,JN)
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

json.dump(dict(character="anne", facing="right", note="flip the sprite horizontally to face left", combos=dict(punch=["punch","punch","punch","punch_finisher"],kick=["kick","kick","kick","kick_finisher"]),
               animations=ANIMS), open("anne_manifest.json","w"), indent=1)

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
gf[0].save("anne_all_moves.gif",save_all=True,append_images=gf[1:],duration=gd,loop=0,disposal=1)

rows=[(n,sp) for n,sp,_,_ in order]
SW=max(sp.w*sp.n_frames for _,sp in rows); sheet=Image.new("RGBA",(SW+4,(96+4)*len(rows)+4),BG)
for r,(n,sp) in enumerate(rows):
    for i in range(sp.n_frames): sheet.alpha_composite(sp.composite(i+1),(2+i*sp.w,4+r*100))
sheet.resize((sheet.width*2,sheet.height*2),Image.NEAREST).convert("RGB").save("anne_all_frames.png")
print("ok", {k:v["frames"] for k,v in ANIMS.items()})
