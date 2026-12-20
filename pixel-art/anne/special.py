# Anne's special: she points up and wags her finger ("Grounded!"). uses the rig from build.py
import os, sys, math
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"build.py")).read().split("\n")
cut=next(i for i,l in enumerate(src) if l.startswith("GROUND=89"))
exec("\n".join(src[:cut+1]))
HANDS=[]
_arm=arm
def arm(sx,sy,al,far,bend=None,front=False):
    r=_arm(sx,sy,al,far,bend,front)
    if far: HANDS.append((r,math.radians(al+(bend if bend is not None else 14+max(0,al)*.7))))
    return r
def finger(tilt):
    """index finger at the front edge of the fist, tilted for the wag, plus small motion marks"""
    (cx,cy),b=HANDS[-1]
    ang=math.radians(tilt); bx,by=cx+1,cy-2
    P_=[(round(bx+math.sin(ang)*k),round(by-math.cos(ang)*k)) for k in range(6)]
    for x,y in P_: s.rect(x-1,y-1,x+1,y+1,OUT)
    s.rect(cx-2,cy-2,cx+2,cy+2,SKIN); s.rect(cx-2,cy+2,cx+2,cy+2,SKIN_S); s.px(cx-2,cy-1,SKIN_S)   # fist again, thumb line
    for x,y in P_[1:]: s.px(x,y,SKIN)
    tx,ty=P_[-1]; d=-1 if tilt>0 else 1                       # motion marks on the side it came from
    for k in range(3): s.px(tx+d*3,ty+k,"#f6f2ea"); s.px(tx+d*5,ty+1+k,"#c8c4dc")
FRONT=False; BX=8
s=Sprite(80,96); sp=s
seq=[(dict(lean=1,near=(-6,2),far=(8,4),arm_f=(80,70),arm_n=(-30,115),far_front=True),None,140),
     (dict(lean=3,near=(-8,2),far=(8,4),arm_f=(110,65),arm_n=(-30,115),far_front=True,head_dx=1),-28,110),
     (dict(lean=3,near=(-8,2),far=(8,4),arm_f=(110,65),arm_n=(-30,115),far_front=True,head_dx=1),28,110),
     (dict(lean=3,near=(-8,2),far=(8,4),arm_f=(110,65),arm_n=(-30,115),far_front=True,head_dx=1),-28,110),
     (dict(lean=4,near=(-8,2),far=(8,4),arm_f=(110,65),arm_n=(-30,115),far_front=True,head_dx=1),28,110),
     (dict(lean=4,near=(-8,2),far=(8,4),arm_f=(110,65),arm_n=(-30,115),far_front=True,head_dx=1),-28,260)]
for i,(kw,tilt,ms) in enumerate(seq):
    if i: s.add_frame(copy=False)
    pose(**kw); s.set_duration(ms)
    if tilt is not None: finger(tilt)
export("special",s,40,False)
print(ANIMS["special"])
from PIL import Image
im=Image.new("RGBA",(80*6,96),(58,64,92,255))
for i in range(6): im.alpha_composite(s.composite(i+1),(i*80,0))
im.resize((im.width*4,im.height*4),Image.NEAREST).save("special_check.png")
