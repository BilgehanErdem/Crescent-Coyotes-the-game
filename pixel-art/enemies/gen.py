"""Builds every enemy type from the thug build: same rig and move set, own palette, torso and head."""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = open(os.path.join(HERE, "..", "thug", "build.py")).read().split("\n")
HEAD, RIG_A = BASE[:3], BASE[12:73]          # imports | sprite helpers + rig up to torso()
RIG_B = BASE[93:]                            # spark_at() to the end
FACE = '''    R(31,23,35,27,SKIN_S)
    s.ellipse(25+ox,9+oy,39+ox,25+oy,SKIN)
    R(25,14,26,20,SKIN_S); pts([(24,16),(24,17)],SKIN); px(24,18,SKIN_S)
    pts([(29,13),(30,14),(31,14),(32,15)],EYE); pts([(38,13),(37,14),(36,14),(35,15)],EYE)
    px(30,16,"#f0ece4"); px(31,16,EYE); px(36,16,EYE); px(37,16,"#f0ece4")
    px(35,18,SKIN_S); px(36,19,SKIN_S)
    R(32,22,37,22,"#6a3a34"); px(31,23,"#6a3a34"); px(38,23,"#6a3a34")
'''
COMMON = 'OUT="#120e18"; EYE="#1a1418"\n'

E = {}
# ---------------- easy ----------------
E["punk"] = dict(pal='''SKIN="#e2b08a"; SKIN_S="#b8805c"
VEST="#2a2830"; VEST_H="#4a4854"; TEE="#d8d4cc"; MOH="#5ad04a"; MOH_S="#2f8f34"
SLV=SKIN; SLV_S=SKIN_S; BODY="#2a2830"; BODY_S="#18161c"
JN="#6c8cb8"; JN_S="#4c6890"; JN_H="#94b0d4"; SH="#1c1a20"; SH_H="#b03030"
L1, L2 = 14, 14
ARM_U, ARM_F = 9, 9''', torso='''    P([(24,27),(42,27),(44,31),(44,53),(22,53),(22,31)],VEST)
    P([(29,27),(37,27),(36,53),(30,53)],TEE); R(30,36,36,36,"#b8b4ac"); R(30,44,36,44,"#b8b4ac")
    R(22,31,23,52,"#18161c"); R(38,33,41,45,VEST_H)
    pts([(25,30),(27,30),(40,30),(42,30),(26,34),(41,34)],"#c8c8d0")            # studs
    R(22,51,44,53,"#18161c"); R(31,51,35,53,"#c8a030")''', head=FACE+'''    pts([(26,11),(27,10),(37,10),(38,11)],SKIN_S)
    P([(29,10),(29,5),(31,7),(32,1),(34,5),(35,0),(37,5),(38,3),(39,10)],MOH)   # mohawk
    pts([(30,9),(33,8),(36,8),(38,9),(32,4),(35,3)],MOH_S)
    px(24,19,"#e0c040"); px(33,24,SKIN_S)''')

E["hood"] = dict(pal='''SKIN="#d9a67e"; SKIN_S="#b07a56"
HOOD="#c89a2c"; HOOD_S="#94701c"; HOOD_H="#e4bc50"
SLV=HOOD_H; SLV_S=HOOD_S; BODY=HOOD_S; BODY_S="#6a4e12"
JN="#3c3c48"; JN_S="#282832"; JN_H="#585868"; SH="#e8e4dc"; SH_H="#a8a4a0"
L1, L2 = 14, 13
ARM_U, ARM_F = 9, 8''', torso='''    P([(24,27),(42,27),(44,31),(44,53),(22,53),(22,31)],HOOD)
    R(22,31,23,52,HOOD_S); R(22,51,44,53,HOOD_S)
    R(30,40,37,46,HOOD_S); R(31,41,36,41,HOOD)
    pts([(32,30),(32,31),(32,32),(35,30),(35,31),(35,32),(35,33)],"#f0ece0")
    R(38,34,41,44,HOOD_H)''', head='''    R(30,23,36,28,HOOD_S)
    s.ellipse(22+ox,5+oy,41+ox,27+oy,HOOD)                                      # hood up
    P([(22,14),(24,8),(28,5),(26,12),(25,22),(23,20)],HOOD_S)
    s.ellipse(28+ox,10+oy,40+ox,25+oy,"#1e1620")                                # face in shadow
    R(31,16,32,16,"#f6f2e6"); R(36,16,37,16,"#f6f2e6"); px(31,15,"#1e1620")
    pts([(33,21),(34,21),(35,21),(36,22)],"#5a4650")
    pts([(27,7),(30,6),(34,6),(38,8)],HOOD_H)''')

# ---------------- mid ----------------
E["ninja"] = dict(pal='''SKIN="#e2b08a"; SKIN_S="#b8805c"
GI="#2c3458"; GI_S="#1c2240"; GI_H="#465284"; RED="#c8343c"; RED_S="#8c2028"
SLV=GI_H; SLV_S=GI_S; BODY=RED; BODY_S=RED_S
JN="#2c3458"; JN_S="#1c2240"; JN_H="#465284"; SH="#14141c"; SH_H="#3a3a4c"
L1, L2 = 15, 14
ARM_U, ARM_F = 10, 9''', torso='''    P([(25,27),(41,27),(43,31),(43,53),(23,53),(23,31)],GI)
    R(23,31,24,52,GI_S); R(38,33,40,44,GI_H)
    s.line(28+ox,27+oy,34+ox,38+oy,GI_S); s.line(39+ox,27+oy,34+ox,38+oy,GI_S)   # crossed collar
    P([(30,27),(37,27),(34,33)],"#14141c")
    R(23,46,43,48,RED); R(23,48,43,48,RED_S); R(27,48,29,54,RED); px(28,55,RED_S)''', head='''    R(31,23,35,27,GI_S)
    s.ellipse(25+ox,9+oy,39+ox,25+oy,GI)
    R(25,15,26,21,GI_S); pts([(28,8),(32,7),(36,8)],GI_H)
    R(28,14,38,17,SKIN); R(28,17,38,17,SKIN_S)                                   # eye slit
    pts([(29,14),(30,14),(31,15),(38,14),(37,14),(36,15)],EYE)
    px(30,16,"#f0ece4"); px(31,16,EYE); px(36,16,EYE); px(37,16,"#f0ece4")
    R(25,11,39,12,RED); R(25,12,39,12,RED_S)                                     # headband
    pts([(24,12),(23,13),(22,14),(21,16),(23,15),(22,17),(20,18)],RED)''')

E["zombie"] = dict(pal='''SKIN="#93b06c"; SKIN_S="#6c8a50"
SHIRT="#7a6a58"; SHIRT_S="#5a4c3e"; SHIRT_H="#96866e"
SLV=SHIRT_H; SLV_S=SHIRT_S; BODY=SKIN_S; BODY_S="#506a3c"
JN="#4a4658"; JN_S="#34303e"; JN_H="#625e72"; SH="#3a2e26"; SH_H="#5c4a3c"
L1, L2 = 15, 14
ARM_U, ARM_F = 10, 10''', torso='''    P([(24,27),(42,27),(44,31),(44,53),(22,53),(22,31)],SHIRT)
    R(22,31,23,52,SHIRT_S); R(38,33,41,44,SHIRT_H)
    P([(30,27),(37,27),(34,32)],SKIN_S)
    P([(27,38),(31,36),(32,41),(29,44)],SKIN); pts([(28,40),(30,39),(30,42)],SKIN_S)   # torn hole
    pts([(22,53),(24,52),(26,53),(29,52),(31,53),(35,52),(38,53),(41,52),(44,53)],SHIRT_S)
    pts([(25,52),(30,53),(36,53),(40,53),(43,52)],JN)
    R(35,34,36,34,"#c8c0a8"); R(35,38,36,38,"#c8c0a8"); px(34,46,"#c8c0a8")''', head='''    R(31,23,35,27,SKIN_S)
    s.ellipse(25+ox,9+oy,39+ox,25+oy,SKIN)
    R(25,14,26,20,SKIN_S); pts([(24,16),(24,17)],SKIN)
    R(29,15,31,17,"#2a3020"); R(35,15,37,17,"#2a3020")                           # sunken eyes
    R(30,16,31,16,"#f2e86a"); R(36,15,37,16,"#f2e86a"); px(37,16,"#2a3020")
    px(35,19,SKIN_S); px(36,19,SKIN_S)
    R(31,21,38,23,"#2a2028"); pts([(32,21),(34,21),(36,21),(33,23),(37,23)],"#e8e4d0")  # open mouth, teeth
    pts([(28,12),(29,11),(30,12),(27,20),(28,21),(38,12)],SKIN_S)
    P([(25,13),(25,9),(28,6),(33,5),(38,6),(40,10),(38,9),(35,10),(33,8),(31,11),(28,9),(27,13)],"#3c3a34")  # patchy hair
    pts([(26,22),(27,23)],"#506a3c")''')

E["biker"] = dict(pal='''SKIN="#d8a47a"; SKIN_S="#ac7852"
LEA="#2e2c34"; LEA_S="#1a181e"; LEA_H="#56545e"; BAN="#c03a30"; BAN_S="#8a261e"
SLV=LEA_H; SLV_S=LEA_S; BODY=LEA_S; BODY_S="#101014"
JN="#3e5478"; JN_S="#2a3c58"; JN_H="#587298"; SH="#201c1c"; SH_H="#6a6460"
L1, L2 = 15, 15
ARM_U, ARM_F = 10, 9''', torso='''    P([(23,27),(43,27),(45,31),(45,53),(21,53),(21,31)],LEA)
    R(21,31,22,52,LEA_S); R(39,33,42,45,LEA_H)
    P([(30,27),(37,27),(35,36),(33,36)],"#d8d4cc")                               # white tee in the open collar
    P([(27,27),(30,27),(33,37),(30,34)],LEA_H); P([(40,27),(37,27),(35,37),(38,34)],LEA_H)   # lapels
    R(34,37,34,52,"#b8b8c4"); pts([(26,40),(27,40),(41,47),(42,47)],"#b8b8c4")   # zip, studs
    R(21,51,45,53,LEA_S); R(32,51,36,53,"#b8b8c4")''', head='''    R(31,23,35,27,SKIN_S)
    s.ellipse(25+ox,9+oy,39+ox,25+oy,SKIN)
    R(25,14,26,20,SKIN_S); pts([(24,16),(24,17)],SKIN); px(24,18,SKIN_S)
    R(28,15,38,17,"#14141a"); R(33,15,33,15,SKIN); px(29,15,"#5a6a8a"); px(35,15,"#5a6a8a")   # shades
    R(26,15,27,15,"#14141a")
    px(35,19,SKIN_S)
    P([(28,20),(38,20),(38,24),(35,27),(32,27),(29,25)],"#8a8478")               # grey beard
    R(31,20,37,20,"#a8a296"); R(32,22,36,22,"#4a3230"); pts([(30,23),(34,25),(37,23)],"#6a665c")
    P([(24,13),(24,9),(27,6),(34,5),(39,7),(41,11),(41,13)],BAN)                 # bandana
    R(24,12,41,13,BAN_S); pts([(28,8),(32,7),(36,8),(30,10),(35,10),(39,10)],"#f0e8e0")
    pts([(23,13),(22,14),(21,15),(22,16)],BAN)''')

# ---------------- hard ----------------
E["robot"] = dict(pal='''SKIN="#aab4c2"; SKIN_S="#7a8494"
ST="#8a94a6"; ST_S="#5c6678"; ST_H="#c2ccd8"; GLOW="#ff4a3c"; CY="#5ae0e8"
SLV=ST_H; SLV_S=ST_S; BODY="#3a4050"; BODY_S="#262a36"
JN="#6a7488"; JN_S="#4a5264"; JN_H="#98a2b4"; SH="#2e3240"; SH_H="#ff4a3c"
L1, L2 = 15, 15
ARM_U, ARM_F = 10, 10''', torso='''    P([(22,27),(44,27),(46,30),(45,53),(21,53),(20,30)],ST)
    R(20,30,21,52,ST_S); R(40,32,43,46,ST_H)
    R(26,31,40,42,ST_S); R(27,32,39,41,"#2a2e3c")                                # chest panel
    R(29,34,31,35,CY); R(33,34,35,35,"#ffe066"); R(37,34,38,35,GLOW)
    R(29,38,37,38,"#4a5264"); R(29,40,34,40,"#4a5264")
    pts([(23,29),(43,29),(23,50),(43,50)],ST_H)                                  # bolts
    R(21,46,45,47,ST_S); R(21,51,45,53,"#3a4050")''', head='''    R(31,24,35,27,"#3a4050")
    R(25,9,39,24,ST); R(25,9,26,24,ST_S); R(38,10,39,23,ST_H); R(26,8,38,8,ST_H)  # box head
    R(23,14,24,19,ST_S); R(40,14,41,19,ST_S)
    R(28,13,38,17,"#1c1820"); R(31,14,37,16,"#5a1c1c"); R(34,14,37,16,GLOW); px(36,14,"#ffd0c0")   # visor
    pts([(29,20),(31,20),(33,20),(35,20),(37,20),(29,22),(31,22),(33,22),(35,22),(37,22)],"#3a4050")  # grille
    R(32,4,32,7,ST_S); R(31,2,33,4,GLOW); px(32,2,"#ffd0c0")
    pts([(27,10),(37,10)],ST_H)''')

E["wrestler"] = dict(pal='''SKIN="#c98f66"; SKIN_S="#9c6844"
MASK="#6a3aa8"; MASK_S="#48247a"; GOLD="#f0c040"; SUIT="#b8302c"; SUIT_S="#801c1c"
SLV=SKIN; SLV_S=SKIN_S; BODY=GOLD; BODY_S="#a88420"
JN="#6a3aa8"; JN_S="#48247a"; JN_H="#8a5ac8"; SH="#f0c040"; SH_H="#a88420"
L1, L2 = 15, 15
ARM_U, ARM_F = 11, 10''', torso='''    P([(22,27),(44,27),(47,31),(46,53),(20,53),(19,31)],SKIN)                   # huge bare chest
    R(19,31,20,52,SKIN_S); R(33,31,33,40,SKIN_S); R(26,40,40,40,SKIN_S)
    P([(25,27),(29,27),(31,40),(36,40),(38,27),(42,27),(42,53),(25,53)],SUIT)    # singlet
    R(25,41,26,52,SUIT_S); R(39,42,41,52,"#d84a40")
    pts([(33,45),(32,46),(33,46),(34,46),(31,47),(32,47),(33,47),(34,47),(35,47),(32,48),(34,48),(33,44)],GOLD)  # star
    R(20,51,46,53,GOLD); R(20,53,46,53,"#a88420")''', head='''    R(30,23,36,27,SKIN_S)
    s.ellipse(25+ox,8+oy,40+ox,25+oy,MASK)
    R(25,14,26,20,MASK_S); pts([(28,9),(32,8),(36,9)],"#8a5ac8")
    P([(28,13),(32,14),(32,17),(29,17)],GOLD); P([(39,13),(35,14),(35,17),(38,17)],GOLD)   # eye flames
    R(30,15,31,16,"#f0ece4"); px(31,16,EYE); R(36,15,37,16,"#f0ece4"); px(36,16,EYE)
    R(33,9,34,13,GOLD)
    R(31,20,37,23,SKIN); R(32,22,36,22,"#5a2a24"); px(31,23,SKIN_S); px(37,23,SKIN_S)      # mouth opening, scowl
    pts([(30,19),(38,19),(30,24),(38,24)],GOLD)''')

if os.path.exists(os.path.join(HERE,"amca_def.py")): exec(open(os.path.join(HERE,"amca_def.py")).read())
only = sys.argv[1:]
for name, d in E.items():
    if only and name not in only: continue
    out = os.path.join(HERE, name); os.makedirs(out, exist_ok=True)
    src = HEAD + (d["pal"] + "\n" + COMMON).split("\n") + RIG_A + ["def torso():"] + d["torso"].split("\n") + ["", "def head():"] + d["head"].rstrip("\n").split("\n") + [""] + RIG_B
    txt = "\n".join(src).replace('"..", "lib"', '"..", "..", "lib"').replace('"thug"', '"%s"' % name).replace("thug_", name + "_")
    open(os.path.join(out, "build.py"), "w").write(txt)
    r = subprocess.run([sys.executable, "build.py"], cwd=out, capture_output=True, text=True)
    print(name, r.stdout.strip()[:60] or r.stderr.strip()[-600:])
