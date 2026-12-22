import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats23b import BEATS,SERIES,TITLE
import json
# cast: Dani (yellow beanie, red hoodie, braids), Max (small, green beanie, blue coat), Mrs. Lin (gray bun, purple cardigan)
def dani(x,y,s=1.1,**k): return person(x,y,s,hat="#ffd23a",hatband="#e0b020",coat="#d8483a",skin="#8a5a3a",braids=True,hair="#1a1210",**k)
def maxx(x,y,s=.8,**k): return person(x,y,s,hat="#3aa86a",hatband="#2a8a52",coat="#3a7ad0",skin="#8a5a3a",**k)
def lin(x,y,s=1.1,z=False,**k):
    sk="#a9c48f" if z else "#efc9a0"
    return G(C(0,-300,34,"#c8c8d0",4),x,y,s)+person(x,y,s,hat=None,coat="#7a4fa0",skin=sk,hair="#c8c8d0",zombie=z,**k)
def machine(x,y,s=1,kind="dry",num=None,on=False,door_open=False):
    o=R(-90,-230,180,230,"#e8ecf2",14,6)+R(-80,-220,160,36,"#c8d0dc",8,3)+C(50,-202,8,"#ff4a5a" if on else "#7a8494",2)+C(20,-202,8,"#7affb0" if on else "#7a8494",2)
    if door_open:o+=C(0,-95,62,"#1d1a26",6)+EL(-70,-95,30,62,"#c8d0dc",6)
    else:
        o+=C(0,-95,66,"#9aa8b8",6)+C(0,-95,50,"#5a6a8a" if kind=="dry" else "#6ac8ff",4)
        if on:o+=P("M-30 -110 Q0 -70 30 -110 Q0 -130 -30 -80",sw=6,s="#fff",o=.7)
    if num:o+=T(-50,-195,str(num),28,K,sw=0)
    return G(o,x,y,s)
def row(y=760,s=1,start=60,n=6,ons=(),nums=False,openi=None):
    return ''.join(machine(start+i*190*s,y,s,"dry",(i+4) if nums else None,i in ons,openi==i) for i in range(n))
def window(fog=0.0,seed=5,crowd_on=True,writing=None,wipe=None):
    o=R(-10,-10,1100,1100,"#0e1230")+R(40,60,1000,620,"#141a3a",6,10,"#6a6a7a")
    o+=R(40,560,1000,120,"#2a2f48")+''.join(L(x,560,x,680,"#ffd25a",6,.5) for x in(140,940))
    if crowd_on:o+=crowd([(160,640,.55),(330,650,.6),(520,640,.55),(700,650,.6),(880,640,.55),(260,690,.65),(800,690,.65)],seed=seed)
    o+=L(540,60,540,680,"#6a6a7a",10)
    if fog:o+=R(40,60,1000,620,"#c8d0dc",o=fog)
    if wipe:o+=EL(wipe[0],wipe[1],120,90,"#0e1230",o=.0)
    if writing:o+=T(540,380,writing,96,"#eef2f8",-3,stroke="#8a94a8",sw=4)
    return o
def floor(): return R(-10,760,1100,400,"#4a4f6a")+''.join(R(x,760,90,340,"#545a78") for x in range(-10,1100,180))
def sign(x,y,txt,c):return G(R(-90,-40,180,80,"#fff",10,5)+T(0,14,txt,34,c,sw=0)+L(-60,-40,0,-80,K,4)+L(60,-40,0,-80,K,4),x,y,1)
def puppy(x,y,s=1):
    o=EL(0,0,70,46,"#e8c89a",5)+C(60,-40,40,"#e8c89a",5)+EL(36,-70,16,28,"#b08a5a",4)+EL(86,-66,14,26,"#b08a5a",4)+C(52,-46,6,K)+C(76,-46,6,K)+C(92,-30,8,K)+P("M-70 -10 Q-100 -40 -90 -60",sw=10,s="#e8c89a")
    o+=R(-80,10,170,40,"#6ac8ff",16,4,o=.9)
    return G(o,x,y,s)
def card(x,n,t,c): return R(x,200,420,170,c,26,8)+T(x+210,270,n,62,"#fff",sw=9)+T(x+210,342,t,42,"#fff",sw=9)
S=[]
# 1 HOOK: empty laundromat, dryers spinning, nobody inside; Dani folding pajamas
b=R(-10,-10,1100,1100,"#1a2040")+R(-10,-10,1100,100,"#2a3050")+''.join(R(x,20,160,40,"#eef6ff",10,0,o=.7) for x in(100,460,820))
b+=row(560,1,100,5,ons=(0,1,2,3,4))+floor()+R(560,760,480,70,"#8a6a4a",8,5)+R(600,720,110,40,"#ff8fb4",8,4)+R(730,725,110,35,"#9ad0ff",8,4)
b+=dani(440,1075,1.2,pose="hold",mood="shock",look=-5)+T(540,190,"WHIRR WHIRR",58,"#cfeeff",-3,sw=12)+T(860,640,"OPEN 24H",40,"#ffd84a",0,sw=8)
S.append(b)
# 2 driverless bus rolls by, first one steps out; Mrs. Lin flips sign, locks door
b=window(0,7,False)+G(R(-300,-160,600,160,"#f2b632",20,6)+''.join(R(-270+i*120,-140,90,60,"#2a3050",8,4) for i in range(5))+C(-180,10,36,K)+C(180,10,36,K),540,600,.9)
b+=zombie(860,680,.5,i=3)+floor()+sign(240,260,"CLOSED","#c43c3c")+lin(260,1075,1.15,pose="wave",mood="brave")+maxx(660,1075,.85,pose="ears",mood="shock",look=4)+dani(860,1075,1.05,pose="hug",mood="worry",look=-4)
b+=T(560,140,"NO DRIVER",56,"#ffd84a",-3,sw=12)
S.append(b)
# 3 dryers on high, steam rolling, windows fogging
b=window(.55,9)+row(980,.95,80,6,ons=(0,1,2,3,4,5))
b+=''.join(C(x,y,r,"#eef2f8",o=.45) for x,y,r in((120,720,90),(300,700,110),(500,720,90),(700,700,110),(900,720,90),(400,620,80),(800,620,80)))
b+=lin(960,1075,.9,pose="point",mood="brave",flip=True)+T(540,160,"ALL DRYERS ON HIGH",52,"#ffd84a",-2,sw=12)
S.append(b)
# 4 fogged window, shapes swaying, Max draws smiley faces, sleeping on towels
b=window(.82,11)+''.join(G(C(0,0,40,"none",6,"#9aa8b8")+C(-14,-10,5,"#9aa8b8")+C(14,-10,5,"#9aa8b8")+P("M-18 10 Q0 28 18 10",sw=6,s="#9aa8b8"),x,y,1) for x,y in((220,300),(420,380),(760,320)))
b+=floor()+EL(700,930,260,60,"#9ad0ff",5)+EL(700,920,230,44,"#ff8fb4",4)+maxx(300,1075,.95,pose="point",mood="happy",look=-4)+dani(700,930,.6,blink=True,mood="calm",rot=82)
b+=G(R(-50,-70,100,140,"#c43c3c",10,5)+T(0,8,"SNACK",22,"#fff",sw=0),960,1040,1)
S.append(b)
# 5 true fact: window fog droplets diagram
b=R(-10,-10,1100,1100,"#0e1230")+R(80,120,420,560,"#9ad0ff",10,8,"#6a6a7a",o=.9)+''.join(C(110+(i*37)%380,150+(i*53)%500,6+(i%3)*3,"#eef6ff",2,"#6a8ab0") for i in range(60))
b+=P("M620 420 Q700 380 780 420 Q860 460 940 420",sw=14,s="#ff9a5a")+T(780,350,"WARM, WET AIR",42,"#ff9a5a",sw=8)+P("M560 420 L520 420 M540 400 L520 420 L540 440",sw=10,s="#ff9a5a")
b+=T(290,760,"COLD GLASS",48,"#cfeeff",sw=10)+T(540,860,"tiny water droplets",56,"#fff",sw=12)+maxx(940,1075,.9,flip=True,pose="down",mood="happy",look=-4)
S.append(b)
# 6 quarters run out, dryers stop, window clears
b=window(.25,13)+row(980,.95,80,6,ons=(0,))+G(C(0,0,60,"#c8c8d8",6)+C(0,0,44,"#e8e8f0",3)+T(0,16,"25",40,K,sw=0),540,230,1.3)+P("M480 170 L600 290",sw=14,s="#c43c3c")
b+=T(540,90,"NO MORE QUARTERS",52,"#ffd84a",0,sw=12)
S.append(b)
# 7 Mrs. Lin back with bucket of quarters, scratch on her hand
b=R(-10,-10,1100,1100,"#1a2040")+R(600,240,380,520,"#6a6a7a",8,6)+T(790,300,"OFFICE",40,"#fff",sw=0)+floor()
b+=lin(540,1075,1.25,pose="hold",mood="calm",look=-3)+G(P("M-70 -60 L70 -60 L56 40 L-56 40Z","#8a94a8",5)+''.join(C(-40+i*20,-64,14,"#e8e8f0",3) for i in range(5)),570,900,1)
b+=L(470,880,500,860,"#c43c3c",5)+dani(180,1075,1.0,pose="hug",mood="worry",look=6)+R(40,100,480,140,"#fff",26,6)+T(280,160,"just the",42,K,sw=0)+T(280,215,"door hinge",42,K,sw=0)
S.append(b)
# 8 dryer seven thumping, not even on
b=R(-10,-10,1100,1100,"#121630")+row(820,1.3,-30,5)+floor()+glow(540,700,240,"glowb",.4)
b+=G(machine(0,0,1,"dry",7),540,820,1.6)+P("M360 420 l-40 -30 M350 560 l-50 0 M720 420 l40 -30 M730 560 l50 0",sw=10,s="#ffd84a")+T(540,180,"THUMP THUMP",80,"#ffd84a",-3,sw=16)
b+=maxx(140,1075,1.0,pose="ears",mood="shock",look=5)
S.append(b)
# 9 puppy inside the dryer, named Lint
b=R(-10,-10,1100,1100,"#1a2040")+G(machine(0,0,1,"dry",7,door_open=True),540,760,2.2)+puppy(540,560,1.3)+floor()
b+=dani(200,1075,1.0,pose="reach",mood="happy",look=6)+maxx(880,1075,1.0,flip=True,pose="up",mood="happy",look=-5)+T(540,150,"LINT",110,"#ffd84a",-4,sw=18)
S.append(b)
# 10 Mrs. Lin, gray hand, wiping fog away so they can see in
b=window(.75,17)+EL(560,380,170,130,"#0e1230",o=.9)+crowd([(500,560,.6),(640,560,.6)],seed=91)+R(40,60,1000,620,"#c8d0dc",o=.0)
b+=floor()+lin(700,1075,1.3,z=True,pose="reach",flip=True)+dani(160,1075,.95,pose="hug",mood="shock",look=6)+maxx(340,1075,.75,pose="ears",mood="shock",look=6)
b+=T(560,150,"WIPE...",60,"#cfeeff",0,sw=12)
S.append(b)
# 11 choice: LET ME IN written in fog; office or van
b=window(.8,19,True,"LET ME IN")+card(70,"1","THE OFFICE","#2f6a9a")+card(590,"2","THE VAN","#c43c3c")
b+=floor()+row(1000,.8,90,6,ons=(0,2,4))+dani(330,1075,1.0,pose="point",mood="brave",look=4)+maxx(500,1075,.8,pose="hug",mood="worry")+puppy(650,1040,.7)
S.append(b)
# fix 11: cards above the window text
S[-1]=S[-1].replace('<text x="540" y="380"','<text x="540" y="520"')
S=[wrap(x) for x in S]
if __name__=="__main__":
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Office or van? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"/tmp/claude-0/work/b.wav"},open("laundromat.json","w"))
