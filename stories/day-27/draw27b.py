import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats27b import BEATS,SERIES,TITLE
import json,random
# cast: Nia (orange beanie, green coat), Kai (red cap, blue puffer), Miss Gloria (driver: teal cap, navy uniform, glasses, gray hair)
def nia(x,y,s=.95,**k): return person(x,y,s,hat="#ff8a2a",hatband="#d0601a",coat="#3a9a6a",skin="#7a4a30",braids=True,hair="#1a1010",**k)
def kai(x,y,s=.72,**k): return person(x,y,s,hat="#e0383a",cap=True,coat="#3a7ae0",skin="#7a4a30",**k)
def gloria(x,y,s=1.05,**k):
    o=person(0,0,1,hat="#2a9a9a",cap=True,coat="#24305a",skin="#e8c0a0",glasses=True,hair="#c8c8d0",**k)+T(0,-120,"DRIVER",20,"#ffd84a",sw=0)
    return G(o,x,y,s)
def bus(x,y,s=1,rot=0,lights=False,snowy=0):
    o=R(-420,-300,840,280,"#ffb02a",40,7)+R(-420,-120,840,40,"#e0383a",0,0)+R(-420,-300,840,280,"none",40,7)
    o+=''.join(R(-380+i*130,-260,110,100,"#1c2238",10,5) for i in range(6))+R(330,-260,70,200,"#9fc8e8",8,5)+T(-100,-40,"ROUTE 9",40,"#fff",sw=0)
    o+=C(-260,-10,56,K)+C(-260,-10,24,"#8a8f9a")+C(260,-10,56,K)+C(260,-10,24,"#8a8f9a")
    if lights:o+=glow(430,-90,200,o=.9)+C(410,-80,20,"#fff3b0",4)
    else:o+=C(410,-80,18,"#5a5a60",4)
    if snowy:o+=P("M-440 -300 Q-200 -360 0 -320 Q200 -380 440 -300 L440 -200 Q0 -240 -440 -200Z","#f4f8ff",4)+P(f"M-470 40 Q-200 {-snowy} 0 -60 Q200 {-snowy} 470 40Z","#f4f8ff",4)
    return G(o,x,y,s,rot=rot)
def street(top=640): return R(-10,-10,1100,top+20,"url(#sky)")+stars(30,top-200,7)+''.join(R(x,top-h,150,h,"#24203a",4,4)+''.join(R(x+20+i*45,top-h+30,25,30,"#ffd84a",3,0,o=.6) for i in range(3)) for x,h in((20,260),(220,340),(720,300),(900,240)))+R(-10,top,1100,1100-top,"#dbe6f5")
def interior(dim=True):
    o=R(-10,-10,1100,1100,"#1e2a44" if dim else "#3a3350")+''.join(R(40+i*350,120,300,260,"#bcd0ea" if dim else "#1c2238",16,6) for i in range(3))
    o+=R(-10,700,1100,400,"#2a2d3c")+''.join(R(60+i*330,520,240,240,"#3a6ab0",30,6)+R(60+i*330,520,240,50,"#2a4a8a",20,5) for i in range(3))+L(0,80,1080,80,"#c8cdd6",10)
    return o
def card(x,n,t,c): return R(x,190,440,170,c,26,8)+T(x+220,262,n,62,"#fff",sw=9)+T(x+220,334,t,34,"#fff",sw=9)
def plow(x,y,s=1,light=True):
    o=R(-160,-200,260,160,"#ff8a2a",16,6)+R(-120,-180,120,80,"#cfeeff",8,4)+R(100,-120,180,80,"#ff8a2a",10,6)+P("M-260 -150 L-170 -150 L-170 -20 L-300 -20Z","#c8cdd6",6)+C(-80,-20,50,K)+C(170,-20,50,K)
    if light:o=glow(-40,-240,220,"glowr",o=.9)+o+C(-40,-220,22,"#ffb02a",4)
    return G(o,x,y,s)
S=[]
# 1 last bus home swerves into the snowbank
b=street(640)+snow(60,3,0,1080)+bus(540,880,1.0,rot=-8)+P("M700 900 Q900 760 1100 820 L1100 1100 L640 1100Z","#f4f8ff",5)+T(540,220,"THE LAST BUS HOME",56,"#ffd84a",-2,sw=12)
b+=P("M120 1000 q100 -40 200 -20 M140 1040 q120 -30 240 -10",sw=6,s="#9aa8c0")+T(220,470,"SWERVE",54,"#ff6a5a",-10,sw=11)
S.append(b)
# 2 inside: Miss Gloria kills the lights, crowd on the road
b=R(-10,-10,1100,1100,"#151a2c")+R(60,140,960,420,"#24305a",20,6)+R(80,160,920,380,"#3a4a7a",14,4)+R(80,420,920,120,"#dbe6f5",0,0)+crowd([(260,520,.32),(420,530,.34),(600,520,.32),(780,530,.33)],seed=61)
b+=C(820,690,110,"none",22,"#2a2d3c")+gloria(820,1080,1.0,pose="hold",mood="worry",look=-12,flip=True)+T(300,680,"NOBODY MOVE",64,"#ffd84a",-3,sw=12)
b+=nia(220,1080,.75,pose="hug",mood="shock",look=10)+kai(400,1080,.7,pose="ears",mood="shock",look=10)
S.append(b)
# 3 snow over every window, blue and dim; the rule
b=interior(True)+''.join(P(f"M{40+i*350} {300+(i%2)*30} q80 -40 150 0 t150 -10 L{340+i*350} 380 L{40+i*350} 380Z","#f4f8ff",0) for i in range(3))
b+=R(-10,-10,1100,1100,"#2a5aaa",o=.18)+T(540,470,"THEY FOLLOW LIGHT",62,"#ffd84a",-2,sw=12)+P("M540 500 v0",sw=0)
b+=nia(330,1070,.85,pose="hold",mood="calm",look=8)+kai(500,1070,.7,pose="down",mood="worry",look=8)+gloria(800,1070,.95,pose="hug",mood="calm",flip=True)
S.append(b)
# 4 Kai's game lights up; a hand wipes the window
b=interior(True)+R(-10,-10,1100,1100,"#0a1022",o=.45)+R(390,140,300,260,"#9ab0d0",16,6)+P("M430 220 q60 -30 120 10 q60 30 100 -10 L650 360 L430 360Z","#4a5a7a",0)
b+=G(P("M0 0 q-20 -60 10 -90 l20 -10 l14 30 l14 -40 l14 40 l14 -30 l10 60 q0 40 -40 60Z","#a9c48f",5),500,330,1.2)
b+=kai(540,1070,.95,pose="hold",mood="shock",look=0)+glow(540,880,260,"glowb",o=.95)+R(490,860,100,60,"#cfeeff",10,5)+T(540,620,"ONE BRIGHT SCREEN",52,"#cfeeff",0,sw=11)
S.append(b)
# 5 coat over the screen, hold your breath
b=interior(True)+R(-10,-10,1100,1100,"#0a1022",o=.4)+gloria(560,1070,1.05,pose="reach",mood="brave",look=-8,flip=True)
b+=kai(300,1070,.7,pose="hold",mood="shock",look=10)+P("M200 900 Q300 840 420 880 L430 990 Q300 1010 210 980Z","#24305a",6)+L(240,920,400,910,"#3a4a7a",5)+nia(840,1070,.85,pose="hug",mood="worry",flip=True,look=-10)+T(540,230,"SHHH",110,"#cfeeff",-4,sw=16)+T(540,470,"DON'T BREATHE",50,"#ffd84a",0,sw=11)
S.append(b)
# 6 shopping-bag food
b=interior(False)+R(180,560,720,60,"#5a3b2c",8,5)
b+=G(P("M-50 -60 Q-70 -110 -30 -110 Q0 -140 30 -110 Q70 -110 50 -60 L60 40 L-60 40Z","#c8803a",5)+C(-18,-80,7,K)+C(18,-80,7,K)+P("M-16 -60 Q0 -48 16 -60",sw=4)+L(-40,-10,40,-10,"#fff",6),300,540)
b+=''.join(C(470+i*70,520,34,"#ff9a2a",5)+P(f"M{470+i*70} 486 l8 -14",sw=4,s="#3ac06a") for i in range(3))+R(680,420,200,130,"#e0383a",20,6)+R(680,450,200,26,"#ffd84a",0,0)+T(780,410,"GRANDMA",30,"#fff",sw=7)
b+=nia(200,1070,.85,pose="hold",mood="happy",look=10)+kai(420,1070,.7,pose="hold",mood="happy")+gloria(860,1070,1.0,pose="wave",mood="happy",flip=True)+T(540,230,"GRANDMA WILL UNDERSTAND",44,"#ffd84a",-2,sw=10)
S.append(b)
# 7 cold night, breath clouds, she sings
b=interior(True)+R(-10,-10,1100,1100,"#0a1022",o=.5)+snow(25,11,0,1080)
b+=gloria(620,1070,1.05,pose="hug",mood="calm",look=-6)+G(R(-90,-260,180,200,"#3a6ab0",40,6)+C(0,-250,44,"#7a4a30",4)+P("M-18 -250 Q-10 -242 -2 -250 M2 -250 Q10 -242 18 -250",sw=4),520,1000,.8)
b+=''.join(EL(x,y,40,24,"#fff",o=.6) for x,y in((560,700),(600,660),(250,720)))+''.join(T(x,y,"♪",60,"#ffd84a",r,sw=8) for x,y,r in((760,560,10),(840,480,-10),(700,450,5)))
b+=nia(230,1070,.85,pose="hug",mood="sad",look=10)+T(540,230,"SO COLD",80,"#cfeeff",-3,sw=13)
S.append(b)
# 8 a snowplow on the hill, the crowd turns
b=R(-10,-10,1100,700,"url(#sky)")+stars(40,400,8)+P("M-10 700 Q300 420 700 520 T1090 560 L1090 1090 L-10 1090Z","#dbe6f5",0)+plow(760,560,.8)
b+=crowd([(160,1000,.5),(330,990,.48),(500,1010,.5),(680,1000,.5)],seed=73)+T(300,230,"AN ENGINE",60,"#ffd84a",-4,sw=12)+T(800,300,"RUMBLE",44,"#ffb02a",6,sw=10)
S.append(b)
# 9 'it didn't slide'
b=interior(True)+R(-10,-10,1100,1100,"#0a1022",o=.35)+glow(540,620,300,o=.25)
b+=nia(320,1070,1.0,pose="hold",mood="worry",look=12)+gloria(740,1070,1.1,pose="down",mood="sad",flip=True,look=-10)+T(540,250,"IT DIDN'T SLIDE",70,"#ff6a5a",-2,sw=13)
S.append(b)
# 10 she buried it on purpose; flashes the headlights twice
b=street(600)+snow(40,21,0,1080)+bus(420,900,.8,lights=True,snowy=180)+plow(950,560,.45)
b+=T(560,230,"ON PURPOSE",70,"#ffd84a",-3,sw=13)+T(820,700,"FLASH",48,"#fff3b0",-6,sw=10)+T(860,770,"FLASH",48,"#fff3b0",-6,sw=10)
S.append(b)
# 11 choice: plow outside, so is the crowd
b=street(600)+snow(40,31,0,1080)+plow(860,800,.8)+crowd([(560,880,.42),(680,900,.44),(420,910,.42)],seed=83)
b+=card(70,"1","RUN FOR IT","#2f6a9a")+card(570,"2","FLASH LIGHTS","#c43c3c")
b+=nia(150,1080,.85,pose="point",mood="brave")+kai(300,1080,.65,pose="hug",mood="worry")
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Run for it or flash the lights? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("city-bus.json","w"))
