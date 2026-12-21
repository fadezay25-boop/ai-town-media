import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats22a import BEATS
import json
# cast: Mina (pink beanie, teal hoodie, braids), Theo (green beanie, red coat, glasses), Gus the night guard (blue cap, gray uniform, mustache)
def mina(x,y,s=1,**k): return person(x,y,s,hat="#ff6fa8",hatband="#e0508a",coat="#2fb3a8",skin="#e8b48a",braids=True,hair="#3a2216",**k)
def theo(x,y,s=1.1,**k): return person(x,y,s,hat="#3aa86a",hatband="#2a8a52",coat="#d8483a",skin="#e8b48a",glasses=True,**k)
def gus(x,y,s=1.2,z=False,**k): return person(x,y,s,hat="#2f4f8a",cap=True,coat="#8a8f9a",skin="#a9c48f" if z else "#c98d5e",mustache="#4a4a4a",pants="#4a4f5a",zombie=z,**k)
def flashlight(x,y,rot=0,beam=True,s=1):
    o=R(-60,-18,80,36,"#3a3d4c",10,5)+P("M20 -18 L52 -32 L52 32 L20 18Z","#5a5f78",5)+EL(52,0,10,32,"#fff6c8",4)
    if beam:o+=P("M52 -30 L520 -200 L520 200 L52 30Z","#fff6c8",o=.22)
    return G(o,x,y,s,rot=rot)
def domesky(seed=4,n=140):
    o=R(-10,-10,1100,1100,"#0a0c24")+P("M-10 760 Q540 -260 1090 760Z","#121640")+stars(n,740,seed)
    o+=P("M-10 760 Q540 -260 1090 760",sw=10,s="#2a2f60")
    return o
def seats(y=820,rows=3):
    o=''
    for r in range(rows):
        yy=y+r*90;o+=R(-10,yy+40,1100,70,"#241a2e")
        for x in range(-40+(r%2)*60,1100,120):o+=R(x,yy,100,70,"#6a2f4a",22,5)+R(x+8,yy+44,84,30,"#4a1f34",10,3)
    return o
def starball(x,y,s=1,on=True):
    o=L(0,0,0,-220,"#6a6a7a",22)+R(-90,-10,180,40,"#3a3d4c",10,5)
    o+=G(C(-110,0,70,"#2a2d3c",6)+C(110,0,70,"#2a2d3c",6)+R(-110,-26,220,52,"#4a4f60",14,6),0,-250,1,rot=-14)
    for a,b in((-130,-280),(-90,-300),(-150,-240),(90,-320),(130,-300),(70,-280)):o+=C(a,b,8,"#ffe9a8" if on else "#555",2)
    if on:o+=glow(-110,-270,120,"glowb",.8)+glow(110,-300,120,"glowb",.8)
    return G(o,x,y,s)
def lobby_glass(hands=True,seed=5):
    o=R(-10,-10,1100,1100,"#1a2040")+R(60,120,960,620,"#25305a",0,8,"#9aa0b8")
    for x in(300,540,780):o+=L(x,120,x,740,"#9aa0b8",10)
    o+=crowd([(150,700,.8),(400,690,.85),(640,700,.8),(880,690,.85),(280,740,.9),(760,745,.9)],seed=seed)
    o+=R(60,120,960,620,"#9ad0ff",o=.18)
    if hands:
        r=random.Random(seed)
        for _ in range(16):
            hx,hy=r.randint(90,990),r.randint(260,640)
            o+=G(EL(0,0,22,28,"#cfe8d0",o=.55)+''.join(EL(dx,-34,6,14,"#cfe8d0",o=.55) for dx in(-16,-6,6,16)),hx,hy,1,rot=r.randint(-20,20))
    return o+R(-10,740,1100,400,"#3a3550")+''.join(L(x,740,540+(x-540)*2,1100,"rgba(0,0,0,.25)",4) for x in range(-200,1300,140))
def giftshelf(x,y,s=1):
    o=R(0,0,300,420,"#7a4a2a",8,6)
    for i in range(4):
        yy=20+i*100;o+=R(10,yy+80,280,12,"#4a2a18")
        for j in range(5):
            c=["#cfe2f5","#ffd84a","#ff8fb4","#9ad0ff","#e8e2d0"][(i+j)%5];o+=R(20+j*54,yy+18,44,62,c,6,4)+C(42+j*54,yy+44,9,"#ff6a8a" if (i+j)%2 else "#6ac8ff",2)
    return G(o,x,y,s)
def building(x,y,s=1,lit=True):
    w="#ffd25a" if lit else "#2a3050"
    o=R(-300,-200,600,200,"#cfc6d8",10,6)+P("M-240 -200 A240 240 0 0 1 240 -200Z","#e8e2f0",6)+P("M-240 -200 A240 240 0 0 1 240 -200",sw=4,s="#9a94b0")
    o+=R(-60,-130,120,130,"#9ad0ff",6,6)+L(0,-130,0,0,K,5)+''.join(R(xx,-150,70,60,w,6,4) for xx in(-250,-160,90,180))
    o+=T(0,-250,"PLANETARIUM",34,"#3a3550",sw=0)
    return G(o,x,y,s)
def garage(x,y,w=520,h=380):
    o=R(x,y-h,w,h,"#5a5a6a",6,6)
    for k in range(1,4):o+=R(x,y-h+k*h/4-18,w,22,"#3a3a4a")
    return o
def hatch(x,y,s=1,open_=False,lad_h=480):
    o=R(-120,-30,240,60,"#6a6a7a",8,6)+R(-100,-20,200,40,"#4a4f60",6,4)+C(80,0,10,"#c8c8d8",3)
    lad=''.join(L(-50,yy,50,yy,"#9a9aaa",8) for yy in range(60,lad_h,60))+L(-50,40,-50,lad_h,"#9a9aaa",10)+L(50,40,50,lad_h,"#9a9aaa",10)
    return G(o+lad,x,y,s)
def monitor(x,y,w,h,inner,cid):
    return R(x-20,y-20,w+40,h+40,"#2a2d3c",18,6)+f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})">'+inner+R(x,y,w,h,"#7affb0",o=.12)+''.join(L(x,yy,x+w,yy,"#000",2,.25) for yy in range(int(y),int(y+h),10))+'</g>'
def night(moon=(860,140)): return R(-10,-10,1100,1100,"url(#sky)")+stars(70,520,7)+C(*moon,50,"#fff3c8")+glow(*moon,200,"glowb",.7)
def card(x,n,t,c): return R(x,250,400,160,c,26,8)+T(x+200,318,n,62,"#fff",sw=9)+T(x+200,388,t,44,"#fff",sw=9)
S=[]
# 1 HOOK: dome, stars swirling by themselves, Mina & Theo look up. clue: a constellation already shaped like an arrow
b=domesky(4)+''.join(P(f"M{540+r*math.cos(math.radians(a))} {420+r*.45*math.sin(math.radians(a))} A{r} {r*.45} 0 0 1 {540+r*math.cos(math.radians(a+40))} {420+r*.45*math.sin(math.radians(a+40))}",sw=5,s="#cfeeff",o=.5) for r,a in((300,200),(400,260),(220,330),(460,20)))
b+=''.join(C(x,y,9,"#fff3c8",2)+glow(x,y,40,"glowb",.8) for x,y in((520,200),(560,160),(600,200),(560,240),(560,290)))+P("M520 200 L560 160 L600 200 M560 160 L560 290",sw=4,s="#fff3c8",o=.8)
b+=seats(780,3)+starball(540,800,.9)+mina(250,1075,1.25,pose="point",mood="shock",look=-4)+theo(830,1075,1.2,flip=True,pose="ears",mood="worry",look=-5)
S.append(b)
# 2 sirens outside, Gus pulls them into the dome
b=R(-10,-10,1100,1100,"url(#dusk)")+stars(30,300,6)+''.join(glow(x,860,130,"glowr",.9) for x in(80,1000))+P("M-10 1090 L-10 760 Q540 700 1090 760 V1090Z","#2a3050",6)
b+=building(540,800,1.2)+G(R(-70,-150,140,150,"#ffd25a",6,0)+glow(0,-70,140,o=.7),540,800,1.2)
b+=gus(540,990,1.3,pose="wave",mood="brave")+mina(300,1060,.95,pose="up",mood="shock",walk=8)+theo(800,1060,1.0,flip=True,pose="up",mood="shock",walk=8)
b+=T(200,300,"WEE-OOO",70,"#ff6a5a",-8,sw=14)+T(880,260,"INSIDE!",80,"#ffd84a",6,sw=14)
S.append(b)
# 3 lobby glass covered in hands, gift shop
b=lobby_glass(True,5)+giftshelf(720,560,.9)+T(860,540,"GIFTS",40,"#ffd84a",sw=8)
b+=mina(230,1075,1.15,pose="hug",mood="worry",look=-5)+theo(470,1075,1.1,pose="hold",mood="worry",look=-4)+G(R(-30,-40,60,80,"#cfe2f5",8,4)+T(0,10,"ICE",18,K,sw=0),505,920,1)
S.append(b)
# 4 Gus aims projector out back window; fake moon on garage wall, crowd follows
b=night((900,100))+P("M-10 1090 L-10 820 H1090 V1090Z","#2a2f48")+garage(520,800,540,420)+C(790,560,110,"#fff3c8",6)+glow(790,560,260,"glow",.9)+''.join(C(790+a,560+c,r,"#e8dcb0") for a,c,r in((-30,-30,22),(40,20,16),(-10,50,12)))
b+=crowd([(560,900,.55),(680,880,.5),(820,900,.55),(960,890,.52),(620,960,.6),(900,960,.6)],seed=11)
b+=R(-10,-10,420,1100,"#1a1830")+R(40,200,320,420,"#0a0c24",10,8,"#6a6a7a")+P("M360 400 L780 470 L780 650 L360 470Z","#fff6c8",o=.25)
b+=starball(260,1000,.75)+gus(150,1075,1.05,pose="point",mood="brave",flip=False)+T(540,170,"FOLLOW THE MOON",56,"#ffd84a",-3,sw=12)
S.append(b)
# 5 cozy: sleeping under the Milky Way, freeze dried strawberries
b=domesky(9,200)+P("M-10 520 Q300 200 540 260 Q800 320 1090 120",sw=120,s="#cfeeff",o=.13)+P("M-10 520 Q300 200 540 260 Q800 320 1090 120",sw=50,s="#fff",o=.12)
b+=R(-10,760,1100,400,"#2a1f3a")+EL(540,900,420,90,"#5a3a6a",6)+EL(540,890,380,70,"#7a4f90")
b+=mina(420,900,.85,blink=True,mood="calm",rot=-80)+theo(700,900,.85,blink=True,mood="calm",rot=80,flip=True)
b+=G(R(-50,-60,100,120,"#ff8fb4",10,5)+T(0,10,"BERRY",20,K,sw=0)+''.join(C(dx,-80,12,"#ff4a6a",3) for dx in(-20,0,20)),860,960,1)+T(220,1010,"z z z",60,"#cfeeff",-8,sw=10)
S.append(b)
# 6 blackout: dark dome, only eyes, doors rattle
b=R(-10,-10,1100,1100,"#04040c")+P("M-10 760 Q540 -260 1090 760",sw=6,s="#1a1d3a")+R(780,420,240,420,"#0c0c18",6,6,"#2a2a40")+L(900,420,900,840,"#2a2a40",6)
b+=''.join(C(x,y,7,"#f6f6ee")+C(x+26,y,7,"#f6f6ee") for x,y in((800,520),(940,560),(860,640)))
b+=P("M770 400 l-30 -30 M760 470 l-40 0 M1030 400 l30 -30",sw=8,s="#ffd84a")+T(540,260,"RATTLE",110,"#ffd84a",-5,sw=18)
b+=G(C(0,-250,52,"#1a1a24")+C(-19,-252,12,"#fff",3)+C(19,-252,12,"#fff",3)+C(-17,-250,5,K)+C(21,-250,5,K),250,1060,1.3)+G(C(0,-250,52,"#1a1a24")+R(-30,-200,60,20,"#1a1a24")+C(-19,-252,12,"#fff",3)+C(19,-252,12,"#fff",3)+C(-17,-250,5,K)+C(21,-250,5,K),430,1080,1.2)
S.append(b)
# 7 Gus heads down basement stairs with flashlight
b=R(-10,-10,1100,1100,"#1a1424")+''.join(R(140+i*70,380+i*70,800-i*70,70,"#3a2f40",0,5) for i in range(9))+R(-10,-10,240,1100,"#120e1c")
b+=G(R(-60,-80,120,80,"#5a6a5a",8,5)+''.join(L(-40+k*20,-60,-40+k*20,-20,"#2a2a2a",4) for k in range(5))+T(0,-90,"GEN",26,"#ffd84a",sw=6),880,980,1.2)
b+=gus(560,760,1.0,pose="hold",mood="brave",look=4)+flashlight(600,630,30,True,.8)
b+=R(40,180,380,140,"#fff",26,6)+T(230,240,"lock the dome",40,K,sw=0)+T(230,295,"behind me",40,K,sw=0)
b+=mina(160,1075,.9,pose="reach",mood="sad",look=6)
S.append(b)
# 8 projector turns on by itself: arrow constellation pointing at roof hatch
b=domesky(13,120)+hatch(540,40,1,lad_h=170)
pts=[(540,250),(450,350),(630,350),(540,350),(540,450),(540,550)]
b+=''.join(C(x,y,12,"#fff3c8",2)+glow(x,y,50,"glowb",.9) for x,y in pts)+P("M450 350 L540 250 L630 350 M540 250 L540 550",sw=6,s="#fff3c8")
b+=seats(820,3)+starball(540,840,.85,True)+P("M540 590 L520 450 L560 450Z","#cfeeff",o=.3)
b+=theo(220,1075,1.15,pose="point",mood="shock",look=4)+mina(880,1075,1.05,flip=True,pose="hug",mood="shock",look=-4)+T(880,560,"ON BY ITSELF",44,"#ffd84a",4,sw=10)
S.append(b)
# 9 true fact: winter solstice, longest night, Earth tilt diagram
b=R(-10,-10,1100,1100,"#0e1230")+stars(60,1080,21)+C(180,420,90,"#ffd84a",6)+glow(180,420,240,"glow",.9)
b+=G(C(0,0,120,"#3a7ad0",6)+P("M-120 0 A120 120 0 0 1 120 0Z","#000",o=.0)+P("M-90 -60 Q-40 -80 -10 -50 Q20 -20 60 -40 Q80 -10 50 20 Q0 40 -50 20Z","#3aa86a",4)+P("M0 -120 A120 120 0 0 1 0 120Z","#000",o=.45)+L(0,-170,0,170,"#fff",6),640,420,1,rot=23)
b+=T(640,250,"23.4°",44,"#fff",sw=8)+T(540,640,"LONGEST NIGHT",86,"#cfeeff",-2,sw=16)+T(540,725,"about 15 hours of dark",48,"#fff",sw=10)
b+=theo(880,1075,.95,flip=True,pose="point",mood="calm",look=-4)+mina(160,1075,.85,pose="down",mood="worry",look=5)
S.append(b)
# 10 roof SOS light blinking, seen through dome slit
b=night((140,120))+R(-10,700,1100,400,"#2a2f48")+P("M120 700 A420 420 0 0 1 960 700Z","#cfc6d8",8)+R(500,280,80,420,"#0a0c24",4,5)
b+=C(780,330,22,"#fff6c8",4)+glow(780,330,180,"glow",1)+T(780,240,"• • •  — — —  • • •",44,"#fff6c8",sw=8)
b+=T(540,560,"S O S",130,"#ffd84a",-3,sw=20)+mina(240,1075,1.0,pose="point",mood="shock",look=5)+theo(420,1075,1.0,pose="ears",mood="worry",look=5)
S.append(b)
# 11 control room monitor: gray uniform climbing basement stairs, flashlight on
cam=R(0,0,1100,1100,"#2a2f2a")+''.join(R(80+i*60,560-i*50,700,50,"#4a524a",0,4) for i in range(8))+gus(520,620,1.0,z=True,pose="reach")+flashlight(560,470,-20,True,.7)
b=R(-10,-10,1100,1100,"#14121e")+R(-10,820,1100,400,"#2a2438")+monitor(170,120,740,560,G(cam,0,0,.68),"camA")+T(260,170,"CAM 4",34,"#7affb0",sw=0)+C(860,160,12,"#ff3a4a")
b+=''.join(R(x,840,120,60,"#3a3d4c",10,4) for x in(60,240,780,920))+mina(400,1075,1.0,pose="hug",mood="shock",look=-4)+theo(680,1075,1.05,flip=True,pose="ears",mood="shock",look=-4)
S.append(b)
# 12 choice: hatch ladder vs dome
b=domesky(31,140)+hatch(540,40,1)+P("M540 80 L490 30 L590 30Z","#fff6c8",o=.5)+glow(540,40,160,"glow",.8)
b+=seats(820,3)+card(90,"1","THE ROOF","#2f9a6a")+card(590,"2","STAY PUT","#c43c3c")
b+=mina(250,1075,1.15,pose="point",mood="brave",look=4)+theo(830,1075,1.15,flip=True,pose="hug",mood="worry",look=-4)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":"Zombie Outbreak: 8 Days Trapped in a Planetarium","title":"The Ceiling Stars Started Moving on Their Own","outro":"Roof or stay? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"a.wav"},open("planetarium.json","w"))
    open("a.txt","w").write(" ".join(t for _,t in BEATS))
