import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats26a import BEATS,SERIES,TITLE
import json,random
# cast: Theo (green beanie, red hoodie), June (white beanie, red GUARD jacket, braids), Mr. Bell (brown cap, blue coat, white mustache)
def theo(x,y,s=.9,**k): return person(x,y,s,hat="#3ac06a",hatband="#2a9050",coat="#e0483a",skin="#f2c9a0",**k)
def june(x,y,s=1.05,**k):
    o=person(0,0,1,hat="#f4f4f4",hatband="#e0383a",coat="#e0383a",skin="#c98d5e",braids=True,hair="#2a1a14",**k)+T(0,-120,"GUARD",22,"#fff",sw=0)
    return G(o,x,y,s)
def bell(x,y,s=1.1,**k): return person(x,y,s,hat="#8a5a3a",cap=True,coat="#3a6ab0",skin="#f0c8a8",mustache="#f4f4f4",**k)
def sky(top=600,dawn=False): return R(-10,-10,1100,top+20,"url(#dusk)" if dawn else "url(#sky)")+(stars(40,top-150,3) if not dawn else '')
def sea(top=600,cracks=0):
    o=R(-10,top,1100,1100-top,"#bcd8ee")+''.join(P(f"M{x} {top+30+i*60} q60 -30 120 0 t120 0",sw=5,s="#fff",o=.7) for i in range(6) for x in range(-40,1100,280))
    r=random.Random(cracks)
    for _ in range(cracks):
        x=r.randint(40,1040);y=r.randint(top+40,1060);o+=P(f"M{x} {y} l{r.randint(-60,60)} {r.randint(20,60)} l{r.randint(-50,50)} {r.randint(20,60)} l{r.randint(-40,40)} {r.randint(10,50)}",sw=6,s="#2a3a5a")
    return o
def sand(y=820): return P(f"M-10 {y} Q540 {y-50} 1090 {y} L1090 1090 L-10 1090Z","#d8c8b0",0)+snow(25,8,y,1080)
def tower(x,y,s=1,ladder=True):
    o=''.join(L(dx,0,dx*1.2-0,-320,"#8a5a3a",18) for dx in(-120,120))+L(-110,-160,110,-160,"#8a5a3a",12)+L(-120,-20,110,-300,"#8a5a3a",10)
    o+=R(-170,-520,340,210,"#f4ecd8",10,6)+P("M-200 -520 L0 -620 L200 -520Z","#e0383a",6)+R(-130,-490,260,110,"#9fc8e8",6,5)+R(-200,-320,400,26,"#8a5a3a",6,5)
    o+=R(-24,-470,48,90,"#e0383a",4,0,o=0)+R(110,-410,40,40,"#fff",4,4)+L(130,-402,130,-378,"#e0383a",7)+L(118,-390,142,-390,"#e0383a",7)
    if ladder:o+=L(160,-300,220,0,"#8a5a3a",8)+L(200,-300,260,0,"#8a5a3a",8)+''.join(L(166+i*10,-270+i*50,206+i*10,-270+i*50,"#8a5a3a",6) for i in range(6))
    return G(o,x,y,s)
def pier(x,y,w=600): return R(x,y,w,30,"#8a5a3a",4,5)+''.join(R(x+20+i*90,y+30,18,90,"#5a3b2c",3,4) for i in range(w//90))
def shack(x,y,s=1,lit=True,sign="SNACKS"):
    o=R(-120,-170,240,170,"#5ad0ff",8,5)+P("M-140 -170 L0 -240 L140 -170Z","#ffd84a",5)+R(-80,-130,160,70,"#ffd84a" if lit else "#2a2d3c",6,4)+T(0,-190,sign,30,"#e0383a",sw=0)
    if lit:o=glow(0,-100,180,o=.6)+o
    return G(o,x,y,s)
def kite(x,y,s=1,col="#e0383a",tail=True):
    o=P("M0 -70 L50 0 L0 90 L-50 0Z",col,5)+L(0,-70,0,90,K,3)+L(-50,0,50,0,K,3)
    if tail:o+=P("M0 90 q-20 40 10 70 q30 30 0 70",sw=4)+''.join(R(-10+i*4,130+i*36,20,12,"#ffd84a",3,2) for i in range(3))
    return G(o,x,y,s)
def boat(x,y,s=1):
    o=P("M-260 -60 L260 -60 L200 40 L-200 40Z","#e0483a",6)+R(-120,-180,200,120,"#f4f4f4",8,6)+R(-90,-160,60,50,"#9fc8e8",6,4)+R(-10,-160,60,50,"#9fc8e8",6,4)+L(140,-60,140,-300,K,8)+C(140,-305,10,"#ffd84a",3)
    return G(o,x,y,s)
def flare(x,y): return glow(x,y,260,"glowr")+C(x,y,24,"#ff5a3a",4)+P(f"M{x} {y+30} q-20 200 10 420",sw=6,s="#ff9a7a",o=.7)
def card(x,n,t,c): return R(x,190,440,170,c,26,8)+T(x+220,262,n,62,"#fff",sw=9)+T(x+220,334,t,36,"#fff",sw=9)
S=[]
# 1 Christmas morning, frozen beach, crowd on boardwalk
b=sky(600,True)+sea(600)+sand(860)+R(-10,700,520,40,"#8a5a3a",0,5)+crowd([(80,700,.42),(170,705,.4),(260,700,.44),(350,708,.4)],seed=31)
b+=''.join(C(x,690,7,c,2) for x,c in zip(range(20,500,40),["#e0383a","#3ac06a","#ffd84a"]*5))+T(540,175,"CHRISTMAS MORNING",52,"#ffd84a",-2,sw=11)
b+=theo(620,1060,1.0,pose="point",mood="shock",look=-10,flip=True)+june(860,1060,1.0,pose="hug",mood="worry",look=-10)
S.append(b)
# 2 run to the tower, ladder pulled up, hands on the legs
b=sky(560)+sea(560)+sand(800)+tower(540,1000,1.25,ladder=False)
b+=june(470,425,.42,pose="pull",mood="brave")+theo(610,425,.38,pose="up",mood="shock")
b+=crowd([(150,1060,.55),(330,1075,.6),(760,1075,.6),(930,1060,.55)],seed=9)+T(540,175,"PULL THE LADDER UP",50,"#ffd84a",-2,sw=11)
S.append(b)
# 3 they stop at the edge of the ice
b=sky(420,True)+sea(420)+P("M-10 760 Q300 720 540 770 T1090 750 L1090 1090 L-10 1090Z","#d8c8b0",0)+P("M-10 760 Q300 720 540 770 T1090 750",sw=10,s="#ffffff")
b+=crowd([(120,820,.42),(250,800,.4),(380,830,.44),(520,820,.42),(660,830,.42),(800,810,.4),(950,820,.42)],seed=17)
b+=T(540,250,"THEY STOP AT THE ICE",56,"#5ad0ff",0,sw=12)+tower(900,500,.55,ladder=False)+pier(-10,470,420)
S.append(b)
# 4 June slides out to the snack shack on the pier
b=sky(500)+sea(500)+pier(500,520,600)+shack(860,520,.9)
b+=june(560,980,1.0,pose="hold",mood="happy",rot=-6)+''.join(R(500+i*30,810,22,90,"#f4f4f4",10,4)+P(f"M{500+i*30} 820 q12 -30 24 0",sw=6,s="#e0383a") for i in range(3))
b+=P("M300 1000 l-200 0 M320 960 l-160 0 M300 920 l-120 0",sw=7,s="#fff",o=.7)+T(300,210,"THE ICE ROAD",56,"#ffd84a",-4,sw=12)
S.append(b)
# 5 Mr. Bell, alive, slides the thermos and red kite
b=sky(520)+sea(520)+pier(-10,560,700)+R(40,360,300,200,"#ffd84a",8,5)+T(190,420,"KITES",40,"#e0383a",sw=0)+''.join(kite(90+i*90,480,.35,c,False) for i,c in enumerate(["#e0383a","#5ad0ff","#3ac06a"]))
b+=bell(470,560,.95,pose="wave",mood="happy")+R(520,860,40,70,"#3a6ab0",10,4)+P("M600 900 l200 30",sw=6,s="#fff",o=.6)+kite(880,830,.8)
b+=theo(780,1070,.8,pose="reach",mood="happy")+T(540,175,"MR. BELL, THE KITE MAN",46,"#ffd84a",-2,sw=10)
S.append(b)
# 6 the rescue box, three flares, June's rule
b=R(-10,-10,1100,1100,"#c8a070")+''.join(L(0,y,1080,y,"#a8804a",4) for y in range(40,600,70))+R(160,60,760,300,"#bcd8ee",10,8)+L(540,60,540,360,K,8)+P("M160 250 q80 -30 160 0 t160 0 t160 0 t160 0 t120 0",sw=5,s="#fff")+R(-10,600,1100,500,"#8a5a3a")
b+=R(240,560,600,260,"#e0383a",14,6)+R(240,560,600,60,"#c42c2c",14,6)+T(540,600,"RESCUE",44,"#fff",sw=0)
b+=''.join(R(330+i*150,660,110,40,"#ff6a3a",16,5)+R(330+i*150,660,30,40,"#2a2d3c",6,4) for i in range(3))+''.join(T(385+i*150,780,t,40,"#fff",sw=8) for i,t in enumerate(["HELP","SOS","NEVER"]))
b+=june(170,1070,.95,pose="point",mood="calm",look=12)+theo(930,1070,.8,pose="hug",mood="worry",flip=True,look=-12)
S.append(b)
# 7 warm weather, ice cracking, crowd takes a step
b=sky(420,True)+sea(420,22)+P("M-10 900 Q540 860 1090 900 L1090 1090 L-10 1090Z","#d8c8b0",0)
b+=crowd([(160,960,.5),(330,940,.48),(520,975,.52),(720,950,.5),(900,965,.5)],seed=23)+T(540,330,"CRACK",120,"#ff6a5a",-5,sw=16)
b+=''.join(P(f"M{x} 500 q-6 20 0 30 q6 -10 0 -30","#8fd2ff",2) for x in(200,480,820))
S.append(b)
# 8 kite shop dark, rowboat gone
b=sky(620)+sea(620)+pier(-10,640,800)+R(120,380,360,260,"#3a3448",8,5)+R(170,440,110,100,"#1a1622",4,4)+R(320,440,110,100,"#1a1622",4,4)+T(300,430,"KITES",40,"#6a6a7a",sw=0)
b+=R(560,660,220,20,"#5a3b2c",4,0,o=.0)+P("M560 700 q110 30 220 0",sw=5,s="#fff",o=.8)+T(670,760,"GONE",44,"#ff6a5a",0,sw=9)+L(560,660,600,700,"#c8c8d0",4)
b+=june(780,1070,.9,pose="hug",mood="sad",flip=True)+theo(950,1070,.75,pose="hold",mood="sad",flip=True)+C(870,880,12,"#f2c9a0",3)
S.append(b)
# 9 first flare, boat horn answers far away
b=sky(560)+sea(560,6)+tower(260,1060,.9)+june(250,610,.32,pose="up",mood="brave")+flare(520,230)
b+=boat(900,600,.35)+T(880,470,"HONK",46,"#ffd84a",8,sw=10)+T(960,420,"HONK",36,"#ffd84a",8,sw=8)+T(540,980,"SOMEBODY IS OUT THERE",48,"#ffd84a",-2,sw=11)
S.append(b)
# 10 dawn: the boat, Mr. Bell waving the red kite
b=sky(520,True)+sea(520,14)+boat(560,760,1.2)+bell(380,690,.7,pose="wave",mood="happy")+kite(440,330,.9)+L(440,400,380,520,K,3)
b+=person(700,690,.6,hat="#2a3a6a",coat="#ffd84a",skin="#8a5a3a",pose="wave",mood="happy",cap=True)+T(540,175,"HE FOUND HELP",64,"#ffd84a",-2,sw=13)
S.append(b)
# 11 choice: run the cracking ice or last flare
b=sky(420,True)+sea(420,30)+boat(540,560,.45)+crowd([(80,1070,.5),(220,1080,.52)],seed=4)
b+=card(70,"1","RUN THE ICE","#2f6a9a")+card(570,"2","LAST FLARE","#c43c3c")
b+=june(560,1070,.95,pose="point",mood="brave",flip=True,look=-12)+theo(800,1070,.8,pose="hug",mood="worry",look=-12)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Run the ice or last flare? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("lifeguard-tower.json","w"))
