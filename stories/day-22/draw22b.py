import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats22b import BEATS
import json
# cast: Ravi (orange beanie, blue work jacket), Poppy (yellow beanie, pink coat, braids, small), June the goalie (white mask, purple pads)
def ravi(x,y,s=1.15,**k): return person(x,y,s,hat="#f08a2a",hatband="#d06a1a",coat="#2f6fb0",skin="#9a6440",hair="#1a1210",**k)
def poppy(x,y,s=.8,**k): return person(x,y,s,hat="#ffd23a",hatband="#e8b21a",coat="#ff7fb0",skin="#9a6440",braids=True,hair="#1a1210",**k)
def skates(x,y,s=1):
    o=''
    for dx in(-26,26):o+=R(dx-26,-14,52,16,"#f4f4f4",6,4)+L(dx-30,6,dx+30,6,"#c8ccd8",6)
    return G(o,x,y,s)
def june(x,y,s=1.2,mask=True,z=False,pose="down",flip=False,rot=0):
    o=person(0,0,1,hat=None,coat="#6a3fb0",skin="#a9c48f" if z else "#f0c8a4",pants="#6a3fb0",pose=pose,mood="happy" if not mask else "calm",zombie=z)
    o+=R(-70,-100,52,100,"#f4f4f4",14,5)+R(18,-100,52,100,"#f4f4f4",14,5)+''.join(L(-66,yy,-22,yy,"#6a3fb0",5)+L(22,yy,66,yy,"#6a3fb0",5) for yy in(-80,-50,-20))
    o+=R(-62,-205,124,60,"#6a3fb0",26,5)
    num=T(0,-150,"31",34,"#fff",sw=6)
    if mask:
        o+=C(0,-252,58,"#f4f4f4",5)+''.join(L(xx,-262,xx,-212,"#3a3d4c",5) for xx in(-24,-8,8,24))+L(-30,-240,30,-240,"#3a3d4c",5)+L(-30,-222,30,-222,"#3a3d4c",5)+P("M-30 -290 Q0 -306 30 -290",sw=6,s="#ffd84a")
    else:
        o+=G(C(0,-34,58,"#f4f4f4",5)+''.join(L(xx,-44,xx,6,"#3a3d4c",5) for xx in(-24,0,24)),0,-300,1,rot=0)
    o+=skates(0,0,1)
    return G(o,x,y,s,flip,rot)+G(num,x,y,s,False,rot)
def rink(y=620,c="#eaf4ff"):
    o=R(-10,-10,1100,y+20,"#2a2f4a")
    for i in range(6):o+=R(40+i*180,80,140,40,"#ffe9a8",10,0,o=.9)+glow(110+i*180,100,110,o=.5)
    o+=R(-10,y-160,1100,140,"#3a4a6a")+''.join(R(x,y-150,10,120,"#4a5a7a") for x in range(40,1080,160))
    o+=R(-10,y-30,1100,40,"#f4f4f4",0,5)+R(-10,y-6,1100,18,"#ffd84a")
    o+=R(-10,y+12,1100,1100,c)+P(f"M-10 {y+200} H1090",sw=26,s="#3a6ad0",o=.75)+P(f"M-10 {y+420} H1090",sw=22,s="#d8483a",o=.6)
    o+=''.join(P(f"M{x} {y+80} q60 20 120 0",sw=3,s="#b8d0ee") for x in range(30,1080,200))
    return o
def machine(x,y,s=1,on=False):
    o=R(-200,-180,400,170,"#d8e0ea",24,6)+R(-180,-280,170,110,"#2f6fb0",16,6)+R(-160,-262,130,70,"#9ad0ff",10,4)+R(20,-230,160,60,"#f08a2a",14,5)
    o+=C(-120,0,42,K)+C(120,0,42,K)+C(-120,0,16,"#8a8a9a")+C(120,0,16,"#8a8a9a")+R(-230,-40,60,40,"#6a6a7a",8,5)
    o+=T(100,-110,"ICE",44,"#3a6ad0",sw=0)
    if on:o+=''.join(EL(-260-i*60,10,50,10,"#cfeeff",o=.7-i*.15) for i in range(4))+glow(-200,-120,120,"glowb",.7)
    return G(o,x,y,s)
def net(x,y,s=1):
    o=P("M-120 0 L-120 -170 Q0 -220 120 -170 L120 0",sw=12,s="#d8483a")
    for k in range(-100,120,30):o+=L(k,-180+abs(k)*.2,k*0.7,0,"#f4f4f4",3,.8)
    for yy in range(-150,0,30):o+=L(-110,yy,110,yy,"#f4f4f4",3,.8)
    return G(o,x,y,s)
def pipes(y=760,n=8):
    o=R(-10,y,1100,1100,"#1a2238")
    for i in range(n):o+=R(-10,y+30+i*40,1100,18,"#4a8ac8",9,3)
    return o
def drip(x,y,s=1): return G(P("M0 -30 Q-18 0 0 12 Q18 0 0 -30Z","#8fd2ff",3),x,y,s)
def card(x,n,t,c): return R(x,230,420,160,c,26,8)+T(x+210,298,n,62,"#fff",sw=9)+T(x+210,368,t,40,"#fff",sw=9)
S=[]
# 1 HOOK: a zombie flat on its back on the ice, Ravi on the machine. clue: locker room door ajar with a white mask in the gap
b=rink(560)+R(860,250,160,260,"#4a3a2c",6,6)+P("M990 250 L1020 250 L1020 510 L990 510Z","#ffd25a")+C(1004,330,14,"#f4f4f4",3)+T(940,240,"LOCKERS",28,"#ffd84a",sw=6)
b+=zombie(420,940,1.1,rot=-78,i=2)+P("M270 980 l-40 30 M300 1000 l-20 50 M560 990 l40 30",sw=8,s="#ffd84a")+T(420,700,"WHOOMP",90,"#ffd84a",-6,sw=16)
b+=machine(800,860,.9)+ravi(800,700,.75,pose="point",mood="happy",look=-5)
S.append(b)
# 2 running onto the ice with Poppy, zombie slipping behind
b=rink(540)+crowd([(150,520,.55),(300,520,.5)],seed=3)+zombie(260,820,1.0,rot=-25,i=4)+P("M190 860 l-30 20 M330 880 l30 20",sw=8,s="#ffd84a")
b+=ravi(620,1000,1.1,pose="hold",mood="shock",walk=14)+poppy(820,1010,.85,pose="up",mood="shock",walk=12)+skates(820,1010,.85)+T(780,420,"RUN!",100,"#ffd84a",5,sw=16)
S.append(b)
# 3 the crowd crowds the boards, slipping; kids safe in middle past the blue line
b=rink(500)+crowd([(80,500,.6),(220,490,.62),(380,500,.6),(540,495,.62),(700,500,.6),(860,490,.62),(1000,500,.6)],seed=8)
b+=zombie(300,700,.8,rot=-30,i=1)+zombie(760,690,.8,rot=28,flip=True,i=5)+T(540,690,"BLUE LINE",40,"#fff",sw=8)
b+=ravi(420,1030,1.0,pose="point",mood="brave",look=-4)+poppy(640,1030,.8,pose="wave",mood="happy",look=-4)+skates(640,1030,.8)
S.append(b)
# 4 true fact: cross-section, inch of ice over cold pipes, chiller humming
b=R(-10,-10,1100,1100,"#2a2f4a")+R(-10,300,1100,120,"#eaf4ff",0,5)+T(980,380,"1 in",48,"#3a6ad0",sw=8)+L(900,300,900,420,"#3a6ad0",6)
b+=R(-10,420,1100,90,"#cfd8e8")+pipes(510,6)+''.join(P(f"M{x} 520 q10 -30 0 -60",sw=4,s="#cfeeff",o=.6) for x in range(60,1080,140))
b+=G(R(-160,-200,320,200,"#5a6a7a",16,6)+''.join(C(-90+k*60,-120,20,"#3a3d4c",4) for k in range(4))+T(0,-30,"CHILLER",34,"#ffd84a",sw=6),540,1000,1)+T(780,930,"hmmm",54,"#cfeeff",-6,sw=10)
b+=T(540,180,"ONE INCH OF ICE",76,"#ffd84a",-2,sw=14)
S.append(b)
# 5 Fort Penguin: nets + mats, popcorn, cocoa
b=rink(460)+R(240,640,620,260,"#3a6ad0",16,6)+R(240,640,620,40,"#5a8af0",16,0)+net(330,900,1.0)+net(770,900,1.0,)
b+=T(550,610,"FORT PENGUIN",60,"#fff",-2,sw=12)+G(EL(0,0,40,48,"#1d1a26",4)+EL(0,10,26,34,"#fff")+P("M-8 -20 L8 -20 L0 -8Z","#f08a2a",3)+C(-10,-26,5,"#fff")+C(10,-26,5,"#fff"),550,760,1.4)
b+=G(R(-40,-80,80,80,"#d8483a",6,5)+''.join(L(x,-80,x,0,"#fff",8) for x in(-20,0,20))+''.join(C(dx,-90,14,"#fff6d8",3) for dx in(-26,-6,14,30)),190,1000,1.1)
b+=poppy(430,1040,.85,pose="hold",mood="happy",look=4)+ravi(700,1040,1.0,pose="hold",mood="happy",look=-4)+G(R(-24,-50,48,50,"#7a4a2a",8,4),760,905,1)
S.append(b)
# 6 goalie skates out of the locker room
b=rink(520)+R(780,200,220,320,"#4a3a2c",6,6)+P("M780 200 L1000 200 L1000 520 L780 520Z","#ffd25a",o=.9)+glow(890,360,200,o=.6)+T(890,180,"LOCKERS",34,"#ffd84a",sw=8)
b+=june(740,900,1.2,pose="wave")+ravi(240,1050,1.05,pose="hug",mood="shock",look=6)+poppy(400,1050,.8,pose="ears",mood="shock",look=6)+skates(400,1050,.8)
b+=R(380,260,320,100,"#fff",40,6)+T(540,325,"I'm June.",46,K,sw=0)
S.append(b)
# 7 June teaches Poppy to skate backwards; mask always on, even sleeping (inset)
b=rink(480)+P("M820 860 q-160 40 -320 0 q-140 -40 -260 10",sw=6,s="#b8d0ee")+june(700,940,1.05,pose="point",flip=True)+poppy(380,960,.85,pose="up",mood="happy",look=6)+skates(380,960,.85)
b+=R(700,150,330,250,"#1a1d34",20,6)+R(720,170,290,210,"#0a0c24",14)+stars(8,360,40).replace('cx="','cx="9')+june(860,370,.5,rot=-70)+T(865,200,"zzz",36,"#cfeeff",sw=6)
b+=T(330,250,"NEVER",80,"#ffd84a",-4,sw=14)+T(330,330,"UNMASKED",62,"#fff",-4,sw=12)
S.append(b)
# 8 the chiller coughs and stops, ice sweats
b=R(-10,-10,1100,1100,"#1e2236")+pipes(760,7)+G(R(-220,-300,440,300,"#5a6a7a",16,6)+''.join(C(-150+k*100,-180,34,"#3a3d4c",4) for k in range(4))+R(-120,-90,240,40,"#2a2d3c",8,4)+C(150,-70,16,"#ff3a4a",4)+glow(150,-70,80,"glowr",1),540,720,1.2)
b+=T(540,190,"COUGH.",110,"#ffd84a",-4,sw=18)+''.join(P(f"M{x} 300 q20 -30 0 -60",sw=10,s="#c8ccd8",o=.6) for x in(400,520,660))+''.join(drip(x,y,1.4) for x,y in((150,880),(950,860),(260,980),(840,1000)))
b+=ravi(160,760,.75,pose="ears",mood="shock",look=6)
S.append(b)
# 9 puddles; one zombie takes a step onto wet ice
b=rink(500,"#d8e8f6")+''.join(EL(x,y,w,22,"#8fb8e8",o=.85) for x,y,w in((200,700,120),(520,760,160),(820,720,110),(380,900,140),(760,940,150)))
b+=crowd([(120,500,.55),(380,495,.55),(640,500,.55),(900,495,.55)],seed=14)+zombie(560,820,1.05,i=7)+P("M500 840 l-20 0 M620 840 l20 0",sw=6,s="#fff")+T(560,350,"STEP.",100,"#ffd84a",-4,sw=16)
b+=ravi(170,1060,.95,pose="hug",mood="shock",look=6)+poppy(920,1060,.75,flip=True,pose="ears",mood="shock",look=-6)
S.append(b)
# 10 Ravi lays a fresh coat with the machine, zombies slide back; gauge reads LOW
b=rink(480)+machine(700,920,1.05,on=True)+ravi(690,730,.8,pose="point",mood="brave",look=-6)+zombie(220,680,.85,rot=-40,i=3)+zombie(400,650,.75,rot=35,flip=True,i=8)
b+=P("M120 720 l-60 -40 M330 690 l-50 -50",sw=8,s="#ffd84a")+G(C(0,0,80,"#f4f4f4",6)+P("M-60 20 A64 64 0 0 1 60 20",sw=10,s="#c43c3c")+L(0,0,-50,-10,K,8)+T(0,60,"LOW",32,"#c43c3c",sw=0),930,300,1)+T(400,200,"ONE LOAD LEFT",64,"#ffd84a",-3,sw=12)
S.append(b)
# 11 June lifts her mask: white eyes, a smile, holds out a key
b=rink(560,"#dfeaf6")+glow(540,600,520,"glowb",.4)+june(540,1060,2.1,mask=False,z=True,pose="reach")
b+=G(C(0,0,30,"url(#brass)",5)+C(0,0,10,"#1d1a26")+R(26,-10,90,20,"url(#brass)",6,4)+R(90,10,14,24,"url(#brass)",4,3),780,700,1.2)+T(830,820,"CHILLER",30,"#ffd84a",sw=6)
b+=poppy(140,1075,.75,pose="hug",mood="shock",look=6)
S.append(b)
# 12 choice
b=rink(520)+R(860,340,180,200,"#4a5a7a",6,6)+T(950,330,"CHILLER",30,"#ffd84a",sw=6)+crowd([(700,520,.55),(820,515,.55),(980,520,.55)],seed=21)
b+=card(70,"1","TRUST JUNE","#2f9a6a")+card(590,"2","STAY ON ICE","#c43c3c")
b+=ravi(260,1060,1.1,pose="point",mood="brave",look=6)+poppy(460,1060,.8,pose="hug",mood="worry",look=6)+june(820,1060,1.05,mask=True,flip=True)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":"Zombie Outbreak: 6 Days Trapped in an Ice Rink","title":"They Can't Walk on Ice. Mostly.","outro":"Trust June or stay? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"b.wav"},open("icerink.json","w"))
    open("b.txt","w").write(" ".join(t for _,t in BEATS))
