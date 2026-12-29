import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats30a import BEATS,SERIES,TITLE
import json,random
# cast: Jun (green beanie, red hoodie), Tess (blue PETS apron, glasses, brown hair, no hat), Mr. Bell (navy mail cap, blue coat, gray mustache, mail bag), Captain the parrot
def jun(x,y,s=.78,**k): return person(x,y,s,hat="#3ac06a",hatband="#2a9a52",coat="#e0483a",skin="#e8b890",**k)
def tess(x,y,s=.95,**k):
    o=person(0,0,1,hat=None,coat="#3a7ae0",skin="#e8b890",hair="#5a3020",glasses=True,**k)+P("M-52 -262 Q0 -318 52 -262 Q30 -290 0 -292 Q-30 -290 -52 -262Z","#5a3020",4)+T(0,-120,"PETS",20,"#fff",sw=0)
    return G(o,x,y,s)
def bell(x,y,s=1.0,cold=False,**k):
    o=person(0,0,1,hat="#1d2a50",cap=True,coat="#4e6aa0",skin="#b8c8b0" if cold else "#d8a070",mustache="#a8a8b0",**k)+R(30,-150,60,70,"#a07a4a",8,4)+L(-40,-196,60,-120,"#7a5a3a",6)
    return G(o,x,y,s)
def parrot(x,y,s=1,talk=False):
    o=EL(0,0,34,48,"#3ac06a",4)+C(0,-50,26,"#3ac06a",4)+P("M18 -54 Q44 -46 22 -30Z","#ffd84a",4)+C(6,-56,6,"#fff",2)+C(8,-56,3,K)+P("M-20 30 L-40 90 L-6 40Z","#e0483a",4)+P("M-30 -10 Q-58 20 -24 34Z","#3a7ae0",4)
    if talk:o+=T(90,-80,"HELLO!",34,"#fff",sw=8)
    return G(o,x,y,s)
def store(c="#2c3040"): return R(-10,-10,1100,1100,c)+R(-10,-10,1100,70,"#1c2030")+''.join(R(x,24,150,16,"#fff3b0",8,3) for x in(120,480,840))+R(-10,770,1100,400,"#4a4038")+''.join(R(x,770+((x//100)%2)*50,100,50,"#5a4c40") for x in range(0,1100,100))
def tank(x,y,w=200,h=130,kind="fish",heat=False):
    o=R(x,y,w,h,"#2a6a8a",8,6)+R(x+8,y+8,w-16,h-16,"#6ac8e0",4,0,o=.55)
    if kind=="fish":o+=''.join(EL(x+40+i*55,y+50+(i%2)*30,18,10,["#ff8a2a","#ffd84a","#ff6aa8"][i%3],3)+P(f"M{x+22+i*55} {y+50+(i%2)*30} l-14 -10 l0 20Z",["#ff8a2a","#ffd84a","#ff6aa8"][i%3],3) for i in range((w-40)//55))
    if kind=="lizard":o+=P(f"M{x+30} {y+h-26} Q{x+w/2} {y+h-60} {x+w-40} {y+h-30} l20 0",sw=16,s="#7ac04a")+C(x+w-30,y+h-34,12,"#7ac04a",3)
    if heat:o+=glow(x+w/2,y,90,"glowr",o=.8)+R(x+w/2-30,y-20,60,20,"#3a3a3a",6,3)
    return o+R(x,y+h,w,16,"#5a5f6a",3,4)
def cage(x,y,w=170,h=150):
    o=R(x,y+h-20,w,26,"#e0483a",6,4)+P(f"M{x} {y+h-20} L{x} {y+30} Q{x+w/2} {y-30} {x+w} {y+30} L{x+w} {y+h-20}",sw=6,s="#c8cdd6")
    return o+''.join(L(x+i*w/6,y+20,x+i*w/6,y+h-20,"#c8cdd6",3) for i in range(1,6))+EL(x+w/2,y+h-40,30,22,"#f3c890",3)+C(x+w/2-12,y+h-48,3,K)+C(x+w/2+12,y+h-48,3,K)
def window(x,y,w,h,frost=False):
    o=R(x-14,y-14,w+28,h+28,"#7a8290",8,6)+R(x,y,w,h,"url(#sky)",4,4)+snow(16,int(x),y,y+h)
    if frost:o+=R(x,y,w,h,"#dbe6f5",4,0,o=.35)
    return o
def sign(x,y,t,c="#3a7ae0",w=320): return R(x-w/2,y-40,w,76,c,14,5)+T(x,y+12,t,40,"#fff",sw=0)
def vent(x,y): return R(x,y,140,90,"#8a8f9a",6,5)+''.join(L(x+12,y+18+i*18,x+128,y+18+i*18,K,4) for i in range(4))+''.join(P(f"M{x+30+i*40} {y} q-20 -40 0 -80 q20 -40 0 -80",sw=10,s="#fff",o=.45) for i in range(3))
def card(x,n,t,c): return R(x,330,440,170,c,26,8)+T(x+220,402,n,62,"#fff",sw=9)+T(x+220,474,t,30,"#fff",sw=9)
def drain(x,y): return EL(x,y,90,24,"#3a3d4c",4)+''.join(P(f"M{x-40+i*40} {y-10} q-20 -50 0 -100 q20 -50 0 -100",sw=12,s="#fff",o=.4) for i in range(3))
S=[]
# 1 inside store, Jun & Tess, window shows grays heading to bakery vent
b=store()+window(470,150,580,470)+R(470,500,580,120,"#dbe6f5",0,0)+R(820,330,230,290,"#7a4a3a",4,5)+T(935,380,"BAKERY",30,"#ffd84a",sw=0)+vent(860,420)
b+=crowd([(620,620,.36),(720,615,.35),(800,625,.36)],seed=4)+R(560,520,170,90,"#5a6a8a",14,4)+C(600,612,18,"#2a2d3c",3)+C(690,612,18,"#2a2d3c",3)
b+=tank(30,440,240,140,"fish")+sign(240,300,"PAWS + CLAWS","#e0483a",380)+tess(200,1050,.92,pose="point",mood="shock",look=16)+jun(400,1050,.75,pose="hug",mood="worry",look=14)
b+=T(540,720,"STRAIGHT TO THE WARM VENT",44,"#ffd84a",sw=11)
S.append(b)
# 2 Tess turns heater off: thermostat close-up, CLICK
b=store("#262a38")+R(300,180,480,420,"#e8e8e8",30,8)+C(540,390,150,"#3a3d4c",6)+C(540,390,120,"#1c2238",4)+T(540,410,"OFF",80,"#6ac8ff",sw=0)+L(540,390,460,320,"#e0483a",10)
b+=T(820,250,"CLICK",58,"#ffd84a",12,sw=11)+tess(840,1060,.95,pose="reach",mood="brave",look=-16,flip=True)+jun(200,1060,.72,pose="ears",mood="shock",look=10)
b+=T(540,720,"HEATER OFF",56,"#fff",sw=11)
S.append(b)
# 3 the rule: forty animals with heat lamps
b=store()+''.join(tank(40+i*340,300,280,130,["lizard","fish","lizard"][i],heat=True) for i in range(3))+''.join(cage(80+i*330,480,190,150) for i in range(3))
b+=T(540,258,"FORTY ANIMALS NEED HEAT",48,"#ffd84a",sw=11)+tess(160,1060,.9,pose="down",mood="worry",look=10)+jun(920,1060,.72,pose="up",mood="shock",look=-10)
S.append(b)
# 4 back room: lizards in sweaters, hamsters in mittens, tiny heater, towels at door
b=R(-10,-10,1100,1100,"#3a2c2a")+R(-10,760,1100,400,"#5a4436")+R(860,200,200,560,"#6a4a3a",8,8)+''.join(R(850,700+i*24,220,26,c,10,3) for i,c in enumerate(["#ff8aa8","#6ac8e0","#ffd84a"]))
b+=R(420,560,160,150,"#e8e8e8",18,6)+R(440,590,120,60,"#ff5a3a",10,3,o=.9)+glow(500,620,160,"glowr",o=.7)
b+=EL(220,690,110,40,"#7ac04a",4)+C(320,670,34,"#7ac04a",4)+C(330,662,5,K)+R(150,640,140,60,"#e0483a",20,4)+''.join(L(160+i*26,644,160+i*26,696,"#fff",3,o=.7) for i in range(5))
b+=EL(720,690,60,46,"#f3c890",4)+C(700,672,4,K)+C(740,672,4,K)+R(670,700,40,30,"#3a7ae0",12,3)+R(730,700,40,30,"#3a7ae0",12,3)
b+=jun(380,1060,.72,pose="hold",mood="happy",look=6)+tess(620,1060,.85,pose="hold",mood="calm",look=-6)+T(540,258,"LIZARDS IN SWEATERS",52,"#ffd84a",sw=11)
S.append(b)
# 5 breakfast cereal, Captain says hello
b=R(-10,-10,1100,1100,"#3a2c2a")+R(-10,760,1100,400,"#5a4436")+R(120,640,840,40,"#8a6a4a",10,6)+EL(420,620,90,30,"#f4f4f4",5)+''.join(C(380+i*20,606,9,"#f3c06a",2) for i in range(5))+R(600,480,120,160,"#ffd84a",8,5)+T(660,570,"O's",34,"#e0483a",sw=0)
b+=parrot(780,560,1.3,talk=True)+jun(250,1060,.72,pose="ears",mood="shock",look=12)+tess(920,1070,.85,pose="down",mood="shock",look=-12)+T(540,258,"EVERY HOUR: HELLO",52,"#fff",sw=11)
S.append(b)
# 6 outside: grays circle steaming drains like a campfire
b=R(-10,-10,1100,1100,"url(#sky)")+stars(30,300,8)+R(-10,600,1100,500,"url(#snowg)")+''.join(R(x,300,180,300,"#3a3456",4,4)+R(x+50,360,40,50,"#ffd25a",3,0,o=.5) for x in(-20,330,700,900))
b+=drain(300,820)+drain(780,860)+crowd([(180,860,.42),(420,850,.42),(300,920,.45),(660,890,.42),(900,900,.42),(780,960,.46)],seed=9)+snow(40,6)
b+=R(-10,-10,1100,1100,"#dbe6f5",0,0,o=.12)+T(540,258,"LIKE A CAMPFIRE",58,"#ffd84a",sw=11)
S.append(b)
# 7 Mr. Bell taps the glass, shivering
b=store("#262a38")+window(250,160,600,560)+bell(560,690,.95,pose="wave",mood="sad",look=0)+''.join(L(430+i*16,330,450+i*16,316,"#fff",4) for i in range(3))
b+=T(540,258,"TAP. TAP. TAP.",56,"#ffd84a",sw=11)+tess(150,1070,.9,pose="point",mood="shock",look=16)+jun(920,1070,.72,pose="hug",mood="worry",look=-16)
S.append(b)
# 8 Mr. Bell in dog blankets, tells the truck story (thought bubble truck + grays)
b=R(-10,-10,1100,1100,"#3a2c2a")+R(-10,760,1100,400,"#5a4436")+bell(300,1040,1.0,pose="hold",mood="worry",look=10)+P("M200 900 Q300 760 400 900 L420 1040 L180 1040Z","#ff8aa8",5)+''.join(C(230+i*40,960,8,"#fff",o=.8) for i in range(5))
b+=EL(720,400,320,220,"#f4f4f4",6)+C(470,620,26,"#f4f4f4",5)+C(420,680,14,"#f4f4f4",4)+R(560,330,200,100,"#4e6aa0",10,5)+C(600,440,22,"#2a2d3c",4)+C(720,440,22,"#2a2d3c",4)+glow(600,410,70,"glowr",o=.8)
b+=G(zombie(0,0,.36,i=1)+zombie(90,10,.34,i=2)+zombie(170,0,.36,i=4),800,470)+T(660,520,"WARM ENGINE",30,K,sw=0)
b+=jun(920,1060,.7,pose="down",mood="shock",look=-12)+T(540,258,"THEY CHASED HIS TRUCK",50,"#ffd84a",sw=11)
S.append(b)
# 9 night: faces pressed to the window, all looking at Jun and Tess
b=store("#1c1e2c")+window(120,140,840,520)+crowd([(240,640,.5),(400,630,.52),(560,645,.5),(720,630,.52),(880,640,.5)],seed=14)
b+=jun(380,1070,.74,pose="hug",mood="shock",look=0)+tess(660,1070,.9,pose="hug",mood="shock",look=0)+T(540,258,"ALL LOOKING AT US",52,"#ff9a7a",sw=11)
S.append(b)
# 10 the reveal: Mr. Bell by the glass, pale, faces ignore him
b=store("#1c1e2c")+window(560,160,500,520)+crowd([(680,650,.46),(820,640,.46),(960,650,.46)],seed=15)+bell(480,1050,1.0,cold=True,pose="down",mood="calm",look=-14)
b+=jun(150,1070,.72,pose="ears",mood="shock",look=16)+R(-10,-10,1100,1100,"#6ac8ff",0,0,o=.08)+T(540,258,"HE WASN'T WARM AT ALL",50,"#ffd84a",sw=11)
S.append(b)
# 11 choice cards
b=store("#1c1e2c")+R(860,180,200,580,"#6a4a3a",8,8)+tess(860,1060,.9,pose="hold",mood="brave",look=-12)+bell(560,1050,.95,cold=True,pose="down",mood="happy",look=0)+jun(200,1060,.72,pose="hug",mood="worry",look=14)
b+=card(70,"1","KEEP HIM INSIDE","#2f6a9a")+card(570,"2","WALK HIM OUT","#c43c3c")+T(540,258,"WHAT WOULD YOU DO?",52,"#fff",sw=11)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Keep him inside or walk him out? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("pet-store.json","w"))
