import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats28b import BEATS,SERIES,TITLE
import json,random
# cast: Ivy (red beanie, purple coat), Ben (green cap, orange puffer), Biscuit (tan dog, red collar), Mom (teal scarf, gray coat)
def ivy(x,y,s=.85,**k): return person(x,y,s,hat="#e0383a",hatband="#b02a2a",coat="#8a4fd0",skin="#e8b890",hair="#7a3e22",**k)
def ben(x,y,s=.68,**k): return person(x,y,s,hat="#3ac06a",cap=True,coat="#ff8a2a",skin="#e8b890",**k)
def mom(x,y,s=1.0,**k): return person(x,y,s,hat=None,coat="#7a7f8a",skin="#e8b890",hair="#7a3e22",scarf="#2a9a9a",**k)
def dog(x,y,s=1,flip=False,sleep=False,run=False):
    leg=18 if run else 0
    o=EL(0,-60,90,46,"#d8a86a",5)+R(-70+leg,-40,22,50,"#d8a86a",8,4)+R(48-leg,-40,22,50,"#d8a86a",8,4)+R(-40-leg,-40,22,50,"#d8a86a",8,4)+R(20+leg,-40,22,50,"#d8a86a",8,4)
    o+=P("M-86 -70 Q-130 -110 -116 -140",sw=20)+P("M-86 -70 Q-130 -110 -116 -140",sw=12,s="#d8a86a")
    o+=C(84,-104,48,"#d8a86a",5)+EL(64,-140,16,30,"#a0703a",4)+EL(110,-136,16,28,"#a0703a",4)+EL(120,-92,18,14,"#f2d2a8",3)+C(134,-96,7,K)+R(48,-70,60,14,"#e0383a",6,3)
    if sleep:o+=P("M66 -108 q10 8 20 0",sw=4)+P("M98 -108 q10 8 20 0",sw=4)+T(170,-170,"z",40,"#fff",sw=6)+T(200,-210,"z",30,"#fff",sw=5)
    else:o+=C(74,-110,8,K)+C(104,-110,8,K)+C(76,-112,2.5,"#fff")+C(106,-112,2.5,"#fff")
    return G(o,x,y,s,flip)
def tree(x=180,top=200):
    o=R(x-60,top,120,1100,"url(#wood)",10,6)+''.join(P(f"M{x} {yy} Q{x+sx*160} {yy-60} {x+sx*300} {yy-20}",sw=26,s="#3a2a2a") for yy,sx in((top+80,1),(top+40,-1),(top+380,1)))
    return o
def house_box(x,y,w=520,h=360,light=True,inside=''):
    o=R(x-30,y+h-10,w+60,40,"#7a5a3a",8,6)+R(x,y,w,h,"#a0703a",10,6)+''.join(L(x,y+i*40,x+w,y+i*40,"#7a5030",3) for i in range(1,h//40))
    o+=P(f"M{x-40} {y+10} L{x+w/2} {y-160} L{x+w+40} {y+10}Z","#6a3a2a",6)+P(f"M{x-40} {y+10} L{x+w/2} {y-160} L{x+w+40} {y+10}",sw=14,s="#f4f8ff")
    o+=R(x+60,y+70,200,170,"#1c2238" if not light else "#ffd84a",8,6)+inside+L(x+160,y+70,x+160,y+240,"#7a5a3a",6)+R(x+w-160,y+120,110,h-120,"#5a3a2a",6,5)
    if light:o+=glow(x+160,y+150,180,o=.6)
    return o
def yard(top=700,dark=True): return R(-10,-10,1100,top+20,"url(#sky)" if dark else "url(#dusk)")+stars(30,top-260,3)+''.join(R(x,top-h,200,h,"#24203a",4,4)+P(f"M{x-20} {top-h} L{x+100} {top-h-90} L{x+220} {top-h}Z","#1a1830",4)+R(x+70,top-h+50,50,50,"#ffd84a",3,0,o=.6) for x,h in((560,230),(840,200)))+R(-10,top,1100,1100-top,"url(#snowg)")
def card(x,n,t,c): return R(x,190,440,170,c,26,8)+T(x+220,262,n,62,"#fff",sw=9)+T(x+220,334,t,34,"#fff",sw=9)
def walkie(x,y,s=1,talk=True):
    o=R(-30,-90,60,110,"#2a2d3c",12,5)+L(16,-90,16,-150,K,8)+''.join(L(-16,-60+i*14,16,-60+i*14,"#8a8f9a",3) for i in range(3))+C(0,0,8,"#3ac06a" if talk else "#5a5a60")
    if talk:o+=''.join(P(f"M{40+i*20} {-70-i*6} Q{58+i*22} -40 {40+i*20} {-10+i*6}",sw=5,s="#ffd84a") for i in range(3))
    return G(o,x,y,s)
def flake(x,y,r=12): return ''.join(L(x-r*math.cos(a),y-r*math.sin(a),x+r*math.cos(a),y+r*math.sin(a),"#fff",4) for a in(0,1.05,2.1))
import math
S=[]
# 1 kids in treehouse, street people walking funny
b=yard(720)+tree(150,160)+house_box(80,300,460,330,True,ivy(140,560,.55,mood="shock",look=12)+ben(220,560,.45,mood="shock",look=12))
b+=crowd([(660,960,.5),(800,990,.52),(940,950,.48)],seed=21)+dog(400,640,.55)+T(760,200,"WALKING FUNNY",54,"#ffd84a",-2,sw=11)
S.append(b)
# 2 pulling Biscuit up in a laundry basket; snow begins; walkie
b=yard(740)+snow(50,5)+tree(120,100)+R(300,420,520,40,"#7a5a3a",8,6)+L(560,460,560,640,"#c8a070",8)+P("M470 640 L650 640 L630 760 L490 760Z","#f4f4f4",6)+''.join(L(490+i*30,650,500+i*28,750,"#c8cdd6",4) for i in range(5))
b+=dog(560,640,.7)+ivy(420,420,.75,pose="pull",mood="brave",look=10)+ben(700,420,.6,pose="pull",mood="worry",look=-10)+walkie(880,620,1.3)+T(820,480,"I'M COMING",44,"#ffd84a",sw=10)
b+=crowd([(150,1000,.45),(330,1040,.48)],seed=22)
S.append(b)
# 3 morning, frozen statues: mailman, jogger, shovel man
b=yard(700,False)+R(-10,860,1100,60,"#c8d4e8",0,0)
b+=zombie(220,960,.7,"#3a6ab0",hat="#24305a")+R(240,800,90,60,"#a0703a",8,4)+T(285,840,"MAIL",18,"#fff",sw=0)
b+=zombie(540,980,.72,"#ff5a8a",flip=True,i=2)+zombie(860,960,.7,"#75614c",i=4)+L(930,800,1000,980,"#8a5a3a",10)+P("M980 970 L1040 960 L1050 1010 L990 1020Z","#c8cdd6",5)
b+=T(540,200,"LIKE STATUES",64,"#ffd84a",sw=12)
S.append(b)
# 4 one flake on the window, thirty heads turn
b=R(-10,-10,1100,1100,"#a0703a")+''.join(L(0,y,1080,y,"#7a5030",4) for y in range(40,1080,60))+R(120,120,840,620,"#7a5a3a",16,8)+R(150,150,780,560,"#1c2238",8,5)
b+='<g clip-path="none">'+''.join(zombie(220+i*90,690-(i%2)*30,.32,"#5b6b5a",i=i,pose="down") for i in range(8))+'</g>'+flake(540,400,40)+glow(540,400,90,"glowb")
b+=ivy(330,1060,1.0,pose="ears",mood="shock",look=6,flip=False)+ben(760,1060,.85,pose="hug",mood="shock",look=-6)+T(540,250,"ONE FLAKE",60,"#ffd84a",sw=11)
S.append(b)
# 5 counting food like a news anchor
b=R(-10,-10,1100,1100,"#7a5030")+''.join(L(0,y,1080,y,"#5a3a20",4) for y in range(40,1080,60))+R(60,80,300,240,"#1c2238",8,6)+snow(10,8,90,300)
b+=R(140,760,800,60,"#c8a070",10,6)+''.join(R(200+i*90,700,70,60,"#ffd84a",8,4) for i in range(3))+EL(560,730,60,30,"#c86a3a",4)+T(560,740,"TREATS",18,"#fff",sw=0)+R(700,620,60,140,"#e0383a",14,5)
b+=ben(520,1060,.8,pose="hold",mood="happy",look=10)+T(780,200,"BREAKING NEWS",48,"#ffd84a",-2,sw=10)+ivy(860,1060,.85,mood="calm",look=-10)+dog(240,1060,.6)
S.append(b)
# 6 night, Biscuit slides down and runs off
b=yard(700)+snow(80,9)+tree(150,120)+house_box(80,260,460,300,True)+P("M520 480 Q700 560 760 900",sw=60,s="#e0383a")+P("M520 480 Q700 560 760 900",sw=40,s="#ff6a5a")
b+=dog(820,960,.6,run=True)+crowd([(980,1040,.5),(400,1040,.5)],seed=23)+T(780,170,"HE WAS GONE",58,"#ffd84a",sw=11)
S.append(b)
# 7 empty yard, paw prints between footprints
b=yard(560,False)+''.join(EL(200+i*90,620+i*40,30,14,"#8ea2c4") for i in range(9))+''.join(EL(230+i*80+(i%2)*20,690+i*38,12,8,"#6a7a9a")+EL(250+i*80+(i%2)*20,680+i*38,8,6,"#6a7a9a") for i in range(9))
b+=''.join(EL(600+i*70,600+i*20,26,12,"#8ea2c4") for i in range(6))+T(540,200,"PAW PRINTS",64,"#ffd84a",sw=12)+ivy(160,1060,.8,mood="shock",look=14)
S.append(b)
# 8 Biscuit back, asleep on Ben's feet
b=R(-10,-10,1100,1100,"#7a5030")+''.join(L(0,y,1080,y,"#5a3a20",4) for y in range(40,1080,60))+R(640,90,360,260,"url(#dusk)",8,6)+glow(820,300,200)
b+=ben(420,1000,1.0,pose="hug",mood="happy",look=10)+dog(520,1060,.9,sleep=True)+ivy(820,1040,.85,pose="down",mood="happy",look=-10)+T(400,200,"HE CAME BACK",58,"#ffd84a",-2,sw=11)
S.append(b)
# 9 binoculars view: the crowd follows Biscuit around the block
b=R(-10,-10,1100,1100,K)+C(360,560,330,"#dbe6f5")+C(720,560,330,"#dbe6f5")
sc=yard(560)+snow(60,12,0,1080)+dog(260,860,.55,run=True)+crowd([(480,850,.42),(600,880,.44),(720,850,.42),(840,880,.44),(960,860,.42)],seed=24)
b+='<clipPath id="bi1"><circle cx="360" cy="560" r="320"/></clipPath><clipPath id="bi2"><circle cx="720" cy="560" r="320"/></clipPath><g clip-path="url(#bi1)">'+sc+'</g><g clip-path="url(#bi2)">'+sc+'</g>'
b+=P("M120 300 Q540 200 960 300",sw=10,s="#ffd84a",o=.0)+T(540,170,"HE LED THEM AWAY",56,"#ffd84a",sw=11)
S.append(b)
# 10 Mom at the corner with walkie; Biscuit tired at ladder bottom
b=yard(680)+snow(90,13)+tree(140,60)+L(300,200,300,880,"#c8a070",8)+L(380,200,380,880,"#c8a070",8)+''.join(L(300,y,380,y,"#c8a070",8) for y in range(240,880,70))
b+=dog(340,1000,.6,sleep=True)+mom(900,960,.75,pose="wave",mood="worry",look=-12)+R(780,520,40,300,"#5a5f6a",4,4)+R(740,480,140,50,"#3ac06a",8,4)+T(810,515,"CORNER",22,"#fff",sw=0)
b+=crowd([(620,1020,.45),(720,1050,.45)],seed=25)+T(540,170,"TOO TIRED TO RUN",54,"#ff9a7a",sw=11)
S.append(b)
# 11 choice
b=yard(700)+snow(100,14)+tree(150,120)+house_box(80,300,460,300,True)+dog(320,1040,.55,sleep=True)+crowd([(700,1000,.5),(860,1030,.52),(1000,990,.5)],seed=26)
b+=card(70,"1","CLIMB DOWN","#2f6a9a")+card(570,"2","RUN TO MOM","#c43c3c")+ivy(220,540,.5,pose="point",mood="brave",look=12)+ben(320,540,.42,pose="hug",mood="worry",look=12)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Climb down or call him to Mom? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("treehouse.json","w"))
