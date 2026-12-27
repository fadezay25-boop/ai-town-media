import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats28a import BEATS,SERIES,TITLE
import json,random
# cast: Theo (green beanie, red hoodie), Aunt June (green GROCER apron, glasses, brown hair), Mr. Pike (gray cap, blue vest, gray mustache)
def theo(x,y,s=.8,**k): return person(x,y,s,hat="#2fa86a",hatband="#1f7a4a",coat="#e0483a",skin="#f2c9a0",**k)
def june(x,y,s=1.0,**k):
    o=person(0,0,1,hat=None,coat="#2f8a5a",skin="#c88a5a",glasses=True,hair="#5a3420",**k)+T(0,-120,"GROCER",19,"#fff",sw=0)
    return G(o,x,y,s)
def pike(x,y,s=1.05,**k):
    o=person(0,0,1,hat="#7a7f8a",cap=True,coat="#3a6ab0",skin="#e8b890",mustache="#c8c8d0",**k)+T(0,-120,"MGR",20,"#ffd84a",sw=0)
    return G(o,x,y,s)
ITEMS=["#e0483a","#ffd84a","#3a7ae0","#ff8a2a","#3ac06a","#c86ad0","#f4f4f4"]
def shelf(x,y,w,h=420,seed=1,rows=4):
    r=random.Random(seed);o=R(x,y,w,h,"#c8cdd6",8,6)
    for i in range(rows):
        yy=y+30+i*(h-40)/rows; o+=R(x+10,yy+(h-40)/rows-26,w-20,14,"#8a8f9a",3,3)
        xx=x+18
        while xx<x+w-50:
            bw=r.choice([30,36,44]);bh=r.randint(48,74);o+=R(xx,yy+(h-40)/rows-26-bh,bw,bh,r.choice(ITEMS),5,3);xx+=bw+8
    return o
def ceiling(): return R(-10,-10,1100,90,"#2c2a3a")+''.join(R(x,30,160,18,"#fff3b0",8,3) for x in(80,460,840))
def floor(y=760): return R(-10,y,1100,1100-y,"#d6d0c4")+''.join(L(x,y,x*1.4-220,1080,"#bfb8aa",4) for x in range(0,1200,120))
def aisle_bg(): return R(-10,-10,1100,1100,"#3a3350")+ceiling()+floor()+shelf(-20,300,300,460,1)+shelf(800,300,300,460,2)+P("M280 300 L800 300 L700 760 L380 760Z","#4a4460")+shelf(380,360,320,300,3,3)
def sign(x,y,t,c="#e0383a"): return L(x,0,x,y-40,"#8a8f9a",4)+R(x-90,y-40,180,70,c,12,5)+T(x,y+10,t,36,"#fff",sw=0)
def speaker(x,y,on=True):
    o=C(x,y,44,"#5a5f6a",5)+''.join(C(x,y,r,"none",3,"#2a2d3c") for r in(14,26,36))
    if on:o+=''.join(P(f"M{x+50+i*22} {y-30-i*8} Q{x+70+i*26} {y} {x+50+i*22} {y+30+i*8}",sw=6,s="#ffd84a") for i in range(3))
    return o
def freezer(x,y,w,glow_on=True):
    o=R(x,y,w,380,"#9aa2b0",14,6)
    for i in range(w//160):
        xx=x+12+i*160;o+=R(xx,y+16,146,340,"#bfe6ff" if glow_on else "#3a4258",8,4)
        if glow_on:o+=R(xx+10,y+40,126,20,"#fff",4,0,o=.5)+''.join(R(xx+16+j*42,y+90+k*80,32,56,random.Random(i*7+j+k).choice(ITEMS),4,2,o=.8) for j in range(3) for k in range(3))
    return o
def oven(x,y,hot=True):
    o=R(x,y,260,300,"#8a8f9a",14,6)+R(x+20,y+30,220,150,"#2a1c18",10,5)
    if hot:o+=glow(x+130,y+105,170,"glowr",o=.8)+R(x+40,y+70,180,24,"#c8902f",8,3)+''.join(EL(x+70+i*60,y+70,24,14,"#e0a05a",3) for i in range(3))
    return o+R(x+20,y+210,220,60,"#5a5f6a",8,4)+C(x+60,y+240,12,"#ffd84a",3)+C(x+110,y+240,12,"#ffd84a",3)
def door(x,y,w=460,h=400,outside="night"):
    o=R(x-14,y-14,w+28,h+28,"#7a8290",8,6)+R(x,y,w,h,"#1c2238" if outside=="night" else "#2a3a6a",4,4)+L(x+w/2,y,x+w/2,y+h,"#7a8290",10)+R(x,y,w,h,"#cfeeff",4,0,o=.12)
    return o
def card(x,n,t,c): return R(x,190,440,170,c,26,8)+T(x+220,262,n,62,"#fff",sw=9)+T(x+220,334,t,34,"#fff",sw=9)
def screens(x,y,lit=True,seed=5):
    o=R(x,y,420,260,"#2a2d3c",12,6)
    r=random.Random(seed)
    for i in range(3):
        for j in range(2):
            xx=x+16+i*134;yy=y+16+j*118;o+=R(xx,yy,122,106,"#3a6a8a" if lit else "#1a1a24",6,4)
            if lit:o+=R(xx+10,yy+70,100,8,"#c8cdd6",2,0,o=.6)+''.join(C(xx+20+r.randint(0,80),yy+30+r.randint(0,40),6,"#a9c48f",2) for _ in range(3))
    return o
S=[]
# 1 shoppers by the door turn gray; Theo stacks cereal
b=R(-10,-10,1100,1100,"#3a3350")+ceiling()+floor(740)+door(560,220,440,420)+snow(20,4,220,640)
b+=shelf(-20,300,360,440,8)+R(40,640,260,30,"#8a8f9a",4,3)+''.join(R(70+i*62,560,50,80,"#ffd84a",6,3)+T(95+i*62,606,"O",22,"#e0483a",sw=0) for i in range(4))
b+=crowd([(640,900,.55),(760,880,.52),(880,920,.56)],seed=4)+theo(240,1000,.85,pose="hold",mood="shock",look=12)+T(540,170,"CLOSING TIME",56,"#ffd84a",-2,sw=11)
S.append(b)
# 2 behind the deli counter, speaker crackles
b=R(-10,-10,1100,1100,"#4a3a40")+ceiling()+R(-10,520,1100,560,"#d6d0c4")+R(-10,560,1100,240,"#f4f4f4",0,6)+R(-10,560,1100,40,"#e0483a",0,0)+T(540,700,"DELI",64,"#e0483a",sw=0)
b+=''.join(EL(140+i*200,500,70,36,["#ff9a7a","#ffd84a","#e8b890","#ffb0c8","#c8902f"][i],4) for i in range(5))+speaker(540,170)+T(540,300,"AISLE 7 IS CLEAR",50,"#ffd84a",sw=11)
b+=june(380,1060,1.0,pose="hug",mood="worry",look=-10)+theo(620,1060,.8,pose="down",mood="shock",look=-12)
S.append(b)
# 3 crowd at the freezer aisle, hands on glass
b=R(-10,-10,1100,1100,"#2c3048")+ceiling()+floor(760)+freezer(20,360,1040)+glow(540,560,500,"glowb",o=.6)+sign(540,180,"FROZEN","#3a7ae0")
b+=crowd([(160,1000,.62),(330,1020,.64),(500,990,.6),(680,1030,.64),(860,1000,.62)],seed=6)
S.append(b)
# 4 freezers click off; they turn; Theo & June at ovens
b=R(-10,-10,1100,1100,"#2a1e22")+R(-10,-10,1100,90,"#1a1820")+floor(780)+oven(60,420)+oven(380,420)+R(700,300,420,480,"#3a3350")+freezer(720,380,360,False)
b+=crowd([(860,1010,.5),(980,1030,.5)],seed=9)+theo(250,1060,.78,pose="hug",mood="shock",look=14)+june(470,1060,.95,pose="hold",mood="worry",look=14)+T(540,200,"THE HUM STOPPED",56,"#ff9a7a",-2,sw=11)
S.append(b)
# 5 one treat a day: marshmallows and pickles
b=aisle_bg()+R(260,820,560,120,"#8a6a4a",14,6)+T(540,900,"DOG FOOD",40,"#fff",sw=0)
b+=theo(360,840,.75,pose="hold",mood="happy",look=6)+R(380,700,70,60,"#fff",14,4)+T(415,740,"M",28,"#3a7ae0",sw=0)
b+=june(720,840,.9,pose="hold",mood="happy",look=-6)+R(720,690,50,80,"#3ac06a",14,4)+C(745,700,10,"#2a7a4a")+T(540,200,"ONE TREAT A DAY",56,"#ffd84a",2,sw=11)
S.append(b)
# 6 stockroom run, flashlights, batteries
b=R(-10,-10,1100,1100,"#1a1a26")+R(-10,760,1100,400,"#3a3a46")+''.join(R(x,y,180,120,"#a07a4a",6,5)+L(x,y+60,x+180,y+60,"#7a5a3a",4) for x,y in((40,640),(40,520),(240,640),(800,640),(800,520),(860,400)))
b+=P("M520 600 L1000 380 L1000 820Z","url(#beam)")+theo(420,1050,.8,pose="hold",mood="brave",look=12)+june(620,1050,.95,pose="point",mood="worry",look=12)+R(560,860,40,60,"#ffd84a",8,4)+R(600,860,90,60,"#f4f4f4",8,4)+T(645,900,"+",44,"#e0383a",sw=0)
b+=T(500,180,"CLEAR UNTIL MIDNIGHT",50,"#ffd84a",sw=11)+C(960,320,60,"#f4f4f4",5)+L(960,320,960,280,K,6)+L(960,320,990,320,K,6)
S.append(b)
# 7 June worried: that's Mr. Pike's voice (photo on the wall)
b=R(-10,-10,1100,1100,"#3a3350")+ceiling()+floor(800)+R(620,220,380,300,"#f4f4f4",10,6)+T(810,280,"STAFF",40,K,sw=0)+R(700,300,220,190,"#bcd0ea",6,4)
b+=pike(810,480,.62,pose="wave",mood="happy")+speaker(300,180,True)+june(380,1060,1.05,pose="ears",mood="worry",look=10)+theo(620,1060,.75,pose="down",mood="worry",look=-10)
b+=T(540,620,"HE WENT HOME ON DAY 1",48,"#ff9a7a",sw=11)
S.append(b)
# 8 Theo crawls through ceiling along the wire
b=R(-10,-10,1100,1100,"#14141e")+''.join(R(x,0,30,1080,"#2a2a36") for x in range(0,1080,200))+R(-10,600,1100,30,"#3a3a46")+P("M0 560 Q300 520 540 560 T1080 540",sw=10,s="#e0383a")
b+=G(person(0,0,1,hat="#2fa86a",hatband="#1f7a4a",coat="#e0483a",pose="reach",mood="brave",look=14),330,640,1.0,rot=80)+P("M500 560 L1080 300 L1080 820Z","url(#beam)",o=.7)
b+=R(760,300,300,240,"#ffd84a",8,6,o=.9)+T(910,440,"OFFICE",40,K,sw=0)+T(400,200,"FOLLOW THE WIRE",56,"#ffd84a",-2,sw=11)
S.append(b)
# 9 the office: screens, mic, Mr. Pike eating marshmallows
b=R(-10,-10,1100,1100,"#2a2d44")+R(-10,700,1100,400,"#4a4458")+screens(80,200)+glow(290,330,300,"glowb",o=.5)+R(560,600,480,40,"#8a6a4a",6,5)+L(700,600,700,520,K,6)+C(700,510,20,"#5a5f6a",4)
b+=pike(820,1000,1.05,pose="hold",mood="happy",look=-10)+R(780,780,80,60,"#fff",14,4)+T(820,820,"M",28,"#3a7ae0",sw=0)+theo(260,1060,.8,pose="point",mood="shock",look=14)
S.append(b)
# 10 his arm turning gray (close up)
b=R(-10,-10,1100,1100,"#24263a")+screens(-40,120,False)+glow(540,560,420,"glow",o=.35)
b+=pike(540,1180,1.9,pose="down",mood="sad",look=0)+P("M700 900 Q820 820 900 700",sw=80)+P("M700 900 Q820 820 900 700",sw=66,s="#a9c48f")+C(905,690,40,"#a9c48f",6)
b+=T(540,180,"HE WAS TURNING",60,"#ff9a7a",sw=11)
S.append(b)
# 11 freezers dark, crowd turning to the warm ovens: choice
b=R(-10,-10,1100,1100,"#1a1620")+floor(760)+freezer(560,380,520,False)+oven(60,420)+crowd([(700,1000,.5),(840,1020,.52),(980,990,.5)],seed=11)
b+=card(70,"1","RUN FOR DOORS","#2f6a9a")+card(570,"2","HIDE BY OVENS","#c43c3c")
b+=theo(220,1070,.78,pose="point",mood="brave",look=12)+june(420,1070,.92,pose="hug",mood="worry",look=12)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Run for the doors or hide by the ovens? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("grocery-store.json","w"))
