import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats20 import BEATS
import json
# --- cast: Nia (green beanie, red coat), Sam (orange beanie, blue coat, small), Mrs. Okafor (white cook's cap, cream apron, glasses)
def nia(x,y,s=1,**k): return person(x,y,s,hat="#3aa86a",hatband="#2a8a52",coat="#d8483a",skin="#8d5a3c",pants="#2b2f4a",hair="#2a1a14",**k)
def sam(x,y,s=.8,**k): return person(x,y,s,hat="#ff8a2a",hatband="#e06a1a",coat="#3a7ad0",skin="#8d5a3c",pants="#3a3340",scarf="#ffd84a",**k)
def okafor(x,y,s=1.2,**k): return person(x,y,s,hat="#f4f4f4",hatband="#d8d8e0",coat="#efe6cf",skin="#6b4630",pants="#4a3a5a",glasses=True,scarf="#2a9a8f",**k)
def zom(x,y,s=1,coat="#5b6b5a",goggles=False,ski=False,flip=False,pose="reach",i=0,rot=0,o=1,hat=None):
    z=zombie(0,0,1,coat,pose=pose,i=i,hat=hat)
    if goggles: z+=R(-56,-300,112,34,"#2a2a40",16,4)+R(-46,-296,42,26,"#6ac8ff",12,3)+R(4,-296,42,26,"#6ac8ff",12,3)
    if ski: z+=G(R(-12,-200,24,240,"#e0483a",10,4)+P("M-12 -200 Q0 -230 12 -200",sw=4),70,-40,1,rot=12)
    return G(z,x,y,s,flip,rot,o)
def yellow(x,y,s=1,**k): return zom(x,y,s,"#f2c62a",goggles=True,hat="#f2c62a",**k)
def pines(y,n=9,seed=4,c="#16302f",lo=.8,hi=1.4,x0=0,x1=1080):
    r=random.Random(seed);o=''
    for i in range(n):
        x=x0+i*(x1-x0)/max(1,n-1)+r.randint(-30,30);s=r.uniform(lo,hi)
        o+=G(R(-12,-30,24,40,"#3a2418",0,4)+P("M-90 -20 L0 -170 L90 -20Z",c,5)+P("M-74 -100 L0 -240 L74 -100Z",c,5)+P("M-54 -180 L0 -300 L54 -180Z",c,5)+P("M-26 -256 L0 -300 L26 -256 Q0 -240 -26 -256Z","#eaf2fc",0)+P("M-44 -114 Q0 -90 44 -114 L24 -150 Q0 -136 -24 -150Z","#eaf2fc",0,o=.8),x,y,s)
    return o
def eyes(pts,c="#e8f86a",o=.9):
    return ''.join(glow(x,y,26,"glowb",.35)+C(x-11,y,6,c,o=o)+C(x+11,y,6,c,o=o) for x,y in pts)
def night(moon=(860,140)):
    return R(-10,-10,1100,1100,"url(#sky)")+stars(70,520,7)+C(*moon,50,"#fff3c8")+glow(*moon,200,"glowb",.7)
def peaks(y=520,seed=2):
    return P(f"M-10 {y+60} L140 {y-140} L300 {y-10} L470 {y-230} L640 {y-30} L800 {y-190} L960 {y-40} L1090 {y-120} V{y+200} H-10Z","#3a4a7a",5)+P(f"M420 {y-160} L470 {y-230} L520 {y-160} Q470 {y-180} 420 {y-160}Z M750 {y-130} L800 {y-190} L850 {y-130} Q800 {y-150} 750 {y-130}Z","#eaf2fc")
def slope():
    return P("M-10 1090 L-10 760 Q400 560 1090 330 V1090Z","#dbe6f5",6,"#b4c5df")+P("M-10 1090 L-10 900 Q420 720 1090 520 V1090Z","#eef4fc")
def cable(x1,y1,x2,y2):
    return L(x1,y1,x2,y2,K,7)+L(x1,y1+14,x2,y2+14,"#4a4a5a",4)
def ltower(x,y,h=260):
    return R(x-12,y-h,24,h,"#5a5a6a",4,5)+R(x-70,y-h-10,140,20,"#5a5a6a",6,5)+C(x-56,y-h,10,"#2a2a30",3)+C(x+56,y-h,10,"#2a2a30",3)
def chair(x,y,s=1,rider='',lit=False,swing=0):
    o=C(0,0,12,"#2a2a30",4)+L(0,0,0,150,K,9)+L(0,0,0,150,"#7a7a8a",4)+P("M0 150 L-80 150 Q-90 150 -90 160 L-90 190",sw=9)
    o+=rider+R(-120,180,170,26,"#2f5fae",8,5)+R(-120,110,20,80,"#2f5fae",6,4)+L(-120,236,40,236,K,6)
    if lit:o+=glow(-40,150,160,o=.5)
    return G(o,x,y,s,rot=swing)
def lodge(x,y,s=1,lit=True):
    w="#ffd25a" if lit else "#2a3050"
    o=P("M-260 0 L-260 -200 L0 -420 L260 -200 L260 0Z","#7a4a2c",6)+''.join(L(-250,-y2,250,-y2,"#5a3420",6) for y2 in range(30,200,34))
    o+=P("M-300 -190 L0 -450 L300 -190 L270 -170 L0 -400 L-270 -170Z","#eef4fc",6)+R(-60,-150,120,150,"#4a2a1c",10,6)
    o+=''.join(R(xx,-180,80,90,w,8,5) for xx in(-220,140))+P("M-60 -330 L0 -380 L60 -330 L60 -260 L-60 -260Z",w,5)
    if lit:o+=glow(-180,-130,160,o=.55)+glow(180,-130,160,o=.55)+glow(0,-300,140,o=.5)
    return G(o,x,y,s)
def logwall():
    o=R(-10,-10,1100,1100,"#8a5a34")
    for i,yy in enumerate(range(0,760,62)):o+=R(-10,yy,1100,56,"#9a6a3c",28,5,"#5a3420")+C(1060 if i%2 else 20,yy+28,24,"#c8945a",4,"#5a3420")
    return o
def wfloor(y=780):
    o=R(-10,y,1100,400,"#6a4a30")+''.join(L(-10,yy,1090,yy,"rgba(0,0,0,.25)",4) for yy in range(y+50,1090,60))
    return o+L(-10,y,1090,y,K,7)+EL(540,y+170,330,60,"#a8323c",5)
def window(x,y,w,h,inner):
    cid=f"w{x}{y}"
    return R(x-20,y-20,w+40,h+40,"#4a2a1c",18,6)+f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})">'+inner+'</g>'+R(x,y,w,h,"none",0,8,"#4a2a1c")+L(x+w/2,y,x+w/2,y+h,"#4a2a1c",12)+L(x,y+h/2,x+w,y+h/2,"#4a2a1c",12)
def fireplace(x,y):
    r=random.Random(9);o=R(x-170,y-330,340,330,"#7a7488",14,6)
    for i in range(18):o+=R(x-160+(i%5)*64,y-320+(i//5)*70,58,60,r.choice(["#8a8498","#6a6478","#9a94a8"]),12,3)
    o+=R(x-100,y-200,200,200,"#1a1220",60,6)+glow(x,y-70,190,o=.9)+P(f"M{x-60} {y-10} Q{x-50} {y-120} {x-10} {y-150} Q{x} {y-90} {x+20} {y-160} Q{x+60} {y-90} {x+60} {y-10}Z","#ff8a3a",4)+P(f"M{x-30} {y-10} Q{x-20} {y-80} {x+5} {y-100} Q{x+30} {y-60} {x+30} {y-10}Z","#ffd84a")
    return o+R(x-200,y-350,400,30,"#5a3420",8,6)
def pan(x,y,s=1,rot=0): return G(C(0,0,52,"#2a2a30",6)+C(0,0,36,"#3a3a44")+R(46,-12,130,24,"#5a3a24",10,5),x,y,s,rot=rot)
def cocoa(x,y,s=1): return G(R(-30,-60,60,70,"#e8dcc4",14,5)+P("M30 -46 Q56 -40 30 -10",sw=8)+EL(0,-60,30,8,"#6a3a22",3)+C(-10,-66,8,"#fff",2)+C(8,-64,7,"#fff",2),x,y,s)
def sign(x,y,lines,rot=-4,s=1):
    o=R(-200,-130,400,200,"#f4ead2",16,7)+''.join(T(0,-50+i*70,t,44 if i==0 else 40,"#c4302a" if i==0 else K,sw=0) for i,t in enumerate(lines))
    return G(o,x,y,s,rot=rot)
def clock(x,y,r=70,h=12,m=0):
    return C(x,y,r,"#f4ead2",7)+L(x,y,x+math.sin(math.radians(h*30))*r*.5,y-math.cos(math.radians(h*30))*r*.5,K,9)+L(x,y,x+math.sin(math.radians(m*6))*r*.75,y-math.cos(math.radians(m*6))*r*.75,K,6)+C(x,y,9,K)
def hut(x,y,s=1,waver=False):
    o=R(-120,-150,240,150,"#7a4a2c",8,6)+P("M-150 -140 L0 -240 L150 -140Z","#eef4fc",6)+R(-70,-120,140,90,"#ffd25a",8,5)+glow(0,-80,180,o=.7)
    if waver:o+=f'<clipPath id="hw{x}"><rect x="-70" y="-120" width="140" height="90"/></clipPath><g clip-path="url(#hw{x})">'+person(0,118,.75,hat="#8a5ad0",coat="#2a9a8f",skin="#f0c49c",pose="wave",mood="happy")+'</g>'+R(-70,-120,140,90,"none",8,5)
    return G(o+R(110,-60,40,40,"#c94a3a",6,4),x,y,s)
def cy(x,x1,y1,x2,y2): return y1+(y2-y1)*(x-x1)/(x2-x1)
def card(x,n,t,c): return R(x,190,450,150,c,26,8)+T(x+225,252,n,56,"#fff",sw=9)+T(x+225,316,t,38,"#fff",sw=8)
def bubble(x,y,w,t,size=44,tail=0,c="#fff",f="#1d1a26"):
    o=R(x-w/2,y-52,w,100,c,40,6)+(P(f"M{x-20} {y+44} L{x+tail} {y+110} L{x+24} {y+44}Z",c,6)+R(x-30,y+26,64,22,c) if tail is not None else '')
    return o+T(x,y+16,t,size,f,sw=0)
S=[]
WOODS_EYES=[(150,610),(300,640),(90,700),(250,560)]
# 1 HOOK: night slope, lift bringing a dark rider up, lodge on top, faint eyes in the trees (clue)
b=night()+peaks(470)+slope()+pines(760,5,3,"#16302f",.9,1.3,-40,360)+eyes(WOODS_EYES,o=.55)
b+=cable(-20,980,1100,300)+ltower(330,800,250)+ltower(760,560,250)
b+=lodge(880,520,.75)+chair(520,cy(520,-20,980,1100,300),1.0,zom(-40,200,.55,"#3a3a4a",pose="down",i=1,o=.85))+chair(140,cy(140,-20,980,1100,300),.9)
b+=snow(60,21)+T(600,820,"MIDNIGHT",92,"#ffd84a",-3,sw=18)+clock(130,140,70,12,0)
S.append(b)
# 2 lodge doors barred, sirens in the valley through the window
val=R(0,0,1100,1100,"url(#dusk)")+peaks(520)+''.join(glow(x,560,120,"glowr",.9) for x in(160,420,690))+P("M-10 620 L1090 600 V1100 H-10Z","#2e3a66")
b=logwall()+wfloor()+window(80,90,440,360,val)
b+=R(600,160,380,620,"#5a3420",10,7)+R(620,180,160,580,"#7a4a2c",6,5)+R(800,180,160,580,"#7a4a2c",6,5)+R(570,430,440,50,"#3a2418",10,6)+C(770,470,14,"url(#brass)",4)+C(830,470,14,"url(#brass)",4)
b+=okafor(760,1060,1.35,pose="hold",mood="brave")+nia(280,1060,1.2,pose="hug",mood="worry",look=6)+sam(470,1060,.95,pose="ears",mood="shock",look=6)
b+=bubble(560,620,520,"nobody leaves my kitchen",34,120)+T(300,560,"WEE-OOO",54,"#ff6a5a",-6,sw=12)
S.append(b)
# 3 fireplace, cocoa, Sam's sign
b=logwall()+wfloor()+fireplace(760,780)+R(40,120,300,420,"#5a3420",10,6)+''.join(R(60,140+i*92,260,72,"#7a4a2c",6,4)+''.join(cocoa(90+j*56,206+i*92,.55) for j in range(4)) for i in range(4))
b+=T(190,110,"COCOA CLOSET",40,"#ffd84a",0,sw=10)
b+=sam(420,1060,1.15,pose="up",mood="happy")+sign(420,560,["LODGE RULES","1. NO ZOMBIES"],-5,1.0)+nia(160,1070,1.1,pose="hold",mood="happy",look=4)+cocoa(196,925,.9)+okafor(980,1070,1.0,flip=True,pose="down",mood="happy")
S.append(b)
# 4 midnight: empty chairs moving by themselves
b=night((180,130))+peaks(480)+slope()+cable(-20,1000,1100,250)+ltower(560,760,260)
b+=''.join(chair(x,cy(x,-20,1000,1100,250),.95,swing=w) for x,w in((160,6),(420,-4),(700,5),(960,-6)))
b+=snow(90,5)+T(560,830,"EMPTY",110,"#cfeeff",-3,sw=18)+T(300,420,"CREAK",62,"#ffd84a",-12,sw=14)+T(820,180,"CREAK",50,"#ffd84a",10,sw=12)+clock(920,880,62,12,0)
S.append(b)
# 5 the yellow ski suit zombie faceplants at the top
b=night()+peaks(470)+P("M-10 1090 L-10 700 Q500 620 1090 560 V1090Z","#eef4fc",6,"#b4c5df")+R(640,560,300,40,"#5a5a6a",8,5)+T(790,540,"TOP",40,"#fff",sw=8)
b+=cable(-20,820,1100,360)+chair(820,cy(820,-20,820,1100,360),.9,swing=-12)
b+=yellow(500,820,1.35,rot=-62,pose="up",i=2)+P("M300 860 q40 -50 80 0 M640 800 q30 -40 60 0",sw=8,s="#fff")+snow(80,6)+''.join(C(330+k*40,830-k*12,10+k*3,"#fff",o=.9) for k in range(6))
b+=T(560,230,"FLOMP",120,"#ffd84a",-6,sw=20)
S.append(b)
# 6 at the window: zombie outside, Okafor with the frying pan
out=night()+R(-10,560,1100,600,"#eef4fc")+pines(620,6,8,"#16302f",.8,1.1)+eyes([(200,500),(700,520)],o=.5)+yellow(560,980,1.6,pose="reach",i=0)
b=logwall()+wfloor(820)+window(120,80,840,600,out)
b+=okafor(330,1080,1.5,pose="up",mood="brave")+pan(330,560,1.1,-30)+nia(820,1080,1.15,pose="hug",mood="shock",look=-6)+sam(640,1080,.95,pose="ears",mood="shock",look=-4)
S.append(b)
# 7 one more every night: goggles, one ski, all heading into the trees
b=night((900,120))+peaks(450)+R(-10,600,1100,500,"#eef4fc")+pines(640,6,12,"#122826",1.1,1.5,-60,520)+eyes([(120,420),(260,470),(380,430)],o=.6)
b+=''.join(P(f"M{x} {y} l18 6",sw=10,s="#b4c5df") for x,y in((980,1010),(900,980),(820,960),(740,930),(660,900)))
b+=zom(880,1010,1.0,"#4e6078",goggles=True,flip=True,i=3)+zom(680,920,.85,"#7a5050",ski=True,flip=True,i=5)+yellow(500,840,.7,flip=True,i=4,o=.9)
b+=T(800,230,"ONE MORE",88,"#ffd84a",-4,sw=16)+T(800,330,"EVERY NIGHT",56,"#cfeeff",-4,sw=12)
S.append(b)
# 8 Sam's question: who runs the lift? hut far below
b=night()+peaks(460)+slope()+cable(560,1100,1100,330)+hut(150,1000,.9)+P("M330 880 Q420 760 560 700",sw=8,s="#ffd84a",o=.9)+T(320,780,"THE HUT",52,"#ffd84a",-8,sw=12)
b+=sam(720,1070,1.5,pose="up",mood="shock")+T(560,250,"WHO TURNS",84,"#fff",-3,sw=18)+T(560,360,"IT ON?",110,"#ffd84a",-3,sw=20)+T(920,560,"?",120,"#ff6a6a",10,sw=16)+T(520,560,"?",90,"#ff6a6a",-12,sw=14)
S.append(b)
# 9 binocular view: someone in the hut, waving
view=night((880,170))+R(-10,600,1100,500,"#eef4fc")+pines(640,7,15,"#16302f",.7,1.0)+hut(330,900,2.2,waver=True)+snow(50,4)
b=R(-10,-10,1100,1100,"#08070c")+'<clipPath id="bino"><circle cx="330" cy="520" r="330"/><circle cx="750" cy="520" r="330"/></clipPath><g clip-path="url(#bino)">'+view+'</g>'
b+=C(330,520,330,"none",18,"#1a1a22")+C(750,520,330,"none",18,"#1a1a22")+T(540,1010,"HE'S WAVING",76,"#ffd84a",0,sw=16)
S.append(b)
# 10 first chair: a living rider with a flashlight blinking SOS
b=night()+peaks(480)+slope()+cable(-20,1000,1100,250)
rider=person(-40,212,.62,hat="#8a5ad0",coat="#2a9a8f",skin="#f0c49c",pose="point",mood="brave",scarf="#ff6a8a")
b+=P("M640 700 L1100 330 L1100 650Z","url(#beam)",o=.9)+chair(520,cy(520,-20,1000,1100,250),1.25,rider,lit=True)+glow(660,cy(520,-20,1000,1100,250)+60,90,o=.9)
b+=T(540,190,"\u2022 \u2022 \u2022   \u2014 \u2014 \u2014   \u2022 \u2022 \u2022",72,"#ffd84a",0,sw=14)+T(540,310,"S O S",100,"#fff",0,sw=18)+snow(60,17)
S.append(b)
# 11 the edge of the woods: every zombie that rode up, waiting for the chair
b=night((160,120))+peaks(420)+R(-10,560,1100,600,"#eef4fc")+pines(620,7,22,"#0f2220",1.1,1.5)
b+=crowd([(120,840,.8),(330,820,.75),(560,830,.78),(780,815,.75),(980,840,.8)],seed=31)+yellow(450,960,.95,i=1)+zom(700,980,.95,"#4e6078",goggles=True,i=3,flip=True)+zom(230,990,.95,"#7a5050",ski=True,i=5)
b+=R(-10,-10,1100,1100,"#0c1030",o=.25)+T(540,260,"WAITING",120,"#ffd84a",-3,sw=20)+T(540,380,"FOR THE CHAIR",64,"#cfeeff",-3,sw=14)
S.append(b)
# 12 the choice: chair nearly at the top, Nia in the doorway with a lantern
b=night()+peaks(560)+slope()+cable(-20,1000,1100,420)+chair(980,cy(980,-20,1000,1100,420),1.0,person(-40,212,.62,hat="#8a5ad0",coat="#2a9a8f",skin="#f0c49c",pose="wave",mood="worry",scarf="#ff6a8a"),lit=True)
b+=eyes([(90,880),(220,920),(150,800)],o=.8)+pines(980,3,40,"#0f2220",.8,1.0,-40,260)
b+=okafor(210,1070,1.1,pose="point",mood="worry")+nia(460,1060,1.15,pose="hold",mood="brave")+glow(500,880,140,o=.9)+sam(690,1070,.9,pose="ears",mood="shock",look=-4)
b+=card(70,"1","GRAB THE RIDER","#c4632a")+card(560,"2","WARN THEM","#2f5fae")
S.append(b)
S=[wrap(x) for x in S]
SERIES="Zombie Outbreak: 6 Days Trapped in a Ski Lodge"
TITLE="The Ski Lift Kept Bringing Someone Up"
if __name__=="__main__":
    o=sys.argv[1]; sheet(S,o+"/sheet.png",4,400)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Grab the rider or warn them? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"s.wav"},open(o+"/ski.json","w"))
