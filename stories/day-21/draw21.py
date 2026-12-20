import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats21 import BEATS
import json
# cast: Jojo (yellow beanie, purple hoodie, braids), Uncle Marcus (red cap, green jacket, mustache, headphones), Teddy (blue beanie, orange coat, glasses)
def jojo(x,y,s=1,**k): return person(x,y,s,hat="#ffd23a",hatband="#e8b21a",coat="#7a4fd0",skin="#c98d5e",pants="#2b2f4a",braids=True,hair="#2a1a14",**k)
def teddy(x,y,s=.85,**k): return person(x,y,s,hat="#3a7ad0",hatband="#2a5aa8",coat="#f08a2a",skin="#f2c9a0",pants="#3a3340",glasses=True,**k)
def phones(x,y,s=1): return G(P("M-62 -300 Q0 -372 62 -300",sw=16)+R(-80,-310,36,64,"#2a2a30",14,4)+R(44,-310,36,64,"#2a2a30",14,4),x,y,s)
def marcus(x,y,s=1.15,hp=True,**k):
    o=person(x,y,s,hat="#d8483a",coat="#3a8a5a",skin="#7a4e34",pants="#2b2f4a",mustache="#2a1a14",cap=True,**k)
    if hp:o+=phones(x,y,s)
    return o
WAVE="#ff4a5a"
def onair(x,y,lit=True,s=1):
    return G(R(-120,-40,240,80,"#ff3a4a" if lit else "#5a2a30",16,6)+T(0,18,"ON AIR",46,"#fff" if lit else "#9a6a70",sw=0)+(glow(0,0,190,"glowr",.8) if lit else ''),x,y,s)
def studiowall():
    o=R(-10,-10,1100,1100,"#2e2a4a")
    for i in range(0,1100,90):
        for j in range(0,760,90):o+=R(i+6,j+6,78,78,"#3a3560",10,0)+C(i+45,j+45,6,"#2a2648")
    return o
def desk(y=760):
    o=R(-10,y,1100,400,"#4a3a5a")+R(-10,y,1100,40,"#6a5a7a",0,6)
    return o
def console(x,y,s=1):
    o=R(-230,-90,460,100,"#1d1a26",18,6)+R(-215,-78,430,76,"#3a3a4a",12,0)
    for i in range(9):
        xx=-190+i*48;o+=R(xx-4,-70,8,58,"#1d1a26",4)+R(xx-14,-60+(i*23)%40,28,14,["#ffd84a","#6ac8ff","#ff6a8a"][i%3],4,3)
    return G(o,x,y,s)
def mic(x,y,s=1):
    return G(L(0,0,0,-170,"#6a6a7a",12)+L(0,-170,-70,-260,"#6a6a7a",10)+G(R(-36,-80,72,120,"#2a2a30",36,6)+''.join(L(-26,yy,26,yy,"#5a5a6a",3) for yy in range(-60,30,14)),-70,-300,1,rot=-30),x,y,s)
def phone(x,y,s=1,lit=(4,),ring=False):
    o=R(-150,-90,300,140,"#e8e2d0",26,6)+R(-130,-150,140,70,"#2a2a30",30,6)
    for i in range(4):
        n=i+1;on=n in lit;o+=R(30,-80+i*32,100,26,"#ff3a4a" if on else "#9a9488",8,3)+T(80,-60+i*32,f"{n}",22,"#fff",sw=0)
        if on:o+=glow(80,-67+i*32,70,"glowr",.9)
    o+=R(-120,-70,130,100,"#c8c0aa",10,3)+''.join(C(-95+(j%3)*40,-50+(j//3)*28,10,"#1d1a26") for j in range(9))
    if ring:o+=P("M-170 -150 l-30 -30 M-180 -110 l-40 -10 M170 -150 l30 -30 M180 -110 l40 -10",sw=8,s="#ffd84a")
    return G(o,x,y,s)
def clock(x,y,r=60,h=2,m=0):
    return C(x,y,r,"#f4ead2",7)+L(x,y,x+math.sin(math.radians(h*30))*r*.5,y-math.cos(math.radians(h*30))*r*.5,K,9)+L(x,y,x+math.sin(math.radians(m*6))*r*.75,y-math.cos(math.radians(m*6))*r*.75,K,6)+C(x,y,8,K)
def records(x,y,w=300,rows=4,seed=3):
    r=random.Random(seed);o=R(x,y,w,rows*90+20,"#5a3420",10,6)
    for i in range(rows):
        o+=R(x+10,y+82+i*90,w-20,10,"#3a2418")
        xx=x+16
        while xx<x+w-30:
            ww=r.randint(14,26);o+=R(xx,y+16+i*90,ww,66,r.choice(["#d8483a","#3a7ad0","#ffd84a","#3aa86a","#e8e2d0","#7a4fd0","#f08a2a"]),3,3);xx+=ww+3
    return o
def tower(x,y,h=520,blink=True):
    o=P(f"M{x-60} {y} L{x} {y-h} L{x+60} {y}",sw=10,s="#c8c8d8")
    for k in range(1,8):
        t=k/8;yy=y-h*t;w=60*(1-t);o+=L(x-w,yy,x+w,yy,"#c8c8d8",6)
        if k%2:o+=L(x-w,yy,x+w*(1-1/8),yy-h/8,"#c8c8d8",4)
    if blink:o+=C(x,y-h-6,14,"#ff3a4a",4)+glow(x,y-h-6,90,"glowr",.9)
    return o
def station(x,y,s=1,lit=True):
    w="#ffd25a" if lit else "#2a3050"
    o=R(-260,-260,520,260,"#d8d0c0",10,6)+R(-270,-290,540,40,"#8a8298",8,6)+R(-80,-180,160,180,"#9ad0ff",6,6)+L(0,-180,0,0,K,6)
    o+=R(-230,-210,120,90,w,8,5)+R(110,-210,120,90,w,8,5)+onair(0,-235,True,.55)
    if lit:o+=glow(-170,-165,130,o=.5)+glow(170,-165,130,o=.5)
    return G(o,x,y,s)
def hill():
    return P("M-10 1090 L-10 640 Q300 520 540 540 Q800 560 1090 660 V1090Z","#2a3a5a",6)+P("M-10 1090 L-10 760 Q500 650 1090 780 V1090Z","#22304e")
def car(x,y,s=1,c="#c84a3a",lights=False):
    o=R(-130,-70,260,70,c,24,6)+P("M-80 -70 Q-60 -130 0 -130 Q60 -130 80 -70Z",c,6)+P("M-60 -76 Q-46 -118 -6 -118 V-76Z M6 -76 V-118 Q46 -118 60 -76Z","#9ad0ff",4)+C(-70,0,30,K)+C(70,0,30,K)+C(-70,0,12,"#8a8a9a")+C(70,0,12,"#8a8a9a")
    if lights:o+=glow(130,-40,110,o=.9)
    return G(o,x,y,s)
def lot(y=700):
    o=R(-10,y,1100,400,"#3a3a4a")+''.join(R(x,y+40,14,120,"#e8e2d0",4) for x in range(60,1080,220))
    return o
def gate(x,y,h=260,open_=False):
    o=R(x-14,y-h,28,h,"#6a6a7a",4,5)
    for k in range(7):o+=L(x+20+k*34,y-h+20,x+20+k*34,y,"#8a8a9a",8)
    return o+L(x,y-h+20,x+260,y-h+20,"#8a8a9a",10)+L(x,y-20,x+260,y-20,"#8a8a9a",10)
def notes(pts,c="#ffd84a"):
    return ''.join(G(C(0,0,14,c,3)+L(12,0,12,-50,K,5)+P("M12 -50 q20 6 22 24",sw=5),x,y,1,rot=r) for x,y,r in pts)
def window(x,y,w,h,inner,cid):
    return R(x-16,y-16,w+32,h+32,"#1d1a26",14,0)+f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})">'+inner+'</g>'+R(x,y,w,h,"none",0,8,"#6a6a7a")+L(x+w/2,y,x+w/2,y+h,"#6a6a7a",10)
def card(x,n,t,c): return R(x,190,450,150,c,26,8)+T(x+225,252,n,56,"#fff",sw=9)+T(x+225,316,t,38,"#fff",sw=8)
def bubble(x,y,w,t,size=44,tail=0,c="#fff",f="#1d1a26"):
    o=R(x-w/2,y-52,w,100,c,40,6)+(P(f"M{x-20} {y+44} L{x+tail} {y+110} L{x+24} {y+44}Z",c,6)+R(x-30,y+26,64,22,c) if tail is not None else '')
    return o+T(x,y+16,t,size,f,sw=0)
def night(moon=(860,140)): return R(-10,-10,1100,1100,"url(#sky)")+stars(70,520,7)+C(*moon,50,"#fff3c8")+glow(*moon,200,"glowb",.7)
def bdoor(x,y,ajar=True):
    o=R(x,y-300,170,300,"#4a3a2c",6,6)+T(x+85,y-320,"B",40,"#ffd84a",0,sw=8)
    if ajar:o+=P(f"M{x+150} {y-300} L{x+170} {y-300} L{x+170} {y} L{x+150} {y}Z","#ffd25a")+glow(x+165,y-150,90,o=.8)+C(x+160,y-200,5,"#fff")+C(x+160,y-180,5,"#fff")
    return o
S=[]
# 1 HOOK: 2 AM, phone ringing, line 4 lit. Clue: the basement door is ajar, with eyes peeking (picture one)
b=studiowall()+onair(540,90)+records(40,170,300,4)+bdoor(860,760)+clock(700,230,62,2,0)+desk()+console(320,800,.9)+mic(170,800,.8)
b+=phone(600,880,1.15,ring=True)+jojo(880,1075,1.1,pose="ears",mood="shock",look=-6)+T(560,520,"2 AM",150,"#ffd84a",-4,sw=22)+T(330,1010,"RING RING",54,"#ff6a5a",-6,sw=12)
S.append(b)
# 2 the station on the hill, sirens in the valley, Marcus locks the glass doors
b=R(-10,-10,1100,1100,"url(#dusk)")+stars(30,300,3)+''.join(glow(x,940,120,"glowr",.9) for x in (130,360,980))+hill()+tower(900,560,430)+station(470,620,1.1)
b+=marcus(470,620,.55,pose="hold",mood="brave",hp=False)+C(490,555,8,"url(#brass)",3)+T(250,880,"WEE-OOO",60,"#ff6a5a",-6,sw=12)+T(540,190,"THE SHOW",90,"#fff",-3,sw=18)+T(540,300,"MUST GO ON",80,"#ffd84a",-3,sw=16)
S.append(b)
# 3 morning: parking lot full of them, Teddy dives through the gate
b=R(-10,-10,1100,1100,"#8ab0d8")+P("M-10 700 Q540 620 1090 700 V1100 H-10Z","#6a8a6a")+lot(700)+car(200,860,.9,"#c84a3a")+car(820,900,.9,"#3a7ad0")
b+=crowd([(120,760,.55),(330,740,.5),(520,750,.55),(700,760,.52),(950,770,.55),(420,820,.6),(620,830,.6),(860,800,.58)],seed=7)
b+=gate(80,1080,280)+teddy(560,1075,1.05,pose="up",mood="shock",walk=10)+T(780,1000,"SLAM!",110,"#ffd84a",-6,sw=18)+T(540,180,"MORNING",90,"#fff",-3,sw=16)
S.append(b)
# 4 Marcus on the big microphone, the terrible records
b=studiowall()+onair(860,100)+records(40,160,420,4,11)+desk(800)+console(700,840,.8)+mic(560,820,1.1)
b+=marcus(330,1075,1.35,pose="point",mood="happy")+teddy(830,1075,.95,pose="hold",mood="happy")+G(C(0,0,80,"#1d1a26",5)+C(0,0,24,"#d8483a")+C(0,0,5,"#fff"),830,860,.8)+jojo(1010,1075,1.0,pose="ears",mood="happy",flip=True)
b+=bubble(560,420,600,"we have food. and records.",36,-100)
S.append(b)
# 5 true fact: AM radio bounces off the sky at night
b=night((160,120))+P("M-10 360 Q540 120 1090 360",sw=30,s="#6ac8ff",o=.25)+T(540,175,"THE SKY",44,"#cfeeff",0,sw=8)
b+=P("M-10 1090 L-10 820 Q200 760 380 790 Q480 700 560 700 Q640 700 720 790 Q900 760 1090 820 V1090Z","#22304e",6)+tower(560,710,320)
b+=P("M560 380 L250 300 L40 760",sw=10,s="#ffd84a")+P("M560 380 L820 290 L1040 760",sw=10,s="#ffd84a")+''.join(C(x,y,16,"#ffd84a",3) for x,y in((250,300),(820,290)))
for x in(60,1020):b+=R(x-40,760,80,60,"#5a5a7a",6,4)+R(x-26,776,18,18,"#ffd25a")+R(x+8,776,18,18,"#ffd25a")
b+=T(540,960,"BOUNCES OFF",84,"#fff",-2,sw=16)+T(540,1050,"THE SKY AT NIGHT",58,"#ffd84a",-2,sw=12)
S.append(b)
# 6 line four: the request
b=studiowall()+desk(700)+phone(540,830,1.6,ring=True)+clock(900,200,70,2,0)
b+=bubble(500,300,820,"please play Moonlight Lullaby",44,60)+T(160,620,"LINE 4",70,"#ff6a5a",-8,sw=14)+T(870,620,"click.",60,"#cfeeff",6,sw=12)
S.append(b)
# 7 they play it; the crowd shuffles down the hill toward a far-off car radio
b=night((900,130))+hill()+station(160,700,.6)+car(930,1000,.6,"#6a5a8a",lights=True)+notes([(860,880,-10),(760,820,8),(640,780,-6),(420,700,10),(260,620,-8)])
b+=crowd([(380,860,.5),(560,900,.55),(720,950,.6)],seed=12)
b+=T(560,220,"THEY TURNED",96,"#fff",-3,sw=18)+T(560,330,"AROUND",110,"#ffd84a",-3,sw=20)
S.append(b)
# 8 every night the lot gets emptier; tally marks on the glass
out=R(-10,-10,1100,1100,"url(#sky)")+stars(30,300,4)+lot(420)+car(260,590,.8,"#c84a3a")+zombie(760,600,.5,"#5b6b5a",i=4)
b=studiowall()+window(80,80,920,560,out,"w8")+''.join(L(150+i*36,120,150+i*36,220,"#fff",8) for i in range(4))+L(140,190,300,140,"#fff",8)+desk(780)
b+=jojo(230,1075,1.1,pose="hold",mood="calm")+teddy(500,1075,.95,pose="point",mood="happy")+marcus(820,1075,1.2,pose="hug",mood="calm")
b+=T(540,720,"A LITTLE EMPTIER",64,"#ffd84a",-3,sw=14)
S.append(b)
# 9 the phone screen: line four is inside the building
b=studiowall()+desk(760)+R(240,180,600,330,"#1d1a26",24,8)+R(270,210,540,270,"#2a5a3a",10,0)+T(540,300,"LINE 4",64,"#8aff9a",sw=0)+T(540,400,"BASEMENT",80,"#8aff9a",sw=0)+glow(540,340,300,"glowb",.35)
b+=teddy(820,1075,1.15,pose="point",mood="shock",flip=True)+jojo(260,1075,1.1,pose="ears",mood="shock",look=6)+T(540,640,"INSIDE",130,"#ff6a5a",-3,sw=22)
S.append(b)
# 10 the basement camp and the note
b=R(-10,-10,1100,1100,"#14121e")+P("M80 1080 L420 200 L760 1080Z","url(#beam)",o=.7)
for x,y in((40,520),(40,700),(900,600),(900,780),(780,860)):b+=R(x,y,160,150,"#8a6a44",6,5)+L(x,y+40,x+160,y+40,"#5a4630",4)
b+=R(260,820,520,120,"#a8323c",30,5)+R(300,790,160,60,"#e8e2d0",24,4)+G(R(-70,-60,140,90,"#5a4a3a",12,5)+C(-30,-15,22,"#2a2a30",3)+R(10,-45,44,10,"#ffd84a",3),700,800)
b+=G(R(-190,-90,380,180,"#fff6d8",8,5)+T(0,-20,"KEEP THE",44,K,sw=0)+T(0,40,"MUSIC PLAYING",36,K,sw=0),480,560,1,rot=-4)
b+=jojo(170,1075,.9,pose="hold",mood="worry",look=8)+teddy(980,1075,.8,pose="ears",mood="shock",flip=True)+T(540,170,"A TINY CAMP",90,"#ffd84a",-3,sw=16)
S.append(b)
# 11 the call: don't play the song, let me in
b=studiowall()+onair(860,100,False)+clock(180,190,62,2,0)+desk(800)
b+=jojo(540,1075,1.4,pose="hold",mood="shock")+G(R(-40,-120,80,140,"#e8e2d0",30,5),610,730,1,rot=20)
b+=bubble(540,330,760,"don't play the song.",46,0)+T(540,560,"LET ME IN",100,"#ffd84a",-3,sw=18)
S.append(b)
# 12 the choice: the camera screen shows the back door and the crowd behind it
cam=R(-10,-10,1100,1100,"#2a3a4a")+R(380,300,300,420,"#4a3a2c",6,6)+glow(540,480,160,o=.6)+person(540,760,.9,hat="#ffd23a",coat="#ffe36a",skin="#8d5a3c",pose="wave",mood="worry",scarf="#3a7ad0")
cam+=crowd([(130,820,.75),(260,860,.8),(820,860,.8),(960,820,.75),(100,960,.9),(980,960,.9)],seed=21)
b=R(-10,-10,1100,1100,"#14121e")+R(90,370,900,640,"#1d1a26",30,8)+f'<clipPath id="cam"><rect x="120" y="400" width="840" height="580"/></clipPath><g clip-path="url(#cam)"><g transform="translate(120,400) scale(.78,.54)">'+cam+'</g></g>'
b+=R(120,400,840,580,"#8aff9a",0,0,o=.08)+T(250,450,"CAM 2",34,"#ff6a5a",0,sw=6)+C(160,438,10,"#ff3a4a")
b+=card(70,"1","PLAY THE SONG","#c4632a")+card(560,"2","OPEN THE DOOR","#2f5fae")
S.append(b)
S=[wrap(x) for x in S]
SERIES="Zombie Outbreak: 7 Days Trapped in a Radio Station"
TITLE="Every Night at 2 AM, Someone Calls"
if __name__=="__main__":
    o=sys.argv[1]; sheet(S,o+"/sheet.png",4,400)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Play the song or open the door? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"s.wav"},open(o+"/radio.json","w"))
