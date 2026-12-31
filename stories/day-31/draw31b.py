import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats31b import BEATS,SERIES,TITLE
import json,random
# cast: Maya (yellow beanie, teal coat), Leo (red beanie, blue hoodie, small), Mr. Okafor (green cardigan, glasses, gray mustache)
def maya(x,y,s=.82,**k): return person(x,y,s,hat="#ffd84a",hatband="#e0b02a",coat="#2ab0a0",skin="#f0c8a0",**k)
def leo(x,y,s=.6,**k): return person(x,y,s,hat="#e0483a",hatband="#b8302a",coat="#3a7ae0",skin="#f0c8a0",**k)
def okafor(x,y,s=1.0,**k): return person(x,y,s,hat=None,coat="#3a8a4a",skin="#8a5a3a",hair="#c8c8c8",mustache="#c8c8c8",glasses=True,**k)
def shelf(x,y,w,h,seed=1):
    r=random.Random(seed);o=R(x,y,w,h,"url(#wood)",6,5)
    for row in range(int(h//110)):
        yy=y+14+row*110;xx=x+12
        while xx<x+w-30:
            bw=r.randint(18,34);bh=r.randint(70,92);o+=R(xx,yy+92-bh,bw,bh,r.choice(["#e0483a","#3a7ae0","#ffd84a","#3ac06a","#7a4fd0","#ff8a2a","#e8e0d0"]),3,2);xx+=bw+3
        o+=R(x,yy+92,w,12,"#3a2418",0,3)
    return o
def room(dark=False):
    o=R(-10,-10,1100,1100,"#1e1a2c" if dark else "#3a2e48")+shelf(-10,120,300,560,1)+shelf(790,120,300,560,2)+R(-10,680,1100,420,"#4a3a34")
    if dark:o+=R(-10,-10,1100,1100,"#000",0,0,o=.35)
    return o
def rug(): return EL(540,900,460,120,"#c84a5a",5)+EL(540,900,380,90,"#e0a040",0)+EL(540,900,300,64,"#c84a5a",0)
def sitters(pts,seed=4,col="#4a3a34"):
    return crowd(pts,seed)+''.join(EL(x,y-10*s/0.5,70*s/0.5,26*s/0.5,"#e0a040",4) for x,y,s in pts)
def book(x,y,s=1,c="#7a4fd0",open_=True):
    if open_: return G(P("M0 0 Q-80 -20 -160 0 L-160 -110 Q-80 -130 0 -110Z","#f4f0e0",4)+P("M0 0 Q80 -20 160 0 L160 -110 Q80 -130 0 -110Z","#f4f0e0",4)+''.join(L(-140,-90+i*18,-20,-94+i*18,"#9a9488",3)+L(20,-94+i*18,140,-90+i*18,"#9a9488",3) for i in range(4))+L(0,0,0,-110,c,6),x,y,s)
    return G(R(-90,-120,180,120,c,8,5)+R(-80,-110,160,10,"#fff",3,0,o=.5),x,y,s)
def window(x,y,w,h): return R(x-14,y-14,w+28,h+28,"#7a6a60",8,6)+R(x,y,w,h,"url(#sky)",4,4)+snow(14,int(x),y,y+h)
def card(x,n,t,c): return R(x,330,440,170,c,26,8)+T(x+220,402,n,62,"#fff",sw=9)+T(x+220,474,t,30,"#fff",sw=9)
def lamp(x,y): return glow(x,y,260,"glow",o=.6)+R(x-60,y-30,120,60,"#2a6a4a",20,4)+L(x,y+30,x,y+180,K,8)
S=[]
# 1 story time, grays entering side door
b=room()+R(330,160,180,360,"#5a3b2c",6,5)+R(350,180,140,320,"url(#sky)",3,3)+crowd([(390,520,.45),(450,530,.46)],seed=3)+T(830,60,"",10)
b+=rug()+leo(470,940,pose="hug",mood="shock",look=-12)+maya(620,950,pose="point",mood="shock",look=-14,flip=True)+okafor(860,1000,.9,pose="hold",mood="worry",look=-10)
b+=R(560,90,420,80,"#2a6a4a",14,5)+T(770,146,"STORY TIME",46,"#ffd84a",sw=0)+T(540,258,"THE GRAY PEOPLE CAME IN",48,"#fff",sw=11)
S.append(b)
# 2 okafor reads, grays sit on rug
b=room()+rug()+okafor(540,700,1.0,pose="hold",mood="brave",look=0)+book(540,650,.9)
b+=sitters([(300,900,.5),(450,930,.52),(620,930,.52),(780,900,.5),(380,1000,.56),(700,1000,.56)],seed=6,col="#c84a5a")
b+=T(540,258,"THEY SAT DOWN AND LISTENED",44,"#ffd84a",sw=11)
S.append(b)
# 3 page turn -> they stand
b=room()+rug()+okafor(300,760,1.0,pose="up",mood="shock",look=12)+G(P("M0 0 Q60 -80 140 -40 L140 -150 Q60 -190 0 -110Z","#f4f0e0",4),160,520)+T(330,400,"PAGE TURN",36,"#ffd84a",8,sw=8)
b+=crowd([(620,940,.55),(780,930,.55),(920,950,.56),(700,1040,.6)],seed=7)+T(540,258,"THEY SIT STILL FOR A STORY",44,"#fff",sw=11)
S.append(b)
# 4 night, leo reads picture book by lamp
b=room(dark=True)+lamp(540,330)+rug()+leo(540,860,.7,pose="hold",mood="brave",look=0)+book(540,800,.55,"#ff8a2a")
b+=sitters([(250,960,.48),(390,1000,.5),(700,1000,.5),(840,960,.48)],seed=9,col="#c84a5a")+T(540,258,"READING ALL NIGHT",56,"#ffd84a",sw=11)
S.append(b)
# 5 back room: audiobook player + 4 batteries
b=R(-10,-10,1100,1100,"#2c2638")+R(-10,700,1100,400,"#3a3040")+''.join(R(80+i*150,140,120,160,"#8a6a4a",6,4) for i in range(6))
b+=R(300,480,480,240,"#3a3d4c",30,6)+C(410,600,80,"#1c1e2c",5)+C(670,600,80,"#1c1e2c",5)+C(410,600,30,"#8a8f9a",3)+C(670,600,30,"#8a8f9a",3)+R(470,500,140,50,"#6ac8e0",8,3)+L(330,480,400,400,K,10)+L(400,400,680,400,K,10)+L(680,400,750,480,K,10)
b+=''.join(R(330+i*110,780,70,140,"#ffd84a",10,4)+R(330+i*110,780,70,40,"#2a2d3c",10,4)+R(355+i*110,766,20,16,"#c8cdd6",3,3) for i in range(4))
b+=okafor(900,1060,.9,pose="point",mood="worry",look=-14,flip=True)+maya(150,1060,.78,pose="down",mood="worry",look=12)+T(540,258,"FOUR BATTERIES",58,"#ffd84a",sw=11)
S.append(b)
# 6 crackers + apple, window shows grays climbing steps
b=R(-10,-10,1100,1100,"#3a2e48")+window(560,160,460,420)+''.join(R(560+i*80,520-i*36,460-i*80,40,"#8a8f9a",0,3) for i in range(4))+crowd([(680,520,.32),(800,480,.3),(900,450,.28)],seed=12)
b+=R(-10,700,1100,400,"#4a3a34")+R(80,640,520,40,"#8a6a4a",10,6)+''.join(R(120+i*44,616,36,24,"#e8c070",4,3) for i in range(4))+''.join(P(f"M{380+i*60} 640 a26 26 0 0 1 52 0Z","#e0483a",3) for i in range(3))
b+=leo(200,1040,pose="hold",mood="worry",look=14)+maya(420,1050,pose="point",mood="shock",look=16)+T(540,258,"MORE ARE COMING",58,"#ff9a7a",sw=11)
S.append(b)
# 7 full: rug, aisles, stairs
b=room()+P("M700 680 L1090 340 L1090 400 L740 700Z","#8a6a4a",4)+''.join(R(720+i*70,640-i*62,90,20,"#6a4a3a",0,3) for i in range(5))
pts=[(x,y,.32) for x in range(120,1000,110) for y in (760,)]+[(x,y,.38) for x in range(80,1000,120) for y in (880,)]+[(x,y,.44) for x in range(140,1000,140) for y in (1010,)]+[(780,600,.28),(850,540,.27),(920,480,.26)]
b+=crowd(pts,seed=14)+R(-10,-10,1100,1100,"#000",0,0,o=.08)+T(540,258,"A HUNDRED LISTENERS",54,"#ffd84a",sw=11)
S.append(b)
# 8 okafor hands huge book, note READ SLOW
b=room()+okafor(320,1060,1.0,pose="hold",mood="sad",look=12)+G(R(-140,-120,280,240,"#7a2a3a",14,6)+R(-130,-110,30,220,"#5a1a2a",6,0)+T(0,10,"900",60,"#ffd84a",sw=8),560,640)
b+=G(R(-110,-70,220,140,"#fff6a8",6,4)+T(0,10,"READ SLOW",34,K,sw=0),860,500,1,rot=6)+maya(840,1060,.8,pose="hug",mood="worry",look=-12)+T(540,258,"NINE HUNDRED PAGES",54,"#ffd84a",sw=11)
S.append(b)
# 9 maya reads, leo flashlight, okafor writes plan
b=room(dark=True)+P("M380 760 L900 420 L960 560Z","url(#beam)")+leo(340,1060,.62,pose="reach",mood="brave",look=14)+maya(620,1060,.82,pose="hold",mood="sad",look=0)+book(620,975,.55,"#7a2a3a")
b+=G(R(-140,-90,280,180,"#e8e0d0",10,5)+L(-110,40,90,-40,"#e0483a",6)+R(70,-70,50,50,"#e0483a",4,3)+T(-60,-40,"FIRE",30,K,sw=0),860,360,1,rot=-4)+T(540,258,"THE FIRE STATION PLAN",50,"#ffd84a",sw=11)
S.append(b)
# 10 the last line, book closes
b=room()+rug()+book(540,700,1.2,"#7a2a3a",open_=False)+T(540,600,"THE END",44,"#ffd84a",sw=8)+maya(300,1060,.85,pose="down",mood="calm",look=10)+leo(800,1060,.65,pose="point",mood="shock",look=-14,flip=True)
b+=G(EL(0,0,90,50,"#fff",4)+T(0,12,"look...",32,K,sw=0),860,700)+T(540,258,"THE LAST LINE",58,"#ffd84a",sw=11)
S.append(b)
# 11 choice: they all say AGAIN
b=room(dark=True)+crowd([(200,760,.4),(330,780,.42),(460,770,.4),(600,780,.42),(740,770,.4),(880,760,.42)],seed=19)+G(EL(0,0,200,70,"#fff",5)+T(0,18,"AGAIN",56,K,sw=0),540,620)
b+=card(70,"1","READ IT AGAIN","#2f6a9a")+card(570,"2","RUN FOR IT","#c43c3c")+maya(300,1070,.78,pose="hug",mood="shock",look=0)+leo(760,1070,.6,pose="hug",mood="shock",look=0)+T(540,258,"WHAT WOULD YOU DO?",52,"#fff",sw=11)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Read it again or run for the fire station? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("library.json","w"))
