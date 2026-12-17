import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats18 import BEATS
import json
def wren(x,y,s=1,**k): return person(x,y,s,hat="#f2b632",coat="#2a8f8a",skin="#f2c9a0",hair="#8a4a26",braids=True,**k)
def cole(x,y,s=1,pot=False,flip=False,rot=0,**k):
    a=person(0,0,1,hat=None if pot else "#6fbf5a",coat="#e0703a",skin="#f2c9a0",hair="#8a4a26",**k)
    if pot: a+=P("M-60 -268 L-54 -350 L54 -350 L60 -268Z","#9aa6bd",5)+R(-68,-276,136,16,"#b9c4d8",8,4)+L(-60,-325,-105,-330,"#1d1a26",16)+L(-60,-325,-105,-330,"#5a6480",8)+P("M-34 -336 L-38 -290",sw=8,s="#e6edf8")
    return G(a,x,y,s,flip,rot)
def dad(x,y,s=1,flip=False,rot=0,snowy=False,smile=False,**k):
    k.setdefault('mood','calm')
    a=person(0,0,1,hat="#d03a3a",hatband="#b02c30",coat="#39508f",skin="#eebf94",pants="#4a3a2c",hair="#5a3420",**k)
    for xx in(-34,34):a+=L(xx,-186,xx,-78,"#7f95d6",5,.6)
    for yy in(-176,-116):a+=L(-50,yy,50,yy,"#7f95d6",5,.6)
    a+=P("M-50 -246 Q-52 -190 0 -184 Q52 -190 50 -246 Q34 -234 18 -238 Q0 -246 -18 -238 Q-34 -234 -50 -246Z","#5a3420",4)
    a+=P("M-24 -228 Q0 -196 24 -228 Q0 -220 -24 -228Z","#fff",4) if smile else (EL(0,-218,10,9,"#5a2230",3) if k['mood']=='shock' else P("M-12 -217 Q0 -209 12 -217",sw=5,s="#f2c9a0"))
    if snowy: a+=''.join(C(a1,b1,r,"#fff",2,"#c3d2e8") for a1,b1,r in((-46,-192,15),(-24,-201,13),(24,-201,13),(46,-192,15),(-26,-332,12),(0,-340,16),(28,-330,12)))
    a+=EL(-26,0,34,16,"#6b4526",4)+EL(26,0,34,16,"#6b4526",4)
    if snowy or smile: a+=''.join(C(a1,b1,r,"#fff",2,"#c3d2e8") for a1,b1,r in((-44,-8,10),(-26,-13,12),(-8,-8,9),(12,-8,9),(28,-13,12),(46,-8,10)))
    return G(a,x,y,s,flip,rot)
def logs(y=800,c="#7a4c2e",c2="#5e3821"):
    o=R(-10,-10,1100,y+10,c2)
    r=random.Random(5)
    for j in range(-10,y,84):
        o+=R(-20,j,1120,80,c,36,5)+L(20,j+22,1060,j+22,"#a06a40",5,.5)
        for _ in range(4):
            q=r.randint(40,1040);o+=EL(q,j+46,22,9,"none",4,c2,.7)
    return o
def floor(y=800,c="#4e2f20"):
    o=R(-10,y,1100,700,c)
    for i in range(-5,12):o+=L(540+i*80,y,540+i*250,1090,"rgba(0,0,0,.3)",4)
    return o+L(-10,y,1090,y,K,7)
def rug(x,y,a=330,b=70):return EL(x,y,a,b,"#b8403c",6)+EL(x,y,a*.78,b*.74,"#f0d9a8",4)+EL(x,y,a*.56,b*.5,"#2f6a7a",4)
def fire(x,y,s=1,low=False):
    o=R(-190,-400,380,400,"#8b8fa3",14,7)
    r=random.Random(2)
    for j in range(5):
        for i in range(5):o+=R(-184+i*76-(j%2)*22,-392+j*78,70,70,r.choice(["#9a9fb4","#7d8197","#8b8fa3"]),16,4)
    o+=P("M-128 0 V-190 Q-128 -290 0 -290 Q128 -290 128 -190 V0Z","#1a1220",7)+R(-225,-430,450,44,"#6b4526",8,6)
    if low:o+=glow(0,-40,150,"glowr")+''.join(C(a,-26,9,"#ff7a3a") for a in(-50,-15,22,55))
    else:
        o+=glow(0,-90,330)+P("M-84 -10 Q-112 -110 -50 -170 Q-46 -120 -20 -130 Q-30 -220 24 -262 Q20 -190 58 -170 Q112 -100 84 -10Z","#ff8a2d",5)+P("M-46 -10 Q-58 -80 -18 -110 Q0 -150 18 -160 Q16 -110 42 -86 Q58 -50 44 -10Z","#ffe27a")
    o+=G(R(-96,-14,192,30,"#7a4c2e",15,5),0,-10,1,rot=7)+G(R(-96,-14,192,30,"#8a5a34",15,5),0,-10,1,rot=-7)
    return G(o,x,y,s)
def door(x,y,s=1,openn=False,face=None):
    o=R(-160,-590,320,590,"#4a2c1c",8,7)
    if openn:o+=R(-134,-564,268,564,"url(#dusk)",0,5)+'<g>'+R(-134,-90,268,90,"url(#snowg)")+'</g>'+P("M134 -564 L230 -520 L230 40 L134 0Z","#9a5f34",6)
    else:
        for i in range(4):o+=R(-134+i*67,-564,67,564,"#9a5f34" if i%2 else "#8a522c",0,5)
        o+=R(-134,-470,268,30,"#3d4152",4,4)+R(-134,-120,268,30,"#3d4152",4,4)
        o+='<clipPath id="dw"><rect x="-76" y="-410" width="152" height="140"/></clipPath>'+R(-76,-410,152,140,"url(#sky)",6,0)
        if face:o+='<g clip-path="url(#dw)">'+face+'</g>'
        o+=R(-76,-410,152,140,"none",6,10,"#4a2c1c")+P("M-70 -275 Q-30 -300 10 -276 Q50 -294 74 -275Z","#fff",0)
        o+=C(102,-240,17,"url(#brass)",5)+R(60,-215,74,20,"url(#brass)",5,4)
    return G(o,x,y,s)
def win(x,y,w=240,h=210,body="",sky="sky"):
    o=R(x-16,y-16,w+32,h+32,"#4a2c1c",6,6)+f'<clipPath id="w{x}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#w{x})">'+R(x,y,w,h,f"url(#{sky})")
    r=random.Random(x);o+=''.join(P(f"M{a} {y+h} l34 -90 l34 90Z","#1c3a3a",3) for a in range(x-10,x+w,58))+R(x,y+h-26,w,30,"#dbe6f5")+body+''.join(C(r.randint(x,x+w),r.randint(y,y+h),4,"#fff",o=.9) for _ in range(26))+'</g>'
    return o+(L(x+w/2,y,x+w/2,y+h,"#4a2c1c",10)+L(x,y+h/2,x+w,y+h/2,"#4a2c1c",10) if not body else "")
def pines(y,n=9,seed=4,c="#16302f",lo=.8,hi=1.4):
    r=random.Random(seed);o=''
    for i in range(n):
        x=i*1080/(n-1)+r.randint(-30,30);s=r.uniform(lo,hi)
        o+=G(R(-12,-30,24,40,"#3a2418",0,4)+P("M-90 -20 L0 -170 L90 -20Z",c,5)+P("M-74 -100 L0 -240 L74 -100Z",c,5)+P("M-54 -180 L0 -300 L54 -180Z",c,5)+P("M-26 -256 L0 -300 L26 -256 Q0 -240 -26 -256Z","#eaf2fc",0)+P("M-44 -114 Q0 -90 44 -114 L24 -150 Q0 -136 -24 -150Z","#eaf2fc",0,o=.8),x,y,s)
    return o
def cabin(x,y,s=1,smoke=True):
    o=R(-230,-250,460,250,"#5e3821",6,7)+''.join(R(-238,-248+j*42,476,38,"#7a4c2e",18,5) for j in range(6))
    o+=R(110,-470,62,130,"#8b8fa3",4,6)+P("M-290 -240 L0 -440 L290 -240Z","#5e3821",7)+P("M-300 -236 L0 -456 L300 -236 Q240 -262 200 -262 Q90 -330 0 -396 Q-90 -330 -200 -262 Q-240 -262 -300 -236Z","#f3f8ff",5)
    if smoke:o+=''.join(C(140+d*16,-500-d*54,20+d*8,"#c9d3e6",o=.6-d*.1) for d in range(5))
    o+=glow(-110,-140,170)+R(-165,-195,110,100,"#ffd25a",4,6)+L(-110,-195,-110,-95,K,6)+L(-165,-145,-55,-145,K,6)+R(50,-200,110,200,"#9a5f34",4,6)+C(138,-100,8,"url(#brass)",3)
    return G(o,x,y,s)
def chair(x,y,s=1):return G(R(-130,-250,260,220,"#3f7a5a",40,7)+R(-160,-130,60,130,"#356a4d",26,7)+R(100,-130,60,130,"#356a4d",26,7)+R(-110,-100,220,80,"#4c906b",20,6),x,y,s)
def sitdad(x,y,s=1,**k):
    # seated: coat + knees forward
    b=dad(0,-20,1,smile=True,snowy=False,pose="hug",**k)
    return G(chair(0,0,1.0)+b,x,y,s)
def mug(x,y,s=1,full=True,steam=True):return G(R(-26,-40,52,50,"#f4ead2",8,5)+P("M26 -30 q24 4 0 28",sw=7)+(EL(0,-40,26,9,"#6b3a20",4)+C(-8,-44,7,"#fff",2)+C(9,-43,7,"#fff",2) if full else '')+''.join(P(f"M{a} -60 q-9 -14 0 -26 t0 -24",sw=5,s="#fff",o=.6) for a in(-10,12) if steam),x,y,s)
def knock(x,y,s=1,n=3):return ''.join(G(P("M0 0 L36 -14 M0 22 L40 22 M0 44 L36 58",sw=10,s="#ffd84a"),x,y,s,flip=f) for f in(False,))
def bubble(x,y,w,t,size=46,tail=0,c="#fff",f="#1d1a26"):
    o=R(x-w/2,y-52,w,100,c,40,6)+(P(f"M{x-20} {y+44} L{x+tail} {y+110} L{x+24} {y+44}Z",c,6)+R(x-30,y+26,64,22,c) if tail is not None else '')
    return o+T(x,y+16,t,size,f,sw=0)
S=[]
# 1 hook split: dad by fire / dad at door window, kids in middle
face=dad(0,-165,.72,mood="shock",snowy=True,look=-3)
b=logs()+floor()+glow(190,640,520)+fire(175,810,.95)+door(870,812,1.12,face=face)+rug(520,960)+knock(1035,470,1,3).replace("M0 0","M0 0")+T(690,200,"KNOCK",62,"#ffd84a",-9,sw=14)+T(920,118,"KNOCK",62,"#ffd84a",6,sw=14)
b+=sitdad(225,1010,1.25,look=4)+wren(560,1025,1.35,pose="ears",mood="shock",look=5)+cole(745,1040,1.08,pose="hug",mood="shock",look=-5)
S.append(b)
# 2 arriving, cabin in snow
b=R(-10,-10,1100,1100,"url(#dusk)")+C(880,170,60,"#fff3c8")+pines(620,10,4)+R(-10,600,1100,500,"url(#snowg)")+P("M-10 640 Q300 570 620 640 T1090 610 V1090 H-10Z","#eaf2fc",0)+cabin(370,735,1.15)
b+=G(R(-190,-110,380,90,"#c4553f",22,7)+P("M-110 -108 L-76 -190 L80 -190 L124 -108Z","#c4553f",7)+R(-72,-176,70,62,"#bfe6ff",6,5)+R(10,-176,70,62,"#bfe6ff",6,5)+C(-110,-20,40,"#2a2a36",7)+C(110,-20,40,"#2a2a36",7)+C(-110,-20,16,"#c9d3e6",4)+C(110,-20,16,"#c9d3e6",4)+C(184,-74,15,"#fff3b0",4)+P("M-90 -192 Q0 -214 96 -192",sw=16,s="#fff"),870,770,1.0)
def can(x,y,s=1):return G(R(-34,-76,68,76,"#c9d3e6",8,5)+R(-34,-58,68,42,"#3a8a5a",0,4)+T(0,-28,"BEANS",17,"#fff",sw=3),x,y,s)
b+=dad(330,1030,1.45,pose="hold",mood="calm")+wren(590,1030,1.2,pose="up",mood="happy")+cole(800,1040,1.0,pose="hold",mood="happy")
b+=R(335,770,170,90,"#c98a4a",6,6)+can(365,775,.95)+can(425,772,.95)+can(482,776,.95)+can(850,905,1)+can(945,1050,1.1)+can(1015,1050,1.1)+can(980,968,1.1)+snow(70,3)
S.append(b)
# 3 dad leaving, secret knock
b=logs()+floor()+door(800,812,1.2,openn=True)+win(90,180)+rug(400,980,300,60)
b+=dad(800,960,1.6,flip=True,pose="point",mood="calm",look=3)+wren(300,1020,1.35,pose="hug",mood="worry",look=5)+cole(130,1030,1.05,pose="hug",mood="sad",look=5)
b+=bubble(400,470,520,"2 SLOW, 3 FAST",54,120)+''.join(C(230+i*100,585,0.001,"#fff") for i in range(2))
b+=G(R(-60,-30,120,20,"#3d4152",6,5)+P("M-56 -12 V30 M56 -12 V30",sw=10)+C(0,4,0.01,"#fff"),0,0,.001)
S.append(b)
# 4 chief of security
b=logs("a" and 800)+floor()+win(90,160,270,240)+door(850,812,1.15)+glow(480,760,460,o=.7)+rug(500,1000)
b+=cole(520,1010,1.75,pot=True,pose="wave",mood="brave",look=3)
b+=G(C(0,0,26,"#ffd84a",5)+T(0,10,"1",26,"#1d1a26",sw=0),552,790,1)
b+=G(L(0,0,0,-360,K,24)+L(0,0,0,-360,"#b98a4a",14)+P("M-46 -350 h92 l14 100 h-120Z","#ffd84a",6)+''.join(L(a,-340,a*1.25,-256,"#b8902c",4) for a in(-28,-8,12,32)),344,1010,1.0,rot=0)
b+=wren(235,1035,1.3,pose="down",mood="happy",look=5)+T(560,220,"SECURITY!",74,"#ffd84a",-5,sw=14)
b+=G(R(-100,-120,200,120,"#8a5a34",8,6)+''.join(L(a,-120,a,0,K,5) for a in(-50,0,50)),850,1050,.9)+mug(820,940,1)+''.join(G(R(-26,-58,52,58,"#c9d3e6",6,5)+R(-26,-44,52,30,"#3a8a5a",0,4),x,942,1) for x in(880,))
S.append(b)
# 5 zombie ranger
b=R(-10,-10,1100,1100,"url(#sky)")+stars(60,400,7)+C(180,170,62,"#fff3c8")+glow(180,170,220,"glowb")+pines(650,11,9,"#0f2426")+R(-10,630,1100,460,"#8ea2c4")+P("M-10 670 Q300 600 620 660 T1090 640 V1090 H-10Z","#b4c5df",0)+pines(760,3,2,"#132e2e",1.2,1.8)
z=zombie(0,0,1,"#6a7a3a",pose="reach",i=2)+EL(0,-292,96,18,"#8a6a3a",5)+P("M-46 -296 Q-44 -362 0 -356 Q44 -362 46 -296Z","#8a6a3a",5)+R(-46,-310,92,16,"#4a3420",0,4)+P("M-34 -170 l8 -14 8 14 14 2 -10 11 3 14 -15 -7 -15 7 3 -14 -10 -11Z","#ffd84a",3)
b+=G(z,560,1010,2.05)
b+=bubble(700,232,620,"LOCK THE DOOR...",56,-70,"#c9f0c0")+bubble(255,480,330,"lock the door",36,90,"#a6cfa4")
b+=zombie(120,830,.85,"#4e6078",i=1)+zombie(975,820,.8,"#75614c",True,i=3)+snow(80,9)
S.append(b)
# 6 dad home hug, dawn through door
b=logs()+floor()+door(560,812,1.35,openn=True)+glow(560,480,520,o=.75)+win(60,190,200,200,sky="dusk")+rug(560,1000,380,70)
b+=dad(560,1010,1.75,snowy=True,pose="up",smile=True)+wren(375,1025,1.35,pose="reach",mood="happy",look=4)+cole(760,1035,1.1,flip=True,pose="reach",mood="happy",look=4)
b+=''.join(P(f"M{x} {y} c-24 -22 -40 -46 -18 -60 c10 -6 18 2 18 10 c0 -8 8 -16 18 -10 c22 14 6 38 -18 60Z","#ff6a8a",5) for x,y in((230,620),(895,600),(960,700)))+snow(30,5,100,800)
S.append(b)
# 7 fire, cocoa
b=logs("a" and 800)+floor()+glow(240,600,700)+fire(250,812,1.25)+win(720,150,260,230)+rug(560,1010,420,70)
b+=sitdad(590,1010,1.65,look=0)+cole(930,1035,1.2,flip=True,pose="hold",mood="happy",look=4)+mug(872,868,1.2)
b+=R(330,960,120,16,"#8a5a34",6,5)+R(340,972,14,70,"#8a5a34",0,4)+R(426,972,14,70,"#8a5a34",0,4)+G(R(-90,-60,180,50,"#7a4c2e",0,0),0,0,.001)
b+=wren(150,1050,1.25,pose="hug",mood="happy",look=5)
S.append(b)
# 8 outside: dad knocking in storm
b=R(-10,-10,1100,1100,"url(#sky)")+pines(560,9,12,"#0f2426")+R(-10,540,1100,560,"#7f93b6")+P("M-10 600 Q300 530 620 590 T1090 560 V1090 H-10Z","#a9bbd8",0)
b+=R(560,90,560,800,"#5e3821",0,7)+''.join(R(545,90+j*84,580,80,"#7a4c2e",34,5) for j in range(10))+P("M470 120 L1090 -60 V60 L500 190Z","#f3f8ff",6)
b+=G(door(0,0,1.22),830,940,1)+glow(830,580,260,o=.8)+R(738,442,184,168,"#ffd25a",6,0,o=.75)+R(738,442,184,168,"none",6,12,"#4a2c1c")+P("M545 930 H1090 V1090 H520Z","#eaf2fc",0)
b+=dad(470,1040,1.85,snowy=True,pose="reach",mood="shock",look=5)
b+=T(655,372,"KNOCK",62,"#ffd84a",-10,sw=14)+T(690,290,"KNOCK",52,"#ffd84a",7,sw=12)+bubble(290,255,520,"It's Dad. Let me in!",41,110)
b+=snow(150,21)+''.join(L(x,y,x-60,y+26,"#fff",4,.55) for x,y in((200,400),(960,220),(120,700),(400,560),(1000,700),(700,180),(80,180)))
S.append(b)
# 9 full cocoa close up, dad smiling eerily
b=logs(1090)+glow(150,700,700,"glowr")+glow(800,200,300,"glowb",.6)
b+=G(chair(0,0,1),640,1330,3.6)+G(dad(0,0,1,smile=True,pose="down",eyes="#fff"),640,1490,4.1)
b+=R(-10,900,1100,200,"#8a5a34",0,8)+L(-10,930,1090,930,"#b07a48",7)+mug(240,900,3.2,steam=False)
b+=T(240,560,"STILL FULL",58,"#ffd84a",-6,sw=14)+P("M240 590 q10 60 0 100",sw=12,s="#ffd84a")+P("M216 664 L240 696 L264 664",sw=12,s="#ffd84a")
S.append(b)
# 10 both say ladybug
b=logs()+floor()+R(-10,-10,555,1100,"#ff7a2d",o=.2)+R(545,-10,555,1100,"#3a78d0",o=.28)+fire(140,812,.85)+door(850,812,1.2,face=dad(0,-145,.8,mood="calm",snowy=True,look=-2))
b+=sitdad(225,1000,1.3,look=4)+wren(560,1035,1.5,pose="ears",mood="shock")
b+=bubble(285,330,440,"LADYBUG",68,-30,"#ffe0b8")+bubble(790,205,440,"LADYBUG",68,40,"#cfe6ff")+L(545,90,545,370,"#fff",8,.85)
b+=G(EL(0,0,46,38,"#e0403a",6)+L(0,-38,0,38,K,6)+C(0,-40,18,K)+''.join(C(a,c,8,K) for a,c in((-20,-10),(20,-10),(-16,16),(16,16))),545,430,1.0)
S.append(b)
# 11 boots closeup with snow, fire
b=R(-10,-10,1100,700,"#5a2f22")+glow(160,320,760,"glowr")+glow(160,330,500)+fire(150,690,1.6)+R(-10,690,1100,400,"#4e2f20")+L(-10,690,1090,690,K,7)+rug(680,960,420,100)
def boot(x):
    o=R(-74,-420,148,200,"#4a3a2c",20,8)+R(-86,-250,172,200,"#8a5a30",26,9)+P("M-86 -80 H86 Q190 -70 196 0 V30 H-92Z","#8a5a30",9)+R(-96,18,296,30,"#2a1c16",10,7)+''.join(P(f"M-40 {y} L44 {y+22} M44 {y} L-40 {y+22}",sw=8,s="#f3cf6b") for y in(-220,-176,-132))
    o+=P("M-104 -240 Q-96 -292 -50 -276 Q-20 -304 12 -278 Q60 -300 100 -244 Q60 -222 20 -236 Q-40 -214 -104 -240Z","#fff",6,"#b9cbe6")+P("M20 -66 Q50 -112 96 -90 Q150 -100 186 -40 Q150 -20 110 -34 Q60 -24 20 -66Z","#fff",6,"#b9cbe6")
    o+=''.join(G(P("M0 -16 V16 M-14 -8 L14 8 M14 -8 L-14 8",sw=4,s="#8fc8ff"),a,c,1) for a,c in((-40,-262),(50,-264),(90,-62),(142,-58)))
    return G(o,x,960,1)
b+=boot(530)+boot(850)+T(640,250,"NEVER MELTED",78,"#cfeeff",-4,sw=16)
b+=G(wren(0,0,1,pose="ears",mood="shock",look=-5),0,0,.001)
S.append(b)
# 12 choice
b=logs()+floor()+fire(150,812,.95,low=True)+R(-10,-10,1100,1100,"#0c1030",o=.35)+glow(150,760,300,"glowr",.8)+door(900,822,.97,face=dad(0,-160,.74,mood="shock",snowy=True,look=-3))+glow(900,500,220,"glowb",.5)
wb=''.join(EL(465+i*27,512+(-9 if i%2 else 9)+abs(i-3)*3,10,6,"#3d4f78") for i in range(7))
b+=G(win(440,434,200,122,body=wb),0,0,1)
b+=sitdad(225,1015,1.2,look=4)+wren(540,1040,1.35,pose="up",mood="shock")+cole(705,1045,1.08,pose="hug",mood="worry",look=-4)
def card(x,n,t,c): return R(x,245,400,165,c,26,8)+T(x+200,314,n,62,"#fff",sw=9)+T(x+200,384,t,46,"#fff",sw=9)
b+=card(110,"1","BY THE FIRE","#c4632a")+card(570,"2","AT THE DOOR","#2f5fae"); S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    o=sys.argv[1]; sheet(S,o+"/sheet.png",4,480)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":"Zombie Outbreak: 6 Days Trapped in a Snowy Cabin","title":"Dad Came Home. Then Dad Knocked.","outro":"Fire Dad or door Dad? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"s.wav"},open(o+"/cabin-dad.json","w"))
