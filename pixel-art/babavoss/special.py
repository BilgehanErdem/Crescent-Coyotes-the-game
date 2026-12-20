# BabaVoss's special: he takes off his sunglasses and does a giga-chad double-biceps flex. new sheet only;
# build.py (the approved character) is not changed.
import os, math
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"build.py")).read().split("\n")
cut=next(i for i,l in enumerate(src) if l.startswith("GROUND=89"))
exec("\n".join(src[:cut+1]))
GLASSES="on"; CHAD=False
_head=head
EYEW="#f6f2ea"; IRIS="#3a2a22"; BROW="#281e1c"
def head():
    if GLASSES=="on": return _head()
    # same head, eyes instead of the glasses; chad mode: square jaw, one brow up, smirk
    s.ellipse(25+ox,9+oy,39+ox,25+oy,SKIN)
    if CHAD: R(27,20,39,26,SKIN); R(28,27,38,27,SKIN_S); R(39,19,39,26,SKIN_S); px(34,27,BEARD)
    R(25,14,26,19,SKIN_S); pts([(24,16),(24,17)],SKIN); px(24,18,SKIN_S)
    jaw=1 if CHAD else 0
    pts([(26,20),(26,21),(27,22)],BEARD)
    R(29,24+jaw,38,24+jaw,BEARD); R(28,23+jaw,31,23+jaw,BEARD); R(37,23+jaw,39,23+jaw,BEARD); R(32,25+jaw,37,25+jaw,BEARD)
    R(32,20,38,20,BEARD); px(32,21,BEARD); px(38,21,BEARD)
    if CHAD: R(33,21,36,21,LIP); px(37,20,LIP); R(33,22,36,22,SKIN_S)          # closed smirk, one corner up
    else: R(33,21,37,21,TEETH); R(33,22,37,22,LIP)
    pts([(27,20),(28,21),(29,22),(30,22),(27,21),(32,23),(38,22)],STUB)
    pts([(30,24+jaw),(36,24+jaw),(34,25+jaw)],GRB)
    px(35,18,SKIN_S); px(36,19,SKIN_S)
    # eyes
    R(29,16,31,16,EYEW); px(31,16,IRIS); px(30,16,IRIS); R(36,16,38,16,EYEW); px(37,16,IRIS); px(38,16,IRIS)
    if CHAD: R(28,14,32,14,BROW); R(35,13,39,13,BROW); px(35,14,BROW); R(29,17,31,17,SKIN_S); R(36,17,38,17,SKIN_S)
    else: R(28,14,32,14,BROW); R(35,14,39,14,BROW)
    P([(24,14),(24,9),(27,5),(34,4),(39,6),(41,10),(40,12),(37,10),(31,10),(28,12),(27,15),(26,17),(24,17)],HAIR)
    pts([(29,4),(30,3),(31,3),(35,3),(36,3),(37,4),(40,6),(41,8),(42,9),(23,10),(23,11)],HAIR)
    pts([(28,7),(29,6),(30,6),(32,6),(33,5),(34,6),(36,6),(37,7),(38,8),(31,8),(32,8),(35,8)],HAIR_H)
    pts([(25,12),(26,14),(25,15)],GRAY)
HANDS={}
_arm=arm
def arm(sx,sy,al,far,bend=None,front=False):
    r=_arm(sx,sy,al,far,bend,front); HANDS['far' if far else 'near']=r
    if FLEX:   # biceps bulge on the upper arm
        a=math.radians(al); bx,by=sx+6*math.sin(a),sy+6*math.cos(a)
        s.circle(round(bx),round(by-2),4,SLV_S if (far and not front) else SLV,fill=True)
        s.px(round(bx)-1,round(by)-4,RIB)
    return r
FLEX=False
def solve(sx,sy,tx,ty):
    best=None
    for al in range(-180,181,3):
        for bend in range(-170,171,3):
            a=math.radians(al); b=math.radians(al+bend)
            ex,ey=sx+10*math.sin(a),sy+10*math.cos(a); wx,wy=ex+9*math.sin(b),ey+9*math.cos(b)
            cx,cy=wx+4*math.sin(b),wy+4*math.cos(b); d=(cx-tx)**2+(cy-ty)**2
            if best is None or d<best[0]: best=(d,al,bend)
    return best[1],best[2]
def shades(x,y,tilt=0):        # the sunglasses held in the hand / flying
    s.rect(x-6,y-2,x+6,y+2,OUT); s.rect(x-5,y-1,x-1,y+1,GL); s.rect(x+1,y-1,x+5,y+1,GL); s.rect(x-1,y-1,x+1,y-1,GL)
    s.px(x-4,y-1,GL_H); s.px(x+2,y-1,GL_H)
BX=12
s=Sprite(88,96); sp=s
st=dict(near=(-8,4),far=(10,6))
nsh=(NEAR_SH+BX, 30)
seq=[]
# 0: hand goes to the glasses   1: glasses off, eyes show   2: glasses tossed   3-5: double-biceps flex, pulsing
a0=solve(nsh[0],nsh[1],BX+34,15); a1=solve(nsh[0],nsh[1],BX+44,22)
for i in range(6):
    if i: s.add_frame(copy=False)
    if i==0: GLASSES="on"; CHAD=False; FLEX=False; pose(arm_n=a0,arm_f=(10,30),**st); s.set_duration(160)
    if i==1: GLASSES="off"; pose(arm_n=a1,arm_f=(10,30),**st); h=HANDS['near']; shades(h[0],h[1]-3); s.set_duration(170)
    if i==2: pose(arm_n=(60,40),arm_f=(10,30),**st); shades(BX+58,6); s.set_duration(110)
    if i>=3:
        CHAD=True; FLEX=True
        pose(arm_n=(-95,-85),arm_f=(95,85),far_front=True,head_dx=1,breath=(0 if i%2 else -1),**st); FLEX=False
        s.set_duration([160,140,420][i-3])
        if i>=4:
            for x,y in ((BX+12,8),(BX+56,10),(BX+8,40),(BX+60,44)): spark_at(x,y)
export("special",s,32+BX,False)
from PIL import Image
im=Image.new("RGBA",(88*6,96),(58,64,92,255))
for i in range(6): im.alpha_composite(s.composite(i+1),(i*88,0))
im.resize((im.width*3,im.height*3),Image.NEAREST).save("special_check.png")
print(ANIMS["special"])
