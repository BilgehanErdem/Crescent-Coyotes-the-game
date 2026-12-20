# Wade: built from the ProDuck (kid) rig. Copper hair swept to the side, blue eyes, freckles,
# black jiu-jitsu gi with a white belt over a blue tee, barefoot.
import re
src = open("../produck/build.py").read()
PAL = '''HAIR="#c8743a"; HAIR_H="#e8a060"; HAIR_S="#94502a"; SKIN="#f4ccb0"; SKIN_S="#d6a084"
GI="#24242c"; GI_S="#16161c"; GI_H="#3a3a46"; TEE="#2a5ad0"; BELT="#eeede6"; BELT_S="#b8b6ae"; GOLDP="#e0b830"
SLV=GI_H; SLV_S=GI_S; BODY=GI; BODY_S=GI_S
JN="#2a2a32"; JN_S="#1a1a20"; JN_H="#40404c"
SH="#1a1a22"; SH_H="#f0f0f0"; OUT="#120e18"
IRIS="#3a78c8"; FRK="#d08a62"
L1, L2 = 12, 11
ARM_U, ARM_F = 8, 7
TOP = 4'''
src = re.sub(r'HAIR="#4a3426".*?TOP = 4[^\n]*', PAL, src, flags=re.S)
TORSO = '''def torso():
    P([(24,31),(42,31),(44,34),(44,53),(22,53),(22,34)],GI)             # black gi jacket, a bit roomy
    R(22,34,23,52,GI_S); R(39,36,42,46,GI_H)
    P([(30,31),(36,31),(33,38)],TEE)                                   # blue tee in the V of the lapels
    s.line(28+ox,31+oy,34+ox,44+oy,GI_S); s.line(38+ox,31+oy,34+ox,44+oy,GI_H)   # lapels
    s.line(29+ox,31+oy,35+ox,44+oy,GI_S)
    R(26,36,27,41,GOLDP); px(26,37,GI); px(27,40,GI)                    # gold patch on the lapel
    R(22,46,44,48,BELT); R(22,48,44,48,BELT_S)                          # white belt
    R(22,49,44,53,GI); R(22,52,44,53,GI_S)
    R(32,45,36,49,BELT); px(34,47,BELT_S)                               # knot
    P([(32,49),(34,49),(31,56),(29,56)],BELT); P([(35,49),(37,49),(39,55),(37,55)],BELT_S)
    R(29,55,31,56,"#18181e"); R(37,54,39,55,"#18181e")                  # black bar near the belt ends'''
src = re.sub(r'def torso\(\):.*?\n\ndef head', TORSO+'\n\ndef head', src, flags=re.S)
HEAD = '''def head():
    R(31,23,35,27,SKIN_S)
    s.ellipse(26+ox,10+oy,40+ox,25+oy,SKIN)                             # round face
    R(26,15,27,19,SKIN_S); pts([(25,16),(25,17),(24,16),(24,17)],SKIN); px(25,18,SKIN_S)   # ear
    pts([(30,15),(31,15),(32,15)],HAIR_S); pts([(36,15),(37,15),(38,15)],HAIR_S)           # brows
    px(31,17,"#f4f2ee"); px(32,17,IRIS); px(36,17,IRIS); px(37,17,"#f4f2ee")              # blue eyes
    px(32,16,"#3a2a2a"); px(36,16,"#3a2a2a")
    px(35,19,SKIN_S); px(35,20,SKIN_S)
    R(33,22,37,22,"#c07868"); px(32,21,"#c07868")                       # determined little smile
    pts([(31,19),(33,20),(38,19)],FRK)
    px(29,21,"#f6b8a0"); px(39,21,"#f6b8a0")
    # fluffy copper hair: a puffy mop with a bumpy outline, swept across the forehead
    P([(24,19),(22,14),(22,9),(24,5),(28,2),(34,1),(40,3),(44,7),(45,12),(43,15),(41,16),(39,13),(35,12),(31,11),(28,12),(27,16),(26,19)],HAIR)
    for cx,cy,rr in ((25,7,2),(30,3,2),(36,3,2),(41,5,2),(44,10,2)): s.circle(cx+ox,cy+oy,rr,HAIR,fill=True)
    P([(36,11),(43,12),(44,15),(41,16)],HAIR_S)
    s.line(27+ox,5+oy,36+ox,3+oy,HAIR_H); s.line(29+ox,8+oy,40+ox,7+oy,HAIR_H); px(42,9,HAIR_H); px(25,9,HAIR_H)
    s.line(24+ox,12+oy,25+ox,17+oy,HAIR_S); s.line(31+ox,10+oy,38+ox,11+oy,HAIR_S)'''
src = re.sub(r'def head\(\):.*?\n\ndef spark_at', HEAD+'\n\ndef spark_at', src, flags=re.S)
src = src.replace('character="produck"','character="wade"').replace("produck_","wade_")
open("build.py","w").write(src)
