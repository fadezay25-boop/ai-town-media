import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats29b import BEATS,SERIES,TITLE
import json,random
# cast: Leo (blue beanie, orange puffer), Grandpa Sal (white cap, mint SAL'S jacket, white mustache, glasses); the little one: red hat, small zombie
def leo(x,y,s=.8,**k): return person(x,y,s,hat="#3a7ae0",hatband="#2a5ab0",coat="#ff8a2a",skin="#f2c9a0",**k)
def sal(x,y,s=1.0,**k):
    o=person(0,0,1,hat="#f4f4f4",cap=True,coat="#6ad0b0",skin="#d8a070",mustache="#f4f4f4",glasses=True,**k)+T(0,-120,"SAL'S",19,"#fff",sw=0)
    return G(o,x,y,s)
def little(x,y,s=.45,**k): return zombie(x,y,s,coat="#4e6078",hat="#e0383a",**k)
def truck(x,y,s=1.0,light=True,song=False):
    o=R(0,0,620,300,"#f4f4f4",30,8)+R(470,60,150,240,"#f4f4f4",20,8)+R(490,80,110,90,"#1c2238",10,5)+R(0,230,620,40,"#ff8aa8",0,0)
    o+=R(60,60,300,130,"#1c2238",12,6)+(R(60,60,300,130,"#ffd25a",12,0,o=.25) if light else '')+R(40,40,340,24,"#ff8aa8",8,4)
    o+=T(210,-20,"",10)+R(130,-70,160,70,"#ff8aa8",20,6)+P("M170 -70 L210 -150 L250 -70Z","#f3cf6b",5)+C(210,-160,26,"#ffe0ea",5)
    o+=C(130,300,52,"#2a2d3c",6)+C(130,300,20,"#8a8f9a",3)+C(500,300,52,"#2a2d3c",6)+C(500,300,20,"#8a8f9a",3)+T(210,228,"ICE CREAM",34,"#e0383a",sw=0)
    if song:o+=''.join(T(380+i*70,-40-i*40,"♪",60,"#ffd84a",sw=6) for i in range(3))
    return G(o,x,y,s)
def snowy(c="url(#sky)"): return R(-10,-10,1100,1100,c)+stars(30,420,3)+R(-10,720,1100,400,"url(#snowg)")+snow(50,4,0,1000)
def houses(): return ''.join(P(f"M{x} 720 L{x} 520 L{x+90} 440 L{x+180} 520 L{x+180} 720Z","#3a3456",4)+R(x+60,560,50,50,"#ffd25a",4,3,o=.6) for x in(-20,760,930))
def card(x,n,t,c): return R(x,560,440,170,c,26,8)+T(x+220,632,n,62,"#fff",sw=9)+T(x+220,704,t,30,"#fff",sw=9)
def coin(x,y): return C(x,y,14,"url(#brass)",3)
S=[]
# 1 garage, truck, grandpa & Leo; figures at garage door
b=R(-10,-10,1100,1100,"#2a2838")+R(-10,760,1100,400,"#4a4858")+R(640,180,460,560,"url(#sky)",0,6)+snow(14,5,180,740)+''.join(L(640,180+i*60,1100,180+i*60,"#5a5f6a",3,o=.5) for i in range(2))
b+=truck(60,380,.8)+crowd([(780,740,.45),(900,730,.42),(1020,745,.45)],seed=3)+sal(500,1060,.95,pose="hold",mood="worry",look=14)+leo(640,1060,.75,pose="point",mood="shock",look=14)
b+=T(400,200,"CHECKING THE BATTERY",50,"#ffd84a",sw=11)
S.append(b)
# 2 the song plays; they stop
b=snowy()+houses()+truck(260,520,.95,song=True)+zombie(860,1000,.7,pose="reach",i=2)+zombie(160,1020,.68,pose="reach",i=5,flip=True)+T(540,200,"AND THEY ALL STOPPED",50,"#ffd84a",sw=11)
S.append(b)
# 3 statues in the snow
b=snowy("url(#dusk)")+houses()+crowd([(140,900,.55),(330,940,.6),(540,890,.55),(740,950,.6),(930,910,.55)],seed=8,frost=True)+T(540,220,"STATUES IN THE SNOW",52,"#fff",sw=11)
S.append(b)
# 4 the rule: 30 seconds; Sal with a big stopwatch
b=R(-10,-10,1100,1100,"#1c2238")+R(-10,700,1100,400,"#2a2d3c")+R(80,260,920,420,"#f4f4f4",30,8)+R(120,300,840,200,"#1c2238",14,6)+glow(540,400,300,"glow",o=.3)
b+=C(780,400,80,"#fff",6)+L(780,400,780,340,K,8)+L(780,400,820,420,K,8)+T(780,300,"30s",40,"#e0383a",sw=0)
b+=sal(340,1040,1.05,pose="point",mood="brave",look=14)+leo(620,1040,.8,pose="hug",mood="worry",look=-10)+T(540,200,"THIRTY SECONDS TO RUN",50,"#ffd84a",sw=11)
S.append(b)
# 5 gas station run, frozen faces watching
b=snowy()+R(560,380,520,340,"#3a3456",6,6)+R(600,300,440,60,"#e0383a",10,5)+T(820,342,"GAS",40,"#fff",sw=0)+R(620,440,180,200,"#cfeeff",6,4,o=.5)+R(840,440,180,280,"#1c2238",6,4)
b+=truck(-40,560,.6,song=True)+crowd([(560,980,.5),(700,960,.48),(980,990,.5)],seed=10)+leo(840,1040,.78,pose="hold",mood="brave",look=-12)+R(800,860,80,60,"#3a7ae0",8,4)+R(880,860,60,60,"#ffd84a",8,4)
b+=T(400,200,"FOUR MILES AN HOUR",50,"#ffd84a",sw=11)
S.append(b)
# 6 rocket pops for breakfast inside the truck
b=R(-10,-10,1100,1100,"#2c3048")+R(-10,700,1100,400,"#8a8f9a")+R(40,320,420,380,"#bfe6ff",14,6)+''.join(R(70+i*130,360+j*110,110,90,random.Random(i+j).choice(["#ff8aa8","#ffd84a","#3ac06a"]),8,3,o=.8) for i in range(3) for j in range(3))
def pop(x,y): return R(x-24,y-90,48,30,"#e0383a",8,4)+R(x-24,y-62,48,30,"#f4f4f4",0,4)+R(x-24,y-34,48,30,"#3a7ae0",8,4)+R(x-5,y-4,10,40,"#e8c890",3,3)
b+=sal(640,1050,.95,pose="hold",mood="happy",look=-8)+pop(700,860)+leo(880,1050,.78,pose="hold",mood="happy",look=-8)+pop(925,880)+T(540,200,"DON'T TELL MOM",56,"#ffd84a",sw=11)
S.append(b)
# 7 they all face the truck; little one in red hat with hand up & coin
b=snowy()+R(-10,300,600,420,"#f4f4f4",0,6)+R(40,360,500,220,"#1c2238",10,6)+R(40,360,500,220,"#ffd25a",10,0,o=.25)+leo(290,700,.7,pose="ears",mood="shock",look=10)
b+=crowd([(700,880,.5),(860,900,.52),(990,870,.48)],seed=14)+little(620,1040,.62,pose="wave")+coin(700,830)+T(560,200,"WAITING THEIR TURN",50,"#ffd84a",sw=11)
S.append(b)
# 8 Grandpa quiet, old photo of summer line
b=R(-10,-10,1100,1100,"#24263a")+R(560,200,440,340,"#f6ecd8",10,6)+R(590,230,380,240,"#8ad0f0",4,3)+C(900,280,34,"#ffd84a")+R(620,360,140,90,"#f4f4f4",10,3)
b+=''.join(person(0,0,1,hat=None,coat=c,pose="down",mood="happy").replace('translate(0,0)',f'translate({x},460) ') for x,c in []) +''.join(C(800+i*40,420,16,"#c88a5a",2)+R(788+i*40,436,24,30,c,6,2) for i,c in enumerate(["#e0383a","#3a7ae0","#3ac06a","#ffd84a"]))+T(780,510,"SUMMER 1986",30,"#5a3b2c",sw=0)
b+=sal(300,1100,1.3,pose="down",mood="sad",look=10)+T(540,170,"THEY'RE STANDING IN LINE",46,"#ffd84a",sw=11)
S.append(b)
# 9 battery light red; line down the block
b=R(-10,-10,1100,1100,"#1a1a26")+R(80,240,920,340,"#2a2d3c",20,6)+R(140,300,260,140,"#111",10,4)+R(160,320,80,100,"#e0383a",6,0)+R(380,350,24,40,"#5a5f6a",4,3)+glow(200,370,140,"glowr",o=.8)+T(270,480,"BATTERY",36,"#ff9a7a",sw=0)
b+=R(-10,620,1100,500,"url(#snowg)")+crowd([(100+i*120,760+(i%2)*20,.32) for i in range(9)]+[(120+i*160,920+(i%2)*30,.4) for i in range(6)],seed=16)+T(700,400,"ONE SONG LEFT",54,"#ffd84a",sw=11)
S.append(b)
# 10 parade plan: truck leading them out of town
b=snowy("url(#dusk)")+P("M-10 760 L1100 700 L1100 1100 L-10 1100Z","#c8d4e8")+R(860,520,30,220,"#5a5f6a",4,4)+R(760,470,230,80,"#3ac06a",10,5)+T(875,522,"TOWN LIMIT",26,"#fff",sw=0)
b+=truck(480,560,.55,song=True)+crowd([(100,900,.4),(220,920,.42),(340,890,.4),(160,1030,.48),(320,1050,.5)],seed=18)+T(540,200,"A PARADE OUT OF TOWN",50,"#ffd84a",sw=11)
S.append(b)
# 11 choice: little one taps window with coin
b=snowy()+R(-10,250,1100,560,"#f4f4f4",0,6)+R(60,300,960,360,"#1c2238",10,6)+R(60,300,960,360,"#ffd25a",10,0,o=.15)
b+=little(330,1080,1.0,pose="reach")+coin(470,700)+card(70,"1","PLAY THE SONG","#2f6a9a")+card(570,"2","SAVE THE BATTERY","#c43c3c")+leo(720,540,.6,pose="hug",mood="worry",look=-12)+sal(880,545,.65,pose="down",mood="worry",look=-12)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Play the song or save the battery? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("ice-cream-truck.json","w"))
