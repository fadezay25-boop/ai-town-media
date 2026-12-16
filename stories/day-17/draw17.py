import sys; sys.path.insert(0,'/home/claude/ai-town-media/stories/artkit')
from artkit import *
from beats17 import BEATS
import json
def theo(x,y,s=1,**k): return person(x,y,s,hat="#f08a3c",cap=True,coat="#2f8a6b",skin="#b07a50",hair="#2a1a16",**k)
def bex(x,y,s=1,**k): return person(x,y,s,hat="#eef0f5",hatband="#c9cfe0",coat="#c2387e",skin="#f2c9a0",hair="#23202e",**k)
def maxk(x,y,s=1,flip=False,rot=0,star=True,**k):
    k.setdefault('mood','calm')
    a=person(0,0,1,hat=None,coat="#8fd0ff",skin="#b07a50",pants="#6fb4ea",hair="#3a2418",**k)
    hr=P("M-50 -262 Q-62 -318 -20 -316 Q-10 -338 14 -318 Q62 -322 52 -258 Q36 -292 6 -286 Q-30 -292 -50 -262Z","#3a2418",4)
    st=''.join(P(f"M{sx} {sy-9} l3 6 7 1 -5 5 1 7 -6 -3 -6 3 1 -7 -5 -5 7 -1Z","#ffe27a",1) for sx,sy in((-32,-160),(30,-140),(-28,-112),(34,-100),(-26,-48),(26,-40)))
    so=EL(-26,0,28,13,"#f4f1ea",3)+EL(26,0,28,13,"#f4f1ea",3)
    return G(a+hr+st+so,x,y,s,flip,rot)
def slippers(x,y,s,c="#ff8fb4"): return ''.join(G(EL(0,0,34,16,c,4)+EL(14,-8,16,9,"#fff",2)+C(20,-18,5,K),x+d*s,y,s) for d in(-28,32))
def nz(x,y,s,coat,flip=False,hat=None,slip="#ff8fb4",pose="reach",i=0,rot=0,robe=True):
    b=zombie(0,0,1,coat,pose=pose,hat=hat,i=i)
    if robe:b+=P("M-50 -140 Q0 -120 50 -140",sw=10,s="#fff3c8")+P("M6 -128 l14 44 M-2 -128 l-8 40",sw=8,s="#fff3c8")
    return G(b+slippers(0,4,1,slip),x,y,s,flip,rot)
def wallp(c="#4b4470",c2="#564e80",y=800):
    o=R(-10,-10,1100,y+10,c)
    for i in range(0,1100,90):o+=R(i,-10,45,y+10,c2,0,0,o=.6)
    for i in range(0,1100,90):
        for j in range(60,y-40,120):o+=C(i+22,j+(i//90%2)*50,7,"#ffe9a8",o=.22)
    return o+R(-10,y-34,1100,34,"#2d2850",0,4)
def floor(y=800,c="#5a3b2c"):
    o=R(-10,y,1100,700,c)
    for i in range(-5,12):o+=L(540+i*80,y,540+i*250,1090,"rgba(0,0,0,.28)",4)
    return o+L(-10,y,1090,y,K,6)
def door(x,y,s=1,num="9B",inside=False,chain=0,c="#8a3f3a",openn=False):
    o=R(-150,-560,300,560,"#d8cdb8",6,6)
    if openn:
        o+=R(-126,-536,252,536,"#120f22",0,5)+P("M-126 -536 L-30 -490 L-30 24 L-126 0Z",c,6)+C(-46,-240,11,"url(#brass)",4)
    else:
        o+=R(-126,-536,252,536,c,4,6)
        for a,b,h in((-100,-500,180),(12,-500,180),(-100,-210,180),(12,-210,180)):o+=R(a,b,88,h,"#000",6,0,o=.16)
        o+=C(96,-262,17,"url(#brass)",5)+C(0,-400,13,"#16132a",0)+C(0,-400,13,"none",6,"#f3cf6b")
        if inside:
            o+=R(70,-350,46,18,"url(#brass)",5,3)
            o+=P("M116 -341 q22 40 44 0",sw=7,s="#f3cf6b") if chain==0 else P("M150 -341 q4 60 -4 120",sw=7,s="#f3cf6b")
            o+=R(144,-350,26,18,"url(#brass)",4,3)
        else:o+=T(0,-452,num,44,"#f3cf6b",sw=7)
    return G(o,x,y,s)
def bell(x,y,s=1,ring=True):
    o=R(-26,-46,52,92,"#e8e4da",12,5)+C(0,10,15,"#ffd84a",4)+C(0,-24,9,"#2a3a5a",3)
    if ring:o=glow(0,10,110)+o+''.join(P(f"M{r} {-r*.6+10} Q{r*1.35} 10 {r} {r*.6+10}",sw=8,s="#ffd84a") +P(f"M{-r} {-r*.6+10} Q{-r*1.35} 10 {-r} {r*.6+10}",sw=8,s="#ffd84a") for r in(46,72))
    return G(o,x,y,s)
def clock(x,y,t="3:00",s=1,c="#ff5a4a"): return G(R(-110,-52,220,104,"#16132a",18,6)+T(0,25,t,70,c,sw=0)+R(-80,50,30,16,"#16132a",4)+R(50,50,30,16,"#16132a",4),x,y,s)
def win(x,y,w=240,h=280,moon=True):
    o=R(x-14,y-14,w+28,h+28,"#d8cdb8",6,6)+R(x,y,w,h,"url(#sky)")
    r=random.Random(x);xx=x
    o+=f'<clipPath id="w{x}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#w{x})">'
    while xx<x+w:
        bw=r.randint(40,70);bh=r.randint(60,150);o+=R(xx,y+h-bh,bw,bh,"#1a1f45",0,3)+''.join(R(xx+10,y+h-bh+k,10,12,"#ffd25a") for k in(16,52) if r.random()<.5);xx+=bw
    if moon:o+=C(x+w-60,y+60,28,"#fff3c8")
    o+=''.join(C(r.randint(x,x+w),r.randint(y,y+h),4,"#fff",o=.8) for _ in range(22))+'</g>'
    return o+L(x+w/2,y,x+w/2,y+h,"#d8cdb8",10)+L(x,y+h/2,x+w,y+h/2,"#d8cdb8",10)
def hall(seed=0):
    "corridor in perspective"
    o=R(-10,-10,1100,1100,"#3a3560")+P("M-10 -10 L360 300 L360 640 L-10 1090Z","#4b4478",5)+P("M1090 -10 L720 300 L720 640 L1090 1090Z","#4b4478",5)
    o+=P("M-10 -10 L360 300 L720 300 L1090 -10Z","#2a2648",5)+P("M-10 1090 L360 640 L720 640 L1090 1090Z","#7a2f3a",5)+P("M190 1090 L430 640 L650 640 L890 1090Z","#a8434a",4)
    o+=R(360,300,360,340,"#544c86",0,5)+R(420,380,100,260,"#8d93a8",0,5)+R(540,380,100,260,"#8d93a8",0,5)+T(530,360,"FLOOR 9",30,"#fff3c8",sw=6)
    for a in(0,1):
        f=lambda X:X if a==0 else 1080-X
        o+=P(f"M{f(60)} 330 L{f(190)} 385 L{f(190)} 850 L{f(60)} 1005Z","#8a3f3a",6)+P(f"M{f(255)} 410 L{f(325)} 438 L{f(325)} 684 L{f(255)} 770Z","#8a3f3a",5)+C(f(170),640,11,"url(#brass)",3)+C(f(314),565,7,"url(#brass)",2)
    for yy,rr in((60,70),(190,46),(270,28)):o+=EL(540,yy,rr*1.4,rr*.35,"#fff3c8",4)+glow(540,yy+20,rr*3.4,o=.6)
    return o
Z=["#6f86b8","#b8708a","#7a9a6a","#a88a5a","#8a6ab0","#5a9a9a"];SL=["#ff8fb4","#8fd0ff","#ffd84a","#9be08a"]
S=[]
# 1 hook: hallway, our door with ringing bell, zombies all around
b=wallp("#3d376a","#463f7a",840)+floor(840,"#8a343e")+door(540,845,1.22,"9B")+bell(812,470,1.35)
b+=T(865,290,"DING",70,"#ffd84a",8)+T(905,372,"DONG",70,"#ffd84a",-5)+clock(235,250,"3:00",1.15)
b+=nz(130,1010,1.45,Z[0],pose="reach",slip=SL[0],i=1)+nz(960,1015,1.45,Z[1],True,hat="#5a7a9a",slip=SL[1],i=2)+nz(345,1075,1.2,Z[3],True,slip=SL[2],i=3)+nz(735,1078,1.2,Z[2],slip=SL[3],i=0)
S.append(b)
# 2 locking the door inside
b=wallp()+floor()+door(300,805,1.15,inside=True,chain=0)+win(760,170)+glow(880,620,260)+R(860,560,14,250,"#2c1b1c",0,4)+P("M800 570 L935 570 L905 460 L830 460Z","#ffd25a",5)
b+=R(395,950,0,0,"none")+theo(470,1010,1.4,flip=True,pose="reach",mood="brave",look=3)+bex(700,1015,1.3,pose="hug",mood="worry",look=-4)+maxk(900,1015,.95,pose="down",mood="worry",look=-4)
b+=G(C(0,0,36,"#c98a4a",5)+C(-26,-30,13,"#c98a4a",4)+C(26,-30,13,"#c98a4a",4)+EL(0,50,32,38,"#c98a4a",5)+C(-11,-4,5,K)+C(11,-4,5,K)+EL(0,10,8,5,K),985,920,.95)
S.append(b)
# 3 peephole view (fisheye)
inner=G(hall(),0,0,1)+nz(330,760,.85,Z[1],slip=SL[1],i=2)+nz(700,720,.75,Z[4],True,slip=SL[2],i=0,hat="#9a5a5a")+nz(520,700,.62,Z[2],slip=SL[0],i=3)+nz(830,930,1.25,Z[3],True,slip=SL[3],i=1)+nz(270,950,1.25,Z[0],slip=SL[0],i=2)+nz(560,860,1.0,Z[5],slip=SL[1],i=0)
b=R(-10,-10,1100,1100,"#120f1c")+C(540,560,500,"url(#brass)",10)+'<clipPath id="ph"><circle cx="540" cy="560" r="450"/></clipPath><g clip-path="url(#ph)">'+inner+'</g>'+C(540,560,450,"none",40,"#0b0914",.55)+C(540,560,450,"none",10)+P("M230 330 Q330 190 480 160",sw=16,s="#fff",o=.35)
S.append(b)
# 4 under the bed
b=wallp("#39406e","#424a7e",560)+floor(560,"#4a3024")+win(760,70,230,240)+R(-10,250,1100,290,"#5a78c8",40,7)+''.join(G(R(-40,-40,80,80,c,8,0,o=.5),x,390,1,rot=12) for x,c in((90,"#8fd0ff"),(280,"#ffd84a"),(470,"#ff8fb4"),(660,"#8fd0ff"),(850,"#ffd84a"),(1030,"#ff8fb4")))
b+=R(-10,530,1100,50,"#8a5a34",0,6)+R(-10,580,1100,390,"#0d0b18",0,0,o=.82)+R(60,575,50,420,"#8a5a34",6,6)+R(980,575,50,420,"#8a5a34",6,6)
def peek(x,y,s,h,skin,hair=None,cap=False):
    f=G(person(0,250,1,hat=h,cap=cap,coat="#222",skin=skin,hair=hair,mood="shock",look=4),0,0)
    return f
b+=f'<clipPath id="bd"><rect x="110" y="580" width="870" height="395"/></clipPath><g clip-path="url(#bd)">'+theo(360,1230,1.75,mood="shock",look=5,pose="down")+bex(700,1250,1.75,mood="shock",look=-5,pose="down")+'</g>'
b+=T(205,225,"DING",100,"#ffd84a",-8,sw=18)+T(555,200,"DONG",100,"#ffd84a",6,sw=18)+P("M0 0",sw=1)+clock(905,470,"3:00",.0001)
S.append(b)
# 5 theo at peephole from side + thought: empty spot by the bell
b=wallp(y=860)+R(560,-10,40,1100,"#d8cdb8",0,6)+R(600,-10,490,1100,"#3d376a")+floor(860)+R(600,860,500,240,"#8a343e",0,6)
b+=R(545,230,70,640,"#8a3f3a",4,6)+R(530,478,100,26,"url(#brass)",6,4)+glow(600,490,90,o=.8)
b+=theo(350,900,1.55,pose="reach",mood="shock",look=5,rot=5)+bell(660,480,1.1,ring=False)+EL(700,905,90,22,"#ffd84a",o=.35)+T(712,690,"?",150,"#ffd84a",6,sw=18)
b+=nz(960,760,.8,Z[4],slip=SL[2],i=1)+nz(880,880,.0001,Z[0])+nz(985,950,1.15,Z[1],slip=SL[1],i=2,hat="#5a7a9a")+nz(870,1060,1.1,Z[3],slip=SL[0],i=3)
b+=bex(130,1040,1.25,pose="hug",mood="worry",look=5)
S.append(b)
# 6 morning chain loose + stool clue
b=wallp("#7a6a8a","#86769a")+floor()+glow(820,250,600,o=.7)+door(480,805,1.3,inside=True,chain=1)
b+=glow(672,420,170)+C(672,420,120,"none",10,"#ffd84a")
b+=G(R(-70,-90,140,26,"#e0a050",8,5)+L(-48,-64,-60,0,K,20)+L(48,-64,60,0,K,20)+L(-48,-64,-60,0,"#e0a050",11)+L(48,-64,60,0,"#e0a050",11),560,885,1.1)
b+=theo(215,1040,1.45,pose="point",mood="shock",look=5)+bex(900,1040,1.45,flip=True,pose="wave",mood="worry",look=5)
S.append(b)
# 7 fizzy flakes
b=wallp("#5a4a78","#66558a",720)+floor(720)+win(90,190,230,250,False).replace("url(#sky)","url(#dusk)")+R(610,120,420,230,"#d08a4a",8,6)+L(820,120,820,350,K,5)+C(800,240,9,K)+C(842,240,9,K)+R(610,390,420,14,"#8a5a34",4,5)+''.join(R(640+i*90,330+14,56,46,c,8,4) for i,c in enumerate(("#5ad1ff","#ff8fb4","#ffd84a","#9be08a")))
b+=glow(540,700,420)+theo(230,960,1.45,pose="up",mood="happy",look=4)+bex(540,950,1.45,pose="wave",mood="happy",look=4)
b+=G(maxk(0,0,1,pose="hug",blink=True),845,975,1.4,rot=13)
b+=R(-10,790,1100,60,"#a06a3c",8,6)+R(-10,850,1100,240,"#7a4c30",0,6)
for x in(250,545):b+=glow(x,770,70)+P(f"M{x-75} 745 Q{x-60} 815 {x} 815 Q{x+60} 815 {x+75} 745Z","#5ad1ff",6)+EL(x,745,75,18,"#ff9b3d",5)+''.join(C(x+d,735-abs(d)%17,8,"#ffd84a",3) for d in(-45,-18,10,38))+''.join(C(x+d,700-(d*7)%50,6,"#ffd7a0",2,o=.9) for d in(-34,-6,22,44))
b+=P("M770 745 Q785 815 850 815 Q915 815 930 745Z","#ff8fb4",6)+EL(850,745,80,18,"#ff9b3d",5)
b+=G(R(-60,-170,120,170,"#ffd84a",8,6)+R(-60,-120,120,54,"#c43c3c",0,4)+T(0,-80,"FLAKES",27,"#fff",sw=5),395,800)+G(R(-32,-120,64,120,"#ff7a2d",14,6)+R(-15,-150,30,34,"#ff7a2d",4,5)+R(-17,-162,34,16,"#fff",4,4),690,800)
b+=T(950,470,"Zzz",90,"#cfeeff",-10,sw=14)+T(1005,390,"z",60,"#cfeeff",8)
S.append(b)
# 8 watching laptop
b=wallp("#2c2950","#343060")+floor(780,"#3a261e")+glow(540,600,640,"glowb",.9)
b+=bex(265,900,1.7,pose="ears",mood="shock",look=5)+theo(820,900,1.7,pose="hug",mood="shock",look=-5)
b+=R(-10,850,1100,50,"#a06a3c",0,6)+R(-10,900,1100,200,"#6a4028")
b+=P("M330 850 L370 520 L720 520 L760 850Z","#3a3d4c",8)+P("M330 850 L760 850 L800 900 L290 900Z","#5a5f78",6)+P("M480 690 L540 650 L610 690 L570 730 L500 730Z","#8fd0ff",4)
b+=G(R(-40,-60,80,120,"#e8e4da",16,6)+C(0,-22,20,"#16132a",5)+C(0,-22,8,"#ff5a4a")+C(0,32,14,"#ffd84a",4)+P("M0 60 Q10 110 -60 120 Q-120 130 -160 100",sw=9),930,790,1.15)+R(60,800,44,60,"#3a8a5a",6,5)+R(112,800,44,60,"#3a8a5a",6,5)+R(74,790,16,12,"url(#brass)",0,3)+R(126,790,16,12,"url(#brass)",0,3)
b+=win(400,110,280,240,False).replace('url(#sky)','url(#dusk)')+G(P("M-24 -30 L30 0 L-24 30Z","#fff",6),540,455,1.1)
S.append(b)
# 9 cam footage: door opens, max walks out
b=R(-10,-10,1100,1100,"#24405a")+wallp("#2b4a66","#31546f",800)+floor(800,"#3a5266")+door(420,830,1.3,openn=True,c="#5a6a8a")+glow(460,500,360,"glowb",.8)
b+=maxk(570,955,1.6,pose="reach",blink=True)+nz(960,900,1.35,"#6a8a9a",True,slip="#a8c8d8",i=2)+nz(130,960,1.4,"#5a7a8a",slip="#a8c8d8",i=1)
b+=''.join(R(-10,y,1100,3,"#000",o=.16) for y in range(0,1080,14))
for x,y,a,c in((50,180,1,1),(1030,180,-1,1),(50,1030,1,-1),(1030,1030,-1,-1)):b+=P(f"M{x} {y+c*80} L{x} {y} L{x+a*80} {y}",sw=10,s="#fff")
b+=C(760,90,18,"#ff4a3a",4)+T(800,108,"REC 2:55",54,"#fff",sw=9,anchor="start").replace('x="800"','x="790"')
S.append(b)
# 10 max walking through parted crowd
b=hall()+glow(540,760,420,"glowb",.8)
for x,y,s,c,f,i in((400,690,.6,0,True,1),(680,690,.6,1,False,2),(330,790,.85,2,True,0),(760,790,.85,3,False,3),(225,920,1.15,4,True,2),(860,920,1.15,5,False,1),(95,1070,1.55,1,True,3),(990,1070,1.55,0,False,0)):
    b+=nz(x,y,s,Z[c],f,slip=SL[i],i=i,pose="down" if i%2 else "ears")
b+=maxk(540,985,1.5,pose="reach",blink=True)+T(690,560,"z",60,"#cfeeff",8)+T(735,500,"z",80,"#cfeeff",-6)
S.append(b)
# 11 realisation: split heart loud vs calm, practice walk
b=wallp()+floor()+P("M540 -10 L540 1090",sw=10,s="#fff3c8")+R(-10,-10,550,1100,"#b8323c",o=.28)+R(540,-10,560,1100,"#3a8ad0",o=.25)
def heart(x,y,s,c):return G(P("M0 30 C-70 -20 -44 -74 0 -40 C44 -74 70 -20 0 30Z",c,6),x,y,s)
b+=heart(370,340,2.0,"#ff5a5a")+P("M60 350 h90 l24 -70 l34 140 l30 -100 l18 30 h60",sw=12,s="#fff")+heart(810,340,1.5,"#8fd0ff")+P("M610 480 h120 q30 -22 60 0 h230",sw=12,s="#fff")
b+=P("M60 480 h50 l18 -60 l28 120 l28 -110 l24 90 l26 -100 l22 60 h50 l18 -60 l28 110 l20 -50 h70",sw=10,s="#fff",o=.7)
b+=theo(150,1010,1.35,pose="ears",mood="shock",look=4)+nz(410,1020,1.4,Z[1],True,slip=SL[1],i=2)
b+=theo(660,1000,1.15,pose="reach",mood="calm",blink=True)+maxk(815,1005,.95,pose="reach",blink=True)+bex(965,1000,1.15,pose="reach",mood="calm",blink=True)
S.append(b)
# 12 choice
b=wallp("#3a2f5c","#443868")+floor(800,"#4a3024")+glow(540,620,520,"glowr",.9)+door(540,815,.0001)+G(door(0,0,1,inside=True,chain=0),540,960,.9)
b+=T(165,540,"DING",70,"#ffd84a",-10,sw=12)+T(905,530,"DONG",70,"#ffd84a",9,sw=12)+clock(900,150,"3:00",.95)
b+=theo(230,1040,1.35,pose="reach",mood="shock",look=3)+bex(880,1040,1.35,pose="ears",mood="shock",look=-4)+maxk(385,1050,.98,pose="down",mood="shock",look=0)
def card(x,n,t,c): return R(x,245,380,170,c,26,8)+T(x+190,316,n,62,"#fff",sw=9)+T(x+190,388,t,50,"#fff",sw=9)
b+=card(130,"1","OPEN IT","#2f9a6a")+card(560,"2","STAY QUIET","#c43c3c"); S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    sheet(S,"sheet.png",4,480)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":"Zombie Outbreak: 5 Days Trapped in an Apartment","title":"Our Doorbell Rings Every Night at 3 AM","outro":"Open it or stay quiet? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"s.wav"},open("doorbell.json","w"))
