import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats24b import BEATS,SERIES,TITLE
import json
# cast: Theo (green beanie, gray hoodie), June (teal beanie, yellow raincoat, braids), Gus (red projectionist cap, white mustache, vest)
def theo(x,y,s=1,**k): return person(x,y,s,hat="#3ac06a",hatband="#2a9a50",coat="#8a8f9e",skin="#f2c9a0",**k)
def june(x,y,s=1.12,**k): return person(x,y,s,hat="#2ab0b8",hatband="#1a8a90",coat="#ffcc2a",skin="#f2c9a0",braids=True,hair="#7a3e22",**k)
def gus(x,y,s=1.15,z=False,**k): return person(x,y,s,hat="#c8383a",cap=True,coat="#6a3a5a",skin="#a9c48f" if z else "#e8b48a",mustache="#f4f4f4",zombie=z,**k)
def screen(x0=140,y0=80,x1=940,y1=440,lit=True,scene=True):
    o=R(x0-40,y0-30,x1-x0+80,y1-y0+60,"#7a1a2a",10,6)+R(x0,y0,x1-x0,y1-y0,"#dff2ff" if lit else "#0a0a12",4,5)
    if lit and scene:
        cx=(x0+x1)/2;o+=R(x0,y1-80,x1-x0,80,"#ffffff",0,0)+C(cx,y1-130,70,"#fff",5)+C(cx,y1-240,50,"#fff",5)+C(cx-18,y1-250,6,K)+C(cx+18,y1-250,6,K)+P(f"M{cx-6} {y1-235} l30 8 l-30 8Z","#ff8a2a",3)
        o+=G(R(-40,-10,80,14,K,4)+R(-26,-60,52,52,K,6),cx+90,y1-300,1,rot=25)
    if lit:o+=P(f"M{x0} {y1} L{x0-120} 1090 L{x1+120} 1090 L{x1} {y1}Z","#cfe8ff",0,o=.12)
    return o
def seats(y0=620,rows=3,glowing=True):
    o=''
    for r in range(rows):
        y=y0+r*150
        for x in range(-40,1120,120):o+=R(x,y,100,120,"#9a2a3a",20,5)+R(x+6,y+90,88,60,"#7a1a2a",10,4)
    return o
def seatheads(pts,seed=5,blue=True):
    r=random.Random(seed);o=''
    for x,y in pts:
        o+=G(zombie(0,0,1,r.choice(["#5b6b5a","#6b5a6a","#4e6078","#75614c"]),i=r.randint(0,11)),x,y,.55)
    return o
def booth(x0=0,y0=0):
    o=R(-10,-10,1100,1100,"#1e1a2a")+R(560,120,440,300,"#0a0a12",14,6)+P("M560 270 L1090 120 L1090 420Z","url(#beam)",0,o=.9)
    o+=R(140,480,360,260,"#5a5f70",30,6)+C(240,560,70,"#3a3d4c",6)+C(400,560,70,"#3a3d4c",6)+C(240,560,22,"#8a8a9a")+C(400,560,22,"#8a8a9a")+R(470,580,110,60,"#3a3d4c",10,5)+glow(560,610,90)
    o+=R(160,740,320,360,"#3a3d4c",0,5)+R(-10,880,1100,220,"#2a2638")
    return o
def reel(x,y,s=1,rot=0):
    o=C(0,0,110,"#9aa2b4",6)+C(0,0,22,"#3a3d4c",4)+''.join(C(60*math.cos(a),60*math.sin(a),24,"#3a3d4c",4) for a in(0,2.09,4.19))
    return G(o,x,y,s,rot=rot)
def card(x,n,t,c): return R(x,200,420,170,c,26,8)+T(x+210,270,n,62,"#fff",sw=9)+T(x+210,342,t,40,"#fff",sw=9)
S=[]
# 1 HOOK: dark theater, every seat full of them, faces lit by the screen; Theo and June peek from the aisle
b=R(-10,-10,1100,1100,"#140f22")+screen()+seats(560,3)+seatheads([(x,690) for x in range(20,1100,120)]+[(x,840) for x in range(80,1100,240)],seed=11)
b+=june(100,1075,.9,pose="ears",mood="shock",look=6)+theo(240,1075,.8,pose="hug",mood="shock",look=6)+T(540,530,"THEY SAT DOWN",64,"#ffd84a",-3,sw=14)
S.append(b)
# 2 doors bang open, people stumble in; Gus waves them up the stairs
b=R(-10,-10,1100,1100,"#2a1a2a")+R(60,140,420,700,"#7a1a2a",10,6)+R(80,160,180,660,"#9a2a3a",6,4)+R(280,160,180,660,"#9a2a3a",6,4)+glow(270,500,260,"glowr",.6)
b+=crowd([(200,880,.6),(340,900,.62),(270,960,.7)],seed=22)+T(270,110,"BANG",70,"#ff6a5a",-6,sw=14)
b+=''.join(R(560+i*70,1000-i*70,500,70,"#5a3a4a",0,4) for i in range(7))+gus(860,640,.85,pose="wave",mood="brave")+june(640,950,.75,pose="up",mood="shock")+theo(740,880,.65,pose="up",mood="shock")
S.append(b)
# 3 they shuffle into the seats and sit, every face turned to the screen
b=R(-10,-10,1100,1100,"#140f22")+screen(200,60,880,360)+seats(520,4)+seatheads([(x,640) for x in range(80,1100,240)]+[(x,790) for x in range(20,1100,120)]+[(x,940) for x in range(140,1100,240)],seed=33)
b+=zombie(1000,1080,.7,"#4e6078",pose="down",i=3)+T(540,470,"ONE BY ONE",60,"#ffd84a",-2,sw=12)
S.append(b)
# 4 they follow light: blue glow on gray faces, Gus explains in the booth
b=booth()+gus(760,880,1.0,pose="point",mood="brave",flip=True)+R(560,140,440,260,"#cfe8ff",14,0,o=.12)
b+=''.join(G(EL(0,0,46,56,"#a9c48f",4)+C(-16,-8,10,"#f6f6ee",3)+C(16,-8,10,"#f6f6ee",3),x,330,1) for x in(640,760,880,980))+''.join(glow(x,330,80,"glowb",.8) for x in(640,760,880,980))
b+=R(120,120,400,140,"#fff",26,6)+T(320,180,"they follow",46,K,sw=0)+T(320,240,"the light",46,K,sw=0)
S.append(b)
# 5 same cartoon over and over: June says every line
b=R(-10,-10,1100,1100,"#1e1a2a")+screen(100,60,980,520)+R(-10,600,1100,500,"#2a2638")
b+=june(330,1075,1.1,pose="up",mood="happy")+theo(720,1075,1.0,pose="down",mood="calm",blink=True)
b+=R(140,560,380,110,"#fff",24,5)+T(330,630,"MY HAT!",54,"#e0383a",-4,sw=0)+T(860,640,"again...",40,"#cfeeff",4,sw=8)+T(540,40,"x 47",50,"#ffd84a",0,sw=10)
S.append(b)
# 6 popcorn run + reel lesson
b=R(-10,-10,1100,1100,"#2a1a2a")+R(40,300,360,480,"#e0383a",20,6)+R(70,330,300,260,"#fff6c8",10,4)+''.join(C(110+(i%6)*45,380+(i//6)*45,22,"#fffbe8",3) for i in range(24))+T(220,690,"POP",60,"#ffd84a",0,sw=10)
b+=theo(300,1075,.9,pose="hold",mood="happy")+R(230,910,140,120,"#e0383a",10,4)+''.join(C(250+i*25,905,14,"#fffbe8",2) for i in range(5))
b+=reel(760,340,1.4)+gus(760,1075,1.0,pose="point",mood="happy")+R(560,540,400,110,"#fff",24,5)+T(760,610,"20 MINUTES",50,K,sw=0)
S.append(b)
# 7 bulb flickers; Gus heads to the basement with a flashlight
b=booth()+''.join(P(f"M{x} {y} l18 -26 l-10 0 l18 -30",sw=7,s="#ffd84a") for x,y in((560,470),(620,540),(500,420)))
b+=R(860,420,200,480,"#0e0a18",6,6)+''.join(L(880,440+i*50,1040,440+i*50,"#3a3448",8) for i in range(9))
b+=gus(900,880,1.0,pose="point",mood="brave",flip=False)+glow(1010,640,90,"glow",.8)+theo(110,1075,.85,pose="reach",mood="worry",look=6)
b+=R(300,40,520,130,"#fff",26,6)+T(560,95,"if it goes dark,",44,K,sw=0)+T(560,150,"HIDE",50,"#e0383a",sw=0)
S.append(b)
# 8 black screen; every seat creaks; they stand up
b=R(-10,-10,1100,1100,"#07060c")+screen(140,80,940,440,False)+seats(600,3)
b+=crowd([(120,820,.6),(330,830,.62),(540,820,.6),(750,830,.62),(960,820,.6)],seed=88)
b+=''.join(C(x,y,8,"#f6f6ee",o=.9) for x,y in((110,690),(132,690),(322,700),(344,700),(530,690),(552,690),(742,700),(764,700),(950,690),(972,690)))
b+=T(540,300,"CREAK",90,"#ff6a5a",0,sw=16)
S.append(b)
# 9 June on stage waving her phone light like a sparkler; heads turn to follow
b=R(-10,-10,1100,1100,"#0a0814")+R(60,380,960,240,"#5a3a2a",10,6)+R(60,380,960,30,"#7a4a3a",0,0)
b+=june(540,600,1.15,pose="wave",mood="brave")+glow(645,280,190,"glow",1)+''.join(L(645,280,645+120*math.cos(a),280+120*math.sin(a),"#fff6c8",6,o=.8) for a in [i*0.785 for i in range(8)])
b+=crowd([(140,1000,.65),(360,1010,.68),(720,1010,.68),(940,1000,.65)],seed=99)+T(540,120,"THIS WAY!",64,"#ffd84a",-4,sw=12)
S.append(b)
# 10 Gus in row F, gray face, still wearing his cap, laughing
b=R(-10,-10,1100,1100,"#140f22")+screen(160,40,920,360)+seats(520,4)+seatheads([(x,640) for x in(80,320,800,1040)]+[(x,940) for x in(140,380,860)],seed=10)
b+=G(gus(0,0,1,z=True,pose="down"),560,900,.8)+R(470,560,180,70,"#ffd84a",14,5)+T(560,610,"ROW F",40,K,sw=0)+T(800,520,"ha ha",50,"#cfeeff",8,sw=10)
S.append(b)
# 11 choice: run to June at the fire exit, or stay with the light
b=booth()+R(40,560,180,320,"#3ac06a",6,6)+T(130,620,"EXIT",40,"#fff",sw=8)+glow(130,600,120,"glowb",.4)
b+=card(70,"1","RUN TO JUNE","#2f6a9a")+card(590,"2","STAY","#c43c3c")+reel(760,620,.8)
b+=theo(540,1075,1.1,pose="point",mood="brave",look=-6)+june(120,1060,.5,pose="wave",mood="worry")
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"June or the light? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"/tmp/claude-0/work/b.wav"},open("movie-theater.json","w"))
