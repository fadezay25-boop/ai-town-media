import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats30b import BEATS,SERIES,TITLE
import json,random
# cast: Noor (pink beanie, purple parka), Dad Ben (orange parka, gray beard, brown cap, chisel), Mochi (white husky with blue scarf), Ranger Hale (red snowsuit, yellow cap)
def noor(x,y,s=.76,**k): return person(x,y,s,hat="#ff6aa8",hatband="#d04a88",coat="#7a4fd0",skin="#b07a50",**k)
def ben(x,y,s=1.0,**k):
    o=person(0,0,1,hat="#7a5030",coat="#ff8a2a",skin="#d8a070",mustache="#9a9aa4",**k)+P("M-40 -238 Q-44 -190 0 -186 Q44 -190 40 -238 Q20 -214 0 -216 Q-20 -214 -40 -238Z","#9a9aa4",4)
    return G(o,x,y,s)
def hale(x,y,s=.95,**k):
    o=person(0,0,1,hat="#ffd84a",cap=True,coat="#e0383a",skin="#e8b890",pants="#c02a2a",**k)+T(0,-120,"RANGER",17,"#fff",sw=0)
    return G(o,x,y,s)
def mochi(x,y,s=1,scarf=True):
    o=EL(0,-60,80,46,"#f4f4f4",5)+R(-60,-30,20,40,"#f4f4f4",8,4)+R(40,-30,20,40,"#f4f4f4",8,4)+C(70,-110,40,"#f4f4f4",5)+P("M46 -140 L54 -180 L76 -146Z","#9aa8b8",4)+P("M80 -146 L100 -180 L106 -138Z","#9aa8b8",4)
    o+=C(62,-114,6,K)+C(88,-114,6,K)+EL(104,-98,10,7,K)+P("M-80 -70 Q-120 -110 -96 -130",sw=16,s="#f4f4f4")
    if scarf:o+=R(40,-100,80,24,"#3a7ae0",10,4)
    return G(o,x,y,s)
def breath(x,y,s=1): return G(C(0,0,22,"#fff",o=.85)+C(30,-14,28,"#fff",o=.8)+C(64,-4,20,"#fff",o=.7),x,y,s)
def ice_room(c="#0e2a44"):
    o=R(-10,-10,1100,1100,c)+P("M-10 -10 L1090 -10 L1090 140 Q540 60 -10 140Z","#cfeeff",4,o=.35)+R(-10,780,1100,400,"#bcd8ee")
    o+=''.join(R(x,140,8,640,"#cfeeff",0,0,o=.15) for x in range(60,1100,180))+glow(540,420,420,"glowb",o=.35)
    return o
def icewall(x,y,w,h): return R(x,y,w,h,"#9fd6f5",10,6,"#e6f6ff",o=.55)+''.join(L(x+20+i*60,y+10,x+60+i*60,y+h-10,"#fff",3,o=.35) for i in range(w//60))
def sculpt(x,y): return G(P("M0 0 L-60 0 L-40 -120 Q-60 -200 0 -230 Q60 -200 40 -120 L60 0Z","#cfeeff",5,"#e6f6ff",o=.85)+C(0,-250,30,"#cfeeff",5,"#e6f6ff",o=.85),x,y)
def lake(sky="url(#sky)"): return R(-10,-10,1100,1100,sky)+stars(50,420,11)+R(-10,600,1100,500,"url(#snowg)")+EL(540,760,520,90,"#9fd6f5",4,o=.6)
def hotel(x,y,s=1): return G(P("M0 0 Q0 -220 200 -240 Q400 -220 400 0Z","#cfeeff",6,"#e6f6ff",o=.9)+P("M150 0 Q150 -90 200 -100 Q250 -90 250 0Z","#1c3a5a",4)+glow(200,-60,120,"glowb",o=.6)+T(200,-160,"ICE HOTEL",34,"#1d4a7a",sw=0),x,y,s)
def aurora(): return ''.join(P(f"M-10 {200+i*60} Q300 {80+i*50} 540 {220+i*40} T1090 {160+i*60}",sw=40,s=c,o=.35) for i,c in enumerate(["#3ae0a0","#6ad0ff","#3ac06a"]))
def card(x,n,t,c): return R(x,330,440,170,c,26,8)+T(x+220,402,n,62,"#fff",sw=9)+T(x+220,474,t,30,"#fff",sw=9)
S=[]
# 1 ice lobby, guests gone gray; dad pulls Noor into sculpture room
b=ice_room()+icewall(520,200,540,560)+crowd([(640,760,.5),(800,750,.48),(960,765,.5)],seed=21)+sculpt(300,760)
b+=ben(200,1060,1.0,pose="pull",mood="brave",look=14)+noor(420,1060,.74,pose="hug",mood="shock",look=12)+T(540,258,"OPENING NIGHT",58,"#ffd84a",sw=11)
S.append(b)
# 2 Noor gasps, breath cloud, every head turns
b=ice_room("#0c2238")+icewall(80,160,920,600)+crowd([(220,740,.5),(400,730,.5),(600,745,.5),(800,735,.5)],seed=22)+noor(540,1070,.85,pose="ears",mood="shock",look=0)+breath(560,780,1.4)
b+=T(540,258,"EVERY HEAD TURNED",56,"#ff9a7a",sw=11)
S.append(b)
# 3 the rule: big breath cloud, thermometer -40
b=lake()+breath(380,520,4)+R(840,240,90,440,"#f4f4f4",40,6)+C(885,690,62,"#e0383a",6)+R(866,560,38,120,"#e0383a",0,0)+T(885,800,"-40",44,"#6ac8ff",sw=9)
b+=noor(300,1060,.8,pose="down",mood="worry",look=10)+T(540,258,"THEY SEE YOUR BREATH",54,"#ffd84a",sw=11)
S.append(b)
# 4 scarves, three layers; Mochi in a scarf, grumpy
b=ice_room()+sculpt(900,760)+ben(330,1060,1.0,pose="hold",mood="calm",look=10,scarf="#3ac06a")+noor(560,1060,.76,pose="down",mood="worry",look=-8,scarf="#ffd84a")+mochi(760,1060,1.1)
b+=T(540,258,"BREATHE SLOW. BREATHE DOWN.",46,"#ffd84a",sw=11)
S.append(b)
# 5 dinner: frozen berries, crackers, cheese snaps
b=ice_room("#10304c")+R(120,640,840,60,"#9fd6f5",10,6)+''.join(C(260+i*26,620,12,["#3a3aa8","#c43c6a"][i%2],3) for i in range(6))+R(480,580,140,60,"#f3cf6b",6,4)+R(640,600,80,40,"#e8c070",4,4)+R(740,580,80,60,"#ffd84a",6,4)+P("M780 580 L800 540 L820 580",sw=6)
b+=T(800,520,"SNAP!",40,"#fff",sw=8)+noor(260,1060,.74,pose="hold",mood="happy",look=10)+ben(760,1060,.95,pose="hold",mood="happy",look=-10)+T(540,258,"NO FIRE. NO SMOKE.",56,"#ffd84a",sw=11)
S.append(b)
# 6 northern lights; grays on the lake puffing clouds
b=lake()+aurora()+crowd([(200,800,.4),(380,780,.38),(560,800,.4),(740,785,.38),(900,800,.4)],seed=23)+''.join(breath(x,560,.6) for x in(200,380,560,740,900))
b+=T(540,258,"THEY BREATHE TOO",58,"#fff",sw=11)
S.append(b)
# 7 snowmobile ranger, huge breath, grays turn
b=lake("url(#dusk)")+G(R(0,0,260,70,"#e0383a",20,5)+R(40,-40,120,50,"#1c2238",10,4)+L(-30,90,300,90,K,10),640,770)+hale(760,770,.6,pose="down",mood="shock",look=-8)+breath(780,560,1.6)
b+=crowd([(180,900,.5),(360,880,.48),(520,920,.5)],seed=24)+T(540,258,"A SNOWMOBILE",58,"#ffd84a",sw=11)
S.append(b)
# 8 frost writing HOLD YOUR BREATH on the ice wall, ranger dives in
b=ice_room()+icewall(120,180,840,560)+R(170,300,740,140,"#fff",10,0,o=.3)+T(540,395,"HOLD YOUR BREATH",62,"#fff",stroke="#7aaed0",sw=6)
b+=hale(720,1000,.85,pose="up",mood="brave",rot=-18,look=0)+noor(250,1060,.76,pose="point",mood="brave",look=14)+T(540,258,"SHE SAW IT",58,"#ffd84a",sw=11)
S.append(b)
# 9 map: one mile of open snow, rescue sled across the lake
b=R(-10,-10,1100,1100,"#1c2a40")+R(140,180,800,560,"#f4ead6",18,8)+EL(540,470,320,170,"#9fd6f5",5)+T(540,480,"1 MILE",56,"#1d4a7a",sw=0)+hotel(170,700,.45)+R(800,360,100,50,"#e0383a",10,4)+T(850,350,"SLED",26,K,sw=0)
b+=P("M300 640 Q540 560 830 420",sw=8,s="#e0383a")+''.join(C(380+i*60,300+(i%3)*40,10,"#5b6b5a",3) for i in range(8))
b+=hale(180,1060,.85,pose="point",mood="worry",look=14)+ben(540,1060,.95,pose="down",mood="worry",look=-6)+noor(860,1060,.72,pose="hug",mood="worry",look=-12)+T(540,258,"200 GRAYS",58,"#ff9a7a",sw=11)
S.append(b)
# 10 hot spring steam; Noor realizes she can't see them either
b=lake()+EL(540,820,380,80,"#6ac8e0",4)+''.join(C(r,s_,t,"#fff",o=.55) for r,s_,t in((300,700,120),(480,640,150),(680,690,130),(820,760,110),(220,820,100),(560,760,140)))
b+=zombie(860,980,.55,i=3,o=.5)+zombie(180,990,.55,i=6,flip=True,o=.45)+noor(540,1070,.8,pose="ears",mood="shock",look=0)+R(-10,-10,1100,1100,"#fff",0,0,o=.12)
b+=T(540,258,"WE CAN'T SEE THEM EITHER",48,"#ffd84a",sw=11)
S.append(b)
# 11 choice
b=lake("url(#dusk)")+''.join(C(r,s_,t,"#fff",o=.4) for r,s_,t in((300,700,110),(540,680,140),(780,700,110)))+noor(300,1060,.76,pose="hug",mood="brave",look=10)+ben(560,1060,.95,pose="down",mood="brave",look=0)+mochi(840,1060,1.0)
b+=card(70,"1","RUN THE STEAM","#c43c3c")+card(570,"2","WAIT FOR WIND","#2f6a9a")+T(540,258,"WHAT WOULD YOU DO?",52,"#fff",sw=11)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Run through the steam or wait? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("ice-hotel.json","w"))
