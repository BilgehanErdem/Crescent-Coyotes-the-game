import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
from pixelstudio import Sprite

HAIR="#3a2a22"; HAIR_H="#5c4436"; HAIR_D="#271b16"; SKIN="#f2c6a6"; SKIN_S="#d09c7c"
PINK="#f7a8c8"; PINK_S="#e08aae"; PINK_H="#fcc6dc"; WHT="#f6f4f2"
JN="#2e2e3a"; JN_S="#1d1d27"; JN_H="#4a4a5e"                       # black leggings
SH="#f4f2f4"; SH_H="#f08ab4"; OUT="#120e18"
FR="#9c8cae"; LENS_H="#d8ecff"; LENS="#e8eefa"; WATCH="#f2c4dc"
L1, L2 = 11, 10                         # the youngest of all: smallest legs
ARM_U, ARM_F = 7, 7
TOP = 6                                 # shorter torso, head sits lower
YELL = False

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
NEAR_SH,  FAR_SH  = 24, 42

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
    sk = SKIN_S if dark else SKIN; sl = PINK_S if dark else PINK
    seg(sx,sy,5,ex,ey,5,sk); seg(ex,ey,5,wx,wy,4,sk)          # bare arm
    s.circle(round(ex),round(ey),2,sk,fill=True)
    mx,my=sx+(ex-sx)*0.6,sy+(ey-sy)*0.6
    seg(sx,sy,7,mx,my,7,sl); s.circle(round(sx),round(sy+1),3,sl,fill=True)   # short pink sleeve
    cx,cy=round(wx+3*math.sin(b)),round(wy+3*math.cos(b))
    if not far:                                                  # pale pink watch
        qx,qy=round(wx-1*math.sin(b)),round(wy-1*math.cos(b)); s.rect(qx-2,qy-1,qx+1,qy+1,WATCH)
    s.rect(cx-2,cy-2,cx+1,cy+1,sk)
    if not dark: s.rect(cx-2,cy+1,cx+1,cy+1,SKIN_S)
    return cx,cy

def torso():
    P([(25,33),(41,33),(43,36),(42,53),(24,53),(23,36)],PINK)        # hot pink t-shirt
    R(23,36,24,52,PINK_S); R(24,52,42,53,PINK_S); R(38,38,41,46,PINK_H)
    R(30,32,36,34,SKIN); px(30,34,PINK); px(36,34,PINK); R(31,35,35,35,PINK_S)   # round neck
    # white cat face on the chest
    C="#ffffff"; CS="#e4dce6"
    pts([(29,39),(30,40),(37,39),(36,40)],C)                                  # ear tips
    R(29,40,37,46,C); R(28,42,38,45,C); R(30,47,36,47,C)                    # head
    px(30,41,"#f7a8c8"); px(36,41,"#f7a8c8")                                # inner ears
    R(30,43,31,44,"#3a2a36"); R(35,43,36,44,"#3a2a36")                      # eyes
    px(30,43,"#ffffff") if False else None
    px(33,45,"#f06a9a")                                                     # nose
    px(32,46,"#3a2a36"); px(34,46,"#3a2a36")                                # mouth
    for y in (44,46): px(26,y,CS); px(27,y,CS); px(39,y,CS); px(40,y,CS)    # whiskers
    R(28,47,38,47,CS)

def hair_back():
    # long straight hair behind the head and shoulders (drawn before the shirt)
    P([(24,10),(41,10),(43,20),(43,34),(40,37),(26,37),(23,34),(23,20)],HAIR_D)
    R(24,28,26,36,HAIR); R(40,26,42,35,HAIR)

def head():
    MOUTH="#a8404c"; TEETH="#fbf8f2"; IRIS="#3a2418"; BROW="#3a2a22"
    R(31,22,35,26,SKIN_S)                                            # neck
    s.ellipse(25+ox,8+oy,40+ox,25+oy,SKIN)                           # round, full cheeks
    R(25,14,26,19,SKIN_S); pts([(24,16),(24,17)],SKIN); px(24,18,SKIN_S)
    px(28,20,"#f6a8a0"); px(29,20,"#f6a8a0"); px(38,20,"#f6a8a0")   # rosy cheeks
    R(28,12,31,12,BROW); R(35,12,38,12,BROW)
    R(29,14,31,16,"#ffffff"); R(30,14,31,16,IRIS); px(30,14,"#7a5a44")          # big eyes
    R(35,14,37,16,"#ffffff"); R(36,14,37,16,IRIS); px(36,14,"#7a5a44")
    # thin round glasses
    for x0 in (28,34):                                               # thin round prescription glasses
        R(x0+1,12,x0+3,12,FR); R(x0+1,18,x0+3,18,FR); R(x0,13,x0,17,FR); R(x0+4,13,x0+4,17,FR)
        px(x0+1,13,LENS_H); px(x0+3,17,LENS_H)
    px(33,14,FR); R(26,14,27,14,FR)
    px(34,19,SKIN_S)
    if YELL:
        R(32,20,36,23,"#6a2a34"); R(33,22,35,23,"#e87a90"); px(32,20,SKIN); px(36,20,SKIN); px(32,23,SKIN); px(36,23,SKIN)
    else:
        R(32,21,36,21,"#c46a76"); px(31,20,"#c46a76"); px(37,20,"#c46a76")   # soft closed smile
    # hair on top: side parting, falling straight on both sides of the face
    P([(24,18),(24,9),(27,5),(33,3),(39,5),(42,9),(42,18),(40,12),(37,9),(33,8),(30,9),(27,11),(26,16)],HAIR)
    pts([(29,5),(31,4),(34,4),(37,5),(39,7)],HAIR_H)
    s.line(33+ox,4+oy,36+ox,8+oy,HAIR_D)
    R(23,16,24,26,HAIR); R(41,15,42,24,HAIR)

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
    if not far_front: arm(FAR_SH+shx,30+TOP+b2,arm_f[0],True,bend=arm_f[1])
    tip_f=leg(FAR_HIP+hipx,hy,far[0],far[1],True,light=kick)
    s.rect(25+hipx,hy-1,41+hipx,hy+3,JN)
    tip_n=leg(NEAR_HIP+hipx,hy,near[0],near[1],False)
    ox=shx+head_dx; oy=b2+TOP; hair_back(); oy=b2; ox=shx
    torso()
    ox=shx+head_dx; oy=b2+TOP; head(); oy=b2; ox=shx
    nf=arm(NEAR_SH+shx+reach,30+TOP+b2,arm_n[0],False,bend=arm_n[1])
    fist=None
    if far_front: fist=arm(FAR_SH+shx,30+TOP+b2,arm_f[0],True,bend=arm_f[1],front=True)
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

json.dump(dict(character="pinkluna", facing="right", note="flip the sprite horizontally to face left", combos=dict(punch=["punch","punch","punch","punch_finisher"],kick=["kick","kick","kick","kick_finisher"]),
               animations=ANIMS), open("pinkluna_manifest.json","w"), indent=1)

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
gf[0].save("pinkluna_all_moves.gif",save_all=True,append_images=gf[1:],duration=gd,loop=0,disposal=1)

rows=[(n,sp) for n,sp,_,_ in order]
SW=max(sp.w*sp.n_frames for _,sp in rows); sheet=Image.new("RGBA",(SW+4,(96+4)*len(rows)+4),BG)
for r,(n,sp) in enumerate(rows):
    for i in range(sp.n_frames): sheet.alpha_composite(sp.composite(i+1),(2+i*sp.w,4+r*100))
sheet.resize((sheet.width*2,sheet.height*2),Image.NEAREST).convert("RGB").save("pinkluna_all_frames.png")
print("ok", {k:v["frames"] for k,v in ANIMS.items()})
