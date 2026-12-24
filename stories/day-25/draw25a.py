import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats25a import BEATS,SERIES,TITLE
import json,random
# cast: Mia (orange beanie, purple hoodie), Uncle Ray (teal cap, pink rink-staff shirt, mustache), Leo (yellow beanie, gray hoodie)
def mia(x,y,s=1,skates=True,**k):
    o=person(0,0,1,hat="#f08a2a",hatband="#c86a1a",coat="#7a4fd0",skin="#f2c9a0",hair="#5a3420",**k)
    if skates:o+=''.join(R(dx-34,-8,68,26,"#fff",10,4)+C(dx-20,24,9,"#ff5ac8",3)+C(dx+20,24,9,"#ff5ac8",3) for dx in(-26,26))
    return G(o,x,y,s)
def ray(x,y,s=1.2,**k):
    o=person(0,0,1,hat="#2aa0a0",cap=True,coat="#e05a8a",skin="#c98d5e",mustache="#3a2416",**k)+R(-12,-196,24,40,"#fff",4,3)+T(0,-110,"STAFF",20,"#fff",sw=0)
    return G(o,x,y,s)
def leo(x,y,s=.95,**k): return person(x,y,s,hat="#ffd84a",hatband="#d8b02a",coat="#6a7286",skin="#8a5a3a",**k)
def rink(top=470,dots=True):
    o=R(-10,-10,1100,top+10,"#1e1636")+R(-10,top,1100,700,"#3a2240")
    o+=P(f"M-40 1090 Q540 {top-60} 1120 1090Z","#c8935a",0)+P(f"M60 1090 Q540 {top+20} 1020 1090Z","#e0b070",0,o=.45)
    o+=P(f"M-40 1090 Q540 {top-60} 1120 1090",sw=14,s="#ff5ac8")+P(f"M-40 1090 Q540 {top-60} 1120 1090",sw=4,s="#fff",o=.6)
    if dots:
        r=random.Random(4);o+=''.join(C(r.randint(0,1080),r.randint(top+40,1080),r.choice([6,8,10]),r.choice(["#ff5ac8","#5ad0ff","#ffd84a","#3ac06a"]),o=.5) for _ in range(40))
    return o
def disco(x,y,r=70,lit=True):
    o=L(x,0,x,y-r,"#aaa",4)+C(x,y,r,"#c8ccd8",5)
    for i in range(-3,4):o+=L(x-r*.95,y+i*r/4,x+r*.95,y+i*r/4,"#8a90a4",3)
    for i in range(-3,4):o+=P(f"M{x+i*r/4} {y-r} Q{x+i*r/2.4} {y} {x+i*r/4} {y+r}",sw=3,s="#8a90a4")
    if lit:o+=glow(x,y,r*2.6)+''.join(L(x,y,x+dx,y+dy,c,6,o=.55) for dx,dy,c in((-380,520,"#ff5ac8"),(300,560,"#5ad0ff"),(-160,620,"#ffd84a"),(420,300,"#3ac06a"),(-460,220,"#5ad0ff")))
    return o
def speaker(x,y,s=1,boom=False):
    o=R(-70,-200,140,200,"#2a2d3c",14,6)+C(0,-140,34,"#5a5f70",5)+C(0,-140,12,K)+C(0,-60,48,"#5a5f70",5)+C(0,-60,18,K)
    if boom:o+=''.join(P(f"M{80+i*30} {-170+i*-10} q{30} {60+i*20} 0 {130+i*40}",sw=7,s="#ffd84a") for i in range(3))
    return G(o,x,y,s)
def booth(x,y,s=1):
    o=R(-260,-260,520,260,"#2a1e44",16,6)+R(-230,-230,460,110,"#140f22",10,4)+C(-110,-175,44,K,4)+C(-110,-175,14,"#e0383a")+C(110,-175,44,K,4)+C(110,-175,14,"#3ac06a")
    o+=''.join(R(-40+i*30,-215,16,70,"#5a5f70",4,0)+R(-44+i*30,-190+(i*17%40),24,14,"#ffd84a",3,2) for i in range(3))+T(0,-50,"DJ",60,"#ff5ac8",sw=0)
    return G(o,x,y,s)
def lockers(x,y,n=5):
    o=''
    for i in range(n):o+=R(x+i*90,y-300,84,300,["#3a6ab0","#ff5ac8","#3ac06a","#ffd84a","#7a4fd0"][i%5],6,5)+R(x+i*90+20,y-270,44,10,K,3)+R(x+i*90+20,y-250,44,10,K,3)+C(x+i*90+66,y-150,7,K)
    return o
def record(x,y,r=60): return C(x,y,r,"#141018",5)+C(x,y,r*.75,"none",2,"#3a3448")+C(x,y,r*.5,"none",2,"#3a3448")+C(x,y,r*.28,"#e0383a",3)+C(x,y,5,"#fff")
def card(x,n,t,c): return R(x,190,440,170,c,26,8)+T(x+220,262,n,62,"#fff",sw=9)+T(x+220,334,t,38,"#fff",sw=9)
S=[]
# 1 hook: Christmas Eve, empty rink, doors rattle
b=rink()+disco(540,170,60,False)+''.join(C(x,40,9,c,2) for x,c in zip(range(30,1080,60),["#e0383a","#3ac06a","#ffd84a","#5ad0ff"]*5))
b+=R(820,240,240,320,"#9fc8e8",6,6,o=.9)+T(940,220,"RATTLE",44,"#ff6a5a",8,sw=10)+P("M820 300 l-20 -10 M820 420 l-24 0 M820 520 l-20 10",sw=6,s="#ffd84a")
b+=R(60,250,300,120,"#140f22",20,5)+T(210,330,"STARLIGHT",44,"#ff5ac8",-3,sw=0)
b+=mia(380,1050,1.0,pose="ears",mood="shock",look=12)+ray(640,1060,1.1,pose="wave",mood="happy",look=10)
S.append(b)
# 2 glass doors full of them, up into the DJ booth
b=R(-10,-10,1100,1100,"#1e1636")+R(40,120,560,640,"#9fc8e8",10,6,o=.85)+L(320,120,320,760,K,8)
b+=crowd([(120,760,.6),(240,770,.65),(380,760,.6),(500,770,.62)],seed=41)
b+=''.join(G(EL(0,0,16,22,"#a9c48f",3)+''.join(EL(dx,-26,5,12,"#a9c48f",3) for dx in(-11,-4,4,11)),x,y) for x,y in((150,400),(330,360),(480,420)))
b+=R(-10,760,1100,330,"#3a2240")+booth(840,520,.8)+''.join(L(700,600+i*90,980,600+i*90,"#c8c8d0",10) for i in range(5))+L(700,560,700,1080,"#c8c8d0",10)+L(980,560,980,1080,"#c8c8d0",10)
b+=ray(840,860,.8,pose="pull",mood="brave")+mia(760,1060,.75,pose="up",mood="shock",skates=False)+T(540,70,"UP TO THE DJ BOOTH",50,"#ffd84a",-2,sw=11)
S.append(b)
# 3 inside by the skate lockers, BOOM from a speaker, heads turn
b=R(-10,-10,1100,1100,"#2a1e3a")+lockers(20,760)+R(-10,760,1100,330,"#3a2240")+speaker(900,760,1.4,True)
b+=crowd([(240,980,.7),(470,960,.68),(680,990,.72)],seed=7)+T(820,330,"BOOM",86,"#ff6a5a",-6,sw=14)+T(540,90,"EVERY HEAD TURNS",52,"#ff6a5a",-2,sw=12)
S.append(b)
# 4 song on the far speakers, crowd stumbles to the far wall
b=rink()+speaker(160,560,.8,True)+''.join(T(260+i*60,420-i*30,"♪",60,"#ffd84a",i*10,sw=6) for i in range(3))
b+=crowd([(150,640,.4),(220,660,.42),(300,640,.4),(120,700,.45),(260,710,.44)],seed=12)
b+=booth(820,460,.6)+ray(820,320,.5,pose="point",mood="brave",flip=True)+mia(560,1060,.9,pose="hug",mood="worry")
S.append(b)
# 5 snack bar raid on skates
b=R(-10,-10,1100,1100,"#2a1e3a")+R(-10,560,1100,520,"#5a3b2c")+R(-10,540,1100,40,"#7a4a34",0,4)
b+=R(80,120,920,180,"#140f22",20,6)+T(540,235,"SNACK BAR",72,"#ffd84a",0,sw=0)
b+=''.join(R(x,360,110,150,"#ffd84a",14,5)+EL(x+55,430,36,22,"#f2c26a",3) for x in(110,250))+''.join(R(x,400,70,110,"#f08a2a",10,5)+R(x,420,70,24,"#fff",0,0) for x in(720,800,880))
b+=mia(540,1050,1.15,pose="hold",mood="happy")+''.join(EL(540+dx,890+dy,40,26,"#f2c26a",4) for dx,dy in((-30,0),(30,-10),(0,-40)))
b+=crowd([(960,980,.6)],seed=2)+T(240,1000,"x11",70,"#fff",-8,sw=12)+P("M360 1040 l-120 0 M380 1000 l-90 0",sw=6,s="#fff",o=.6)
S.append(b)
# 6 the record crate: counting minutes
b=R(-10,-10,1100,1100,"#2a1e44")+R(100,640,420,300,"#8a5a3a",12,6)+''.join(R(130+i*36,560,30,120,["#e0383a","#5ad0ff","#ffd84a","#3ac06a","#ff5ac8"][i%5],4,4) for i in range(10))
b+=R(580,120,440,560,"#fffaf0",16,6)+T(800,190,"MINUTES",50,"#2a3a8a",0,sw=0)+''.join(L(630+i*30,250,630+i*30,340,"#2a3a8a",7) for i in range(12))+P("M620 320 L980 270",sw=7,s="#e0383a")
b+=T(800,460,"1 SONG =",48,"#e0383a",0,sw=0)+T(800,530,"4 MIN",58,"#e0383a",0,sw=0)+record(310,420,90)
b+=ray(300,1075,.9,pose="point",mood="calm",flip=False)+mia(820,1060,.8,pose="hold",mood="worry",flip=True)
S.append(b)
# 7 disco ball lights up by itself, nobody at the booth
b=rink()+disco(540,190,80,True)+booth(870,440,.5)+T(870,250,"EMPTY",40,"#5ad0ff",0,sw=8)
b+=crowd([(120,640,.38),(200,650,.4),(90,700,.42)],seed=5)+mia(300,1050,1.0,pose="ears",mood="shock",look=12)+ray(560,1060,1.05,pose="down",mood="shock",look=10)
S.append(b)
# 8 request board: Play one for Mia
b=R(-10,-10,1100,1100,"#140f22")+R(120,110,840,560,"#5a3b2c",16,6)+R(150,140,780,500,"#1e3a2a",8,0)+T(540,220,"REQUESTS",52,"#fffaf0",0,sw=0,)
b+=T(540,330,"skate party",40,"#cfe8c8",-2,sw=0)+T(540,410,"more cheese",40,"#cfe8c8",2,sw=0)+T(540,540,"PLAY ONE FOR MIA",56,"#ffd84a",-3,sw=0)
b+=mia(380,1050,.95,pose="hug",mood="shock",look=-4)+ray(660,1075,1.0,pose="down",mood="worry",look=-6)+T(540,1020,"",10)
S.append(b)
# 9 Ray returns from the main switch, holding his arm
b=R(-10,-10,1100,1100,"#262236")+R(60,140,260,400,"#3a3d4c",14,6)+R(150,240,80,180,"#e0383a",12,5)+T(190,580,"MAIN",40,"#ffd84a",sw=8)+P("M120 140 l40 -60 M260 140 l-30 -70",sw=8,s="#ffd84a")
b+=ray(560,1075,1.2,pose="hug",mood="sad",look=-10)+C(560,930,22,"#2a2d3c",4)+mia(880,1050,.9,pose="reach",mood="worry",flip=True,look=-8)
b+=R(560,150,460,140,"#fff",26,6)+T(790,210,"just a",44,K,sw=0)+T(790,265,"scratch",44,K,sw=0)
S.append(b)
# 10 speaker room under the stage: Leo behind the wires
b=R(-10,-10,1100,1100,"#120e1c")+''.join(speaker(x,y,.9) for x,y in((150,520),(930,520),(540,400)))+R(-10,600,1100,480,"#2a1e2a")+glow(420,860,260)
b+=''.join(P(f"M{x} 600 Q{x+60} {700+i*20} {x+20} 1080",sw=8,s=c) for i,(x,c) in enumerate(((200,"#e0383a"),(420,"#3ac06a"),(640,"#5ad0ff"),(860,"#ffd84a"))))
b+=leo(720,1060,1.1,pose="hold",mood="calm",look=-10)+record(720,890,44)+mia(300,1050,1.0,pose="point",mood="shock",skates=False)+C(380,860,18,"#fff3b0",3)
b+=T(540,90,"BEHIND THE WIRES",52,"#ffd84a",-2,sw=12)
S.append(b)
# 11 choice: van or wait for Ray
b=rink(dots=False)+disco(540,90,40,False)+ray(930,1060,.8,pose="hug",mood="sad",flip=True,look=4)
b+=card(70,"1","SKATE FOR THE VAN","#2f6a9a")+card(570,"2","WAIT FOR RAY","#c43c3c")
b+=mia(380,1050,1.05,pose="point",mood="brave")+leo(600,1060,.9,pose="hold",mood="worry")+record(600,920,36)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Van or Ray? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("roller-rink.json","w"))
