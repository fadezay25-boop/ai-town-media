import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats26b import BEATS,SERIES,TITLE
import json,random
# cast: Ava (pink beanie, teal jacket), Grandpa Lou (gray cap, brown coat, white mustache, glasses), Pip (yellow beanie, red jacket, braids)
def ava(x,y,s=.9,**k): return person(x,y,s,hat="#ff6aa8",hatband="#d84a88",coat="#2aa0a0",skin="#f2c9a0",hair="#7a3e22",**k)
def lou(x,y,s=1.05,**k): return person(x,y,s,hat="#8a8f9a",cap=True,coat="#7a5030",skin="#e8b890",mustache="#f4f4f4",glasses=True,scarf="#3ac06a",**k)
def pip(x,y,s=.85,**k): return person(x,y,s,hat="#ffd84a",hatband="#d8b02a",coat="#e0383a",skin="#8a5a3a",braids=True,hair="#2a1a14",**k)
def mountains(night=True):
    o=R(-10,-10,1100,1100,"url(#sky)" if night else "url(#dusk)")+(stars(50,500,5) if night else '')
    o+=P("M-10 700 L220 300 L420 620 L640 220 L900 600 L1090 380 L1090 1090 L-10 1090Z","#8ea2c4",4)
    o+=P("M180 372 L220 300 L262 380 L240 370 L220 390 L200 368Z M600 292 L640 220 L684 300 L660 290 L640 310 L620 290Z","#fff",3)
    o+=P("M-10 860 Q300 760 600 830 T1090 800 L1090 1090 L-10 1090Z","url(#snowg)",0)
    o+=''.join(P(f"M{x} {y} l-26 60 l52 0Z","#2a5a4a",3)+P(f"M{x} {y+30} l-34 70 l68 0Z","#2a5a4a",3) for x,y in((80,820),(160,850),(950,800),(1030,830),(880,840)))
    return o
def cable(y1=180,y2=420): return L(-10,y1,1090,y2,"#2a2d3c",6)+L(-10,y1+14,1090,y2+14,"#2a2d3c",3)
def cabin(x,y,s=1,col="#e0383a",win="#9fc8e8",faces=None,rot=0):
    o=L(0,-130,0,-60,K,8)+R(-30,-140,60,24,"#5a5f70",6,4)+R(-110,-60,220,190,col,30,6)+R(-90,-40,180,90,win,16,5)+L(0,-40,0,50,K,5)
    if faces:o+=faces
    return G(o,x,y,s,rot=rot)
def ltower(x,y,s=1):
    o=P("M-40 0 L-14 -520 L14 -520 L40 0Z","#5a5f70",6)+''.join(L(-30+i*4,-i*100,30-i*4,-i*100-60,"#3a3d4c",5) for i in range(5))+R(-120,-560,240,40,"#5a5f70",8,5)
    o+=''.join(L(-8,-i*60,8,-i*60,"#ffd84a",5) for i in range(1,8))
    return G(o,x,y,s)
def inside():
    o=R(-10,-10,1100,1100,"#c43c3c")+R(80,80,920,560,"#9fc8e8",40,10)+P("M80 520 L300 300 L480 480 L700 260 L1000 520 L1000 640 L80 640Z","#dbe6f5",4)+L(540,80,540,640,K,10)
    o+=R(-10,780,1100,320,"#7a2a2a")+R(60,740,960,80,"#5a3b2c",16,6)
    return o
def station(x,y,s=1,music=False):
    o=R(-220,-260,440,260,"#5a3b2c",10,6)+P("M-260 -260 L0 -380 L260 -260Z","#fff",6)+R(-160,-200,120,100,"#ffd84a",8,5)+R(40,-200,120,100,"#ffd84a",8,5)+T(0,-30,"TOP",44,"#fff",sw=0)
    if music:o+=''.join(T(-200+i*120,-420-i*30,"♪",70,"#ffd84a",i*12,sw=7) for i in range(4))
    return G(glow(0,-150,320,o=.5)+o,x,y,s)
def walkie(x,y,s=1,talk=True):
    o=R(-30,-80,60,120,"#2a2d3c",12,5)+L(16,-80,16,-130,K,8)+R(-18,-60,36,30,"#5ad0ff",4,3)
    if talk:o+=''.join(P(f"M{44+i*20} {-50-i*6} q16 24 0 {50+i*12}",sw=5,s="#ffd84a") for i in range(3))
    return G(o,x,y,s)
def card(x,n,t,c): return R(x,190,440,170,c,26,8)+T(x+220,262,n,62,"#fff",sw=9)+T(x+220,334,t,34,"#fff",sw=9)
S=[]
# 1 gondola stops halfway, Christmas morning
b=mountains(False)+cable(140,520)+cabin(560,420,1.15,faces=ava(-40,48,.25,mood="shock")+lou(40,52,.28,mood="shock"),rot=8)
b+=T(780,640,"CLUNK",70,"#ff6a5a",-8,sw=12)+T(540,175,"STUCK IN THE SKY",60,"#ffd84a",-2,sw=12)
S.append(b)
# 2 below: shuffling to the lift tower
b=mountains()+cable(60,140)+ltower(540,1060,1.0)+crowd([(150,1000,.5),(300,1040,.55),(720,1040,.55),(880,1000,.5),(420,980,.42),(640,975,.42)],seed=51)
b+=cabin(300,190,.55,faces=ava(-40,48,.25,mood="shock",look=6))+T(540,640,"GRAY AND SLOW",54,"#ff6a5a",0,sw=11)
S.append(b)
# 3 inside: terrible joke, counting food
b=inside()+lou(330,1060,1.15,pose="wave",mood="happy")+ava(730,1060,1.05,pose="hold",mood="happy",flip=True)
b+=R(650,840,70,40,"#7a4fd0",6,4)+R(730,840,70,40,"#7a4fd0",6,4)+''.join(C(560+i*40,900,18,"#c8935a",3) for i in range(3))+T(540,190,"SNOWCAPS",64,"#ffd84a",-4,sw=12)+T(540,270,"ba dum tss",38,"#fff",-4,sw=8)
S.append(b)
# 4 walkie: Pip alone in the cabin ahead
b=mountains()+cable(150,330)+cabin(820,420,1.0,col="#3a6ab0",faces=pip(0,50,.27,mood="sad"))+cabin(260,280,1.0,faces=ava(-30,50,.25,mood="worry")+lou(40,52,.28,mood="worry"))
b+=walkie(540,620,1.3)+T(540,800,"PIP, ALL ALONE",58,"#ffd84a",-2,sw=12)+station(980,210,.3)
S.append(b)
# 5 night wind: cabin swings like a bell
b=mountains()+cable(200,380)+''.join(P(f"M{x} {y} q60 -30 120 0 t120 0",sw=6,s="#fff",o=.6) for x,y in((60,540),(600,600),(200,700)))+snow(80,12)
b+=cabin(540,520,1.6,faces=lou(30,52,.28,pose="hug",mood="calm")+ava(-40,48,.25,mood="worry"),rot=-14)+T(540,940,"WHOOOO",70,"#cfeeff",4,sw=12)
S.append(b)
# 6 hundreds under the tower, one slips on the ladder
b=mountains()+ltower(540,1080,1.15)+zombie(560,720,.5,rot=30)+P("M620 720 l60 -20 M620 760 l70 0",sw=6,s="#fff")
b+=crowd([(100,1040,.45),(200,1070,.5),(330,1060,.5),(760,1060,.5),(880,1070,.5),(990,1040,.45),(260,990,.38),(820,990,.38),(420,1000,.36),(680,1000,.36)],seed=66)
b+=T(540,175,"THEY CAN'T CLIMB",60,"#5ad0ff",-2,sw=12)
S.append(b)
# 7 pretzels: nine missed, the tenth lands in Grandpa's hood
b=mountains(False)+cable(220,460)+cabin(230,520,1.1,faces=lou(30,52,.28,mood="shock")+ava(-40,48,.25,mood="happy"))+cabin(840,690,1.1,col="#3a6ab0",faces=pip(0,50,.27,mood="happy"))
b+=P("M760 560 Q520 300 290 440",sw=6,s="#fff",o=.8)+''.join(P(f"M{x-16} {y} q16 -20 32 0 q-16 20 -32 0",'#c8935a',3) for x,y in((640,800),(420,900),(560,950),(700,960)))
b+=T(540,200,"10TH TRY",70,"#ffd84a",-4,sw=13)
S.append(b)
# 8 music from the top: the crowd marches up the path
b=mountains()+station(820,360,.7,True)+P("M100 1080 Q400 820 560 620 T780 380",sw=40,s="#dbe6f5")+P("M100 1080 Q400 820 560 620 T780 380",sw=4,s="#8ea2c4")
b+=crowd([(200,1000,.4),(320,900,.36),(420,800,.32),(500,700,.28),(580,610,.24),(650,520,.2)],seed=71)+T(300,220,"MUSIC",72,"#ffd84a",-6,sw=13)
S.append(b)
# 9 the gondola moves up, Pip cheering on the walkie
b=mountains(False)+cable(820,120)+cabin(300,740,1.05,faces=ava(-40,48,.25,pose="up",mood="happy")+lou(40,52,.28,mood="happy"),rot=-8)+cabin(760,380,.9,col="#3a6ab0",faces=pip(0,50,.27,pose="up",mood="happy"),rot=-8)
b+=P("M120 640 l60 -40 M100 700 l60 -40",sw=8,s="#fff")+T(560,960,"IT MOVES!",70,"#ffd84a",-3,sw=13)+station(1000,140,.3)
S.append(b)
# 10 Pip at the top: don't come up, they're all up here
b=R(-10,-10,1100,1100,"#2a1e3a")+R(-10,700,1100,400,"#5a3b2c")+R(60,120,420,300,"#ffd84a",10,6)+T(270,200,"CONTROL",40,"#2a1e3a",sw=0)+person(270,420,.55,hat="#f08a2a",cap=True,coat="#f08a2a",skin="#8a5a3a",mood="shock",look=12)
b+=crowd([(560,900,.55),(700,940,.6),(860,910,.55),(980,950,.6),(620,800,.4),(900,790,.4)],seed=77)+pip(220,1060,.95,pose="hug",mood="shock",look=12)+walkie(340,880,.9)
b+=T(540,175,"DON'T COME UP",66,"#ff6a5a",-2,sw=13)
S.append(b)
# 11 choice: jump and run, or ride up to help Pip
b=mountains()+cable(560,330)+cabin(540,660,1.0,faces=ava(-40,48,.25,pose="point",mood="brave")+lou(40,52,.28,mood="worry"))+station(1000,560,.4)
b+=EL(540,1000,300,60,"#fff",4)+card(70,"1","JUMP AND RUN","#2f6a9a")+card(570,"2","RIDE UP FOR PIP","#c43c3c")
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Jump or ride up? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("ski-gondola.json","w"))
