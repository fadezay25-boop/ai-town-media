import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats23a import BEATS,SERIES,TITLE
import json
# cast: Leo (orange beanie, blue hoodie), Aunt Pia (purple beanie, green store vest, glasses, dark hair)
def leo(x,y,s=1,**k): return person(x,y,s,hat="#ff8a2a",hatband="#e0661a",coat="#3a7ad0",skin="#c98d5e",**k)
def pia(x,y,s=1.15,z=False,**k): return person(x,y,s,hat="#8a4fd0",hatband="#6a34b0",coat="#2f9a5a",skin="#a9c48f" if z else "#e8b48a",glasses=True,hair="#2a1a14",zombie=z,**k)
def robot(x,y,s=1,on=True,rot=0):
    o=R(-40,-120,80,80,"#9aa8b8",12,5)+R(-50,-40,100,80,"#c8d0dc",14,5)+C(-16,-82,10,"#7affb0" if on else "#444",3)+C(16,-82,10,"#7affb0" if on else "#444",3)
    o+=L(0,-120,0,-145,K,5)+C(0,-150,9,"#ff4a5a" if on else "#555",3)+R(-30,40,22,30,"#7a8494",4,4)+R(8,40,22,30,"#7a8494",4,4)
    if on:o+=glow(0,-150,40,"glowr",.8)
    return G(o,x,y,s,rot=rot)
def duck(x,y,s=1):
    return G(EL(0,0,60,40,"#ffd84a",5)+C(40,-40,30,"#ffd84a",5)+P("M66 -42 L96 -34 L66 -26Z","#ff8a2a",4)+C(46,-48,5,K)+EL(-50,38,20,8,"#ff8a2a",3)+EL(30,38,20,8,"#ff8a2a",3),x,y,s)
def drummer(x,y,s=1):
    o=R(-26,-150,52,70,"#d8483a",8,4)+C(0,-175,26,"#f2c9a0",4)+R(-30,-220,60,40,"#1d1a26",6,3)+R(-38,-80,76,60,"#f4f4f4",10,4)+L(-30,-60,30,-60,"#d8483a",6)
    o+=L(-30,-130,-50,-100,K,6)+L(30,-130,50,-100,K,6)+R(-20,-20,16,30,"#2b2f4a",4,3)+R(4,-20,16,30,"#2b2f4a",4,3)+C(0,-130,6,"#ffd84a",2)
    return G(o,x,y,s)
def teddy(x,y,s=1,talk=False):
    o=C(-50,-170,24,"#b07a4a",4)+C(50,-170,24,"#b07a4a",4)+EL(0,-60,70,70,"#b07a4a",5)+C(0,-140,56,"#b07a4a",5)+EL(0,-120,26,18,"#e0b48a",3)
    o+=C(-20,-150,7,K)+C(20,-150,7,K)+C(0,-128,7,K)+EL(0,-50,34,36,"#e0b48a",3)+P("M-30 -95 L0 -80 L30 -95 L20 -70 L0 -84 L-20 -70Z","#d8483a",3)
    o+=EL(0,-108,10,7 if talk else 3,"#5a2230",2)
    return G(o,x,y,s)
def giraffe(x,y,s=1):
    o=R(-120,-260,240,170,"#f2c24a",60,6)+R(40,-620,70,380,"#f2c24a",30,6)+EL(90,-650,80,50,"#f2c24a",6)+C(110,-660,10,K)+L(70,-700,60,-740,K,6)+L(100,-700,110,-740,K,6)
    for a,b,r in((-60,-200,22),(0,-230,18),(60,-190,20),(70,-450,16),(80,-350,18),(-30,-150,14)):o+=C(a,b,r,"#b5762a")
    for xx in(-100,-40,40,100):o+=R(xx-14,-100,28,100,"#f2c24a",10,6)
    return G(o,x,y,s)
def shelves(x,y,w=1100,rows=4,seed=3,h=150):
    r=random.Random(seed);o=R(x,y,w,rows*h+20,"#5a3b6a",8,6)
    cols=["#ff6a8a","#6ac8ff","#ffd84a","#7affb0","#ff9a4a","#c89aff"]
    for i in range(rows):
        yy=y+10+i*h;o+=R(x+10,yy+h-20,w-20,14,"#3a2448")
        xx=x+20
        while xx<x+w-80:
            ww=r.randint(50,90);hh=r.randint(60,h-40);o+=R(xx,yy+h-20-hh,ww,hh,r.choice(cols),8,4)+C(xx+ww/2,yy+h-20-hh/2,10,"#fff",2,o=.8);xx+=ww+12
    return o
def gate(x0=60,x1=1020,y0=120,y1=760,down=1.0):
    o=''
    yy=y0+(y1-y0)*down
    o+=R(x0,y0,x1-x0,yy-y0,"#8a90a0",0,0,o=.35)
    for xx in range(int(x0),int(x1)+1,48):o+=L(xx,y0,xx,yy,"#b8bfcc",8)
    for k in range(int(y0),int(yy),60):o+=L(x0,k,x1,k,"#b8bfcc",5)
    o+=R(x0-20,y0-40,x1-x0+40,50,"#5a5f70",8,6)
    return o
def mallhall(seed=8):
    o=R(-10,-10,1100,1100,"#2a2440")+R(-10,-10,1100,140,"#1a1630")+''.join(R(x,20,120,60,"#fff6c8",10,0,o=.5) for x in(80,380,680,980))
    o+=P("M-10 1090 L-10 780 H1090 V1090Z","#4a4560")+''.join(L(x,780,540+(x-540)*2.2,1100,"rgba(0,0,0,.25)",4) for x in range(-200,1300,130))
    return o
def tent(x,y,s=1,lit=True):
    o=P("M-160 0 L0 -360 L160 0Z","#e8e2f0",6)+P("M-60 0 L0 -140 L60 0Z","#2a2440",5)+C(0,-230,36,"#6ac8ff",5)+P("M-160 0 L-210 60 L-110 0Z","#d8483a",5)+P("M160 0 L210 60 L110 0Z","#d8483a",5)+P("M-30 -360 L0 -420 L30 -360Z","#d8483a",5)
    if lit:o+=glow(0,-60,160,"glow",.7)
    return G(o,x,y,s)
def door(x,y,s=1,label="STOCK",rattle=False):
    o=R(-130,-420,260,420,"#6a6a7a",8,6)+R(-110,-400,220,380,"#7a7a8a",6,4)+C(80,-200,14,"#c8c8d8",4)+R(-80,-360,160,60,"#fff",8,4)+T(0,-318,label,40,K,sw=0)
    if rattle:o+=P("M-160 -380 l-30 -20 M-160 -250 l-40 0 M160 -380 l30 -20 M160 -250 l40 0",sw=8,s="#ffd84a")
    return G(o,x,y,s)
def card(x,n,t,c): return R(x,220,420,170,c,26,8)+T(x+210,290,n,62,"#fff",sw=9)+T(x+210,362,t,42,"#fff",sw=9)
S=[]
# 1 HOOK: dark toy store, every toy's eyes glowing, Leo stacking bears
b=R(-10,-10,1100,1100,"#1e1830")+shelves(-10,60,1100,4,3)+R(-10,680,1100,420,"#3a2f4a")
b+=''.join(C(x,y,8,"#7affb0")+glow(x,y,30,"glowb",.9) for x,y in((120,150),(160,150),(400,300),(430,300),(720,450),(750,450),(900,160),(930,160)))
b+=teddy(820,1020,1.2)+teddy(980,1040,1.0)+leo(380,1075,1.2,pose="hold",mood="shock",look=6)+T(540,620,"4 DAYS TO XMAS",54,"#ffd84a",-3,sw=12)
S.append(b)
# 2 mall alarm, Pia pulls gate down, hide behind giraffe
b=mallhall()+''.join(glow(x,120,120,"glowr",.9) for x in(150,930))+crowd([(200,700,.55),(820,690,.5)],seed=21)
b+=gate(60,1020,140,760,.55)+giraffe(820,1080,1.0)+pia(380,1075,1.15,pose="pull",mood="brave")+leo(640,1075,.95,pose="ears",mood="shock",look=-5)
b+=T(270,240,"WAAH-WAAH",64,"#ff6a5a",-6,sw=14)
S.append(b)
# 3 faces pressed against the gate
b=mallhall(9)+crowd([(150,800,.9),(330,790,.95),(540,800,.9),(740,790,.95),(930,800,.9),(240,860,1.0),(640,870,1.0),(860,870,1.0)],seed=31)
b+=gate(30,1050,80,1000,1)+''.join(G(EL(0,0,16,22,"#a9c48f",3)+''.join(EL(dx,-26,5,12,"#a9c48f",3) for dx in(-11,-4,4,11)),x,y,1,rot=r) for x,y,r in((210,520,-12),(430,560,8),(650,520,-6),(870,560,10),(320,640,4)))
b+=T(540,190,"RATTLE RATTLE",70,"#ffd84a",-3,sw=14)
S.append(b)
# 4 toy robot falls and beeps, every head turns
b=R(-10,-10,1100,1100,"#1e1830")+shelves(-10,40,560,4,5)+R(-10,680,1100,420,"#3a2f4a")+R(560,40,520,640,"#2a2440")+gate(580,1060,60,700,1)
b+=crowd([(700,640,.55),(820,630,.55),(940,640,.55)],seed=41)+robot(300,980,1.4,True,-18)+T(300,700,"BEEP BEEP",60,"#7affb0",-8,sw=12)
b+=P("M640 380 l-50 20 M780 360 l-40 30 M920 380 l-40 30",sw=8,s="#ffd84a")+leo(110,1075,.9,pose="ears",mood="shock",look=6)+T(800,180,"THEY HEAR IT",48,"#ff6a5a",4,sw=10)
S.append(b)
# 5 toy army rolls down the hall, crowd follows
b=mallhall(12)+crowd([(820,760,.55),(940,780,.6),(1000,740,.5),(880,700,.45)],seed=51)
b+=robot(250,900,.8)+robot(420,880,.7)+duck(560,900,.8)+duck(680,920,.7)+drummer(330,1000,.9)+drummer(500,1010,.85)+robot(620,1010,.75)
b+=''.join(P(f"M{x} 960 l-30 0 M{x} 990 l-40 0",sw=6,s="#fff",o=.7) for x in(200,380,520,640))+T(200,320,"QUACK",60,"#ffd84a",-8,sw=12)+T(560,250,"BEEP",60,"#7affb0",5,sw=12)+T(380,420,"BOOM BOOM",54,"#ff8a6a",-3,sw=12)
b+=leo(80,1075,.8,pose="point",mood="happy",look=6)
S.append(b)
# 6 cozy night: rocket tent, candy canes, Pia by the gate with hockey stick
b=R(-10,-10,1100,1100,"#1a1630")+shelves(-10,40,1100,3,6)+R(-10,520,1100,600,"#3a2f4a")+tent(360,960,1.1)
b+=leo(360,940,.55,blink=True,mood="calm")+''.join(G(P("M0 0 L0 -70 Q0 -100 25 -100 Q50 -100 50 -75",sw=16)+P("M0 0 L0 -70 Q0 -100 25 -100 Q50 -100 50 -75",sw=10,s="#fff")+P("M0 -20 L0 -40 M0 -60 L5 -80 M30 -98 L45 -85",sw=10,s="#e8383a"),x,1040,1) for x in(560,620))
b+=gate(760,1080,200,900,1)+pia(860,1075,1.0,pose="hold",mood="calm",blink=True)+L(820,940,960,700,"#c8902f",14)+T(360,500,"z z z",56,"#cfeeff",-8,sw=10)
S.append(b)
# 7 batteries die, toys go quiet, crowd comes back
b=mallhall(14)+crowd([(240,760,.6),(420,770,.65),(620,760,.6),(820,770,.65)],seed=61)
b+=robot(200,1000,.8,False,30)+duck(430,1030,.8)+drummer(640,1050,.8)+robot(860,1000,.8,False,-40)
b+=G(R(-50,-26,100,52,"#3a3d4c",8,5)+R(50,-12,12,24,"#3a3d4c",3,3)+R(-40,-16,14,32,"#ff4a5a",3,0),540,200,2)+T(540,330,"LOW BATTERY",64,"#ff6a5a",-2,sw=14)
S.append(b)
# 8 Pia goes into stockroom, door clicks shut
b=R(-10,-10,1100,1100,"#1e1830")+shelves(-10,40,420,4,7)+R(-10,720,1100,400,"#3a2f4a")+door(700,740,1.2,"STOCK")
b+=pia(700,700,.85,pose="wave",mood="brave",flip=True)+leo(250,1075,1.1,pose="reach",mood="sad",look=6)+tent(120,1040,.6,False)
b+=R(40,140,420,140,"#fff",26,6)+T(250,200,"stay by",42,K,sw=0)+T(250,255,"the tent",42,K,sw=0)+T(860,240,"CLICK",70,"#ffd84a",8,sw=14)
S.append(b)
# 9 midnight: every toy switches on at once
b=R(-10,-10,1100,1100,"#0e0a1c")+shelves(-10,40,1100,4,9)+R(-10,680,1100,420,"#2a2238")
b+=''.join(C(x,y,9,"#7affb0")+glow(x,y,46,"glowb",1) for x,y in((90,150),(260,300),(420,140),(600,460),(760,300),(930,160),(980,460),(180,460)))
b+=robot(220,1000,.9)+duck(460,1030,.8)+drummer(700,1050,.85)+robot(900,1000,.9)+T(540,640,"12:00",110,"#ff6a5a",0,sw=18)
b+=T(250,800,"BEEP",50,"#7affb0",-8,sw=10)+T(820,800,"QUACK",50,"#ffd84a",8,sw=10)
S.append(b)
# 10 crowd pulled down the hall toward the stockroom door
b=mallhall(16)+door(900,800,1.0,"STOCK")+crowd([(400,820,.6),(560,830,.62),(700,820,.6),(480,900,.7),(640,910,.72)],seed=71,frost=False)
b+=P("M140 640 L820 640",sw=18,s="#ffd84a",o=.8)+P("M780 600 L840 640 L780 680",sw=18,s="#ffd84a",o=.8)+gate(-10,260,120,1000,1)+leo(150,1075,.9,pose="ears",mood="worry",look=6)
S.append(b)
# 11 teddy bear talks in Pia's voice: run for the loading dock
b=R(-10,-10,1100,1100,"#1a1630")+R(-10,620,1100,480,"#3a2f4a")+tent(540,980,1.6)+teddy(540,920,1.2,True)
b+=R(60,120,960,200,"#fff",28,6)+T(540,195,"run for the",54,K,sw=0)+T(540,265,"loading dock",54,K,sw=0)
b+=leo(170,1075,1.0,pose="hug",mood="shock",look=6)+G(R(-110,-50,220,100,"#2f6a9a",14,6)+T(0,14,"DOCK",44,"#fff",sw=0)+P("M120 0 L170 0 M150 -20 L170 0 L150 20",sw=8,s="#fff"),880,520,1)
S.append(b)
# 12 choice: dock or stockroom door
b=R(-10,-10,1100,1100,"#1e1830")+R(-10,720,1100,400,"#3a2f4a")+door(540,960,.95,"STOCK",True)+T(540,500,"knock knock knock",44,"#cfeeff",0,sw=10)
b+=card(70,"1","THE DOCK","#2f6a9a")+card(590,"2","THE DOOR","#c43c3c")
b+=leo(200,1075,1.1,pose="point",mood="brave",look=4)+robot(880,1050,.8)+duck(990,1060,.6)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Dock or door? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"/tmp/claude-0/work/a.wav"},open("toy-store.json","w"))
