import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats33a import BEATS,SERIES,TITLE,OUTRO
import json,random
# cast: Nico (orange beanie, green hoodie, narrator), Grandpa Teo (white hair, glasses, navy cardigan, white mustache), Pia (purple beanie, red hoodie, braids)
def nico(x,y,s=.8,**k): return person(x,y,s,hat="#ff8a2a",hatband="#c85a14",coat="#3aa860",skin="#d8a070",**k)
def grandpa(x,y,s=1.0,**k): return person(x,y,s,hat=None,coat="#2a3a7a",skin="#e8b888",hair="#f4f4f4",mustache="#f4f4f4",glasses=True,pants="#5a4a3a",**k)
def pia(x,y,s=.72,**k): return person(x,y,s,hat="#8a4ad0",hatband="#5a2a9a",coat="#e0483a",skin="#a86a40",braids=True,hair="#2a1a14",**k)
def dome(lit=True,sun=False,seed=1):
    top="#ff9a4a" if sun else "#0a1030"
    o=R(-10,-10,1100,1100,"#120c1e")+P("M-20 760 Q540 -260 1100 760Z",top if sun else "url(#sky)",6)
    if sun:o+=glow(540,700,520,"glowr",.8)+C(540,760,170,"#ffd84a",0)
    elif lit:o+=stars(120,700,seed)+P("M150 300 L260 250 L360 290 L440 230",sw=3,s="#cfeeff",o=.6)+P("M640 220 L720 260 L820 230 L900 300",sw=3,s="#cfeeff",o=.6)+C(300,420,26,"#e8c8a0",0)+EL(300,420,48,10,"none",4,"#e8c8a0")
    return o
def seats(y=820,n=7,dark=False):
    c="#5a2a4a" if not dark else "#2a1a2a"
    return ''.join(R(20+i*150,y,130,110,c,24,5)+R(30+i*150,y-70,110,90,c,24,5) for i in range(n))+R(-10,y+100,1100,200,"#1a1020")
def projector(x,y,s=1,on=True):
    o=R(-30,-40,60,200,"#5a5a6a",10,5)+C(0,-120,90,"#3a3a4a",6)+''.join(C(math_x,-120+dy,12,"#ffd84a" if on else "#4a4a4a",3) for math_x,dy in((-50,-30),(0,-60),(50,-30),(-40,30),(40,30),(0,10)))
    if on:o+=glow(0,-120,200,"glowb",.6)
    return G(o,x,y,s)
import math
def icecream(x,y,s=1): return G(R(-40,-100,80,100,"#c8cdd6",10,4)+R(-30,-80,60,40,"#ff6aa8",6,0)+T(0,-20,"ICE",20,"#2a2440",sw=0),x,y,s)
def gascan(x,y,s=1,lvl=.5): return G(R(-70,-160,140,160,"#c8342a",16,6)+R(-70,-160*lvl,140,160*lvl,"#8a1a14",0,0,o=.5)+R(20,-200,40,44,"#c8342a",8,5)+T(0,-70,"GAS",36,"#fff",sw=0),x,y,s)
def zrow(y,n,seed,s=.5,up=True):
    return crowd([(110+i*(860/max(1,n-1)),y+(i%2)*8,s) for i in range(n)],seed=seed)
S=[]
# 1 private show, doors burst open
b=dome(seed=2)+seats()+projector(540,780,.9)+R(880,520,180,300,"#8a5a3a",8,6)+R(900,540,140,260,"#ffd25a",4,3,o=.9)+zombie(960,820,.55,i=1)
b+=nico(300,1060,pose="point",mood="shock",look=14)+grandpa(160,1070,pose="hold",mood="worry",look=14)+pia(440,1060,pose="ears",mood="shock",look=14)+T(560,210,"THE DOORS BURST OPEN",52,"#fff",sw=11)
S.append(b)
# 2 twelve stumble down the aisle, wrong button, stars light up
b=dome(seed=3)+seats(840)+crowd([(560,800,.55),(680,820,.58),(800,810,.55),(920,830,.58),(620,930,.62)],seed=4)
b+=R(60,760,260,120,"#3a3a4a",12,5)+C(120,800,20,"#ff5a3a",4)+C(190,800,20,"#ffd84a",4)+C(260,800,20,"#6ac8e0",4)+grandpa(200,1070,pose="reach",mood="shock",look=10)
b+=T(540,150,"A THOUSAND STARS",60,"#ffd84a",sw=11)
S.append(b)
# 3 all stop, heads back, staring up
b=dome(seed=5)+seats(900)+crowd([(180,900,.62),(340,910,.64),(500,900,.62),(660,912,.64),(820,900,.62),(960,910,.6)],seed=6)
b+=''.join(P(f"M{x} 560 L{x} 480",sw=5,s="#cfeeff",o=.7)+P(f"M{x-14} 500 L{x} 480 L{x+14} 500",sw=5,s="#cfeeff",o=.7) for x in(180,500,820))
b+=T(540,590,"THEY STARED UP",64,"#ffd84a",sw=12)
S.append(b)
# 4 gift shop astronaut ice cream
b=R(-10,-10,1100,1100,"#2a2440")+R(-10,760,1100,340,"#3a3050")+''.join(R(80+i*240,320,200,20,"#8a5a3a",4,4) for i in range(4))
b+=''.join(icecream(130+(i%8)*115,310+140*(i//8),.9) for i in range(16))+R(60,520,960,60,"#8a5a3a",8,5)+T(540,120,"GIFT SHOP",56,"#ff6aa8",sw=8)
b+=pia(300,1060,pose="up",mood="happy",look=10)+icecream(300,780,.8)+nico(720,1060,pose="hold",mood="happy",look=-10,flip=True)+icecream(760,920,.7)+T(540,660,"40 BAGS OF ICE CREAM",52,"#ffd84a",sw=11)
S.append(b)
# 5 generator and half full gas can
b=R(-10,-10,1100,1100,"#2a2a34")+R(-10,780,1100,320,"#3a3a44")+R(520,440,440,360,"#7a8a5a",20,6)+R(560,480,160,120,"#2a2a34",10,4)+''.join(L(760,500+i*30,920,500+i*30,"#2a2a34",6) for i in range(8))
b+=T(740,420,"BACKUP",40,"#fff",sw=9)+gascan(300,800,1)+T(300,680,"HALF",40,"#ffd84a",sw=9)
b+=grandpa(170,1070,pose="point",mood="worry",look=10)+pia(460,1060,pose="hold",mood="worry",look=-10,flip=True)+T(540,200,"3 MORE DAYS OF STARS",52,"#ffd84a",sw=11)
S.append(b)
# 6 sleeping in recliners among them, name tag
b=dome(seed=7)+seats(860)+crowd([(240,850,.6),(760,855,.6),(920,850,.58)],seed=8)+R(700,690,110,44,"#fff",8,3)+T(755,722,"SATURN?",22,"#2a2440",sw=0)
b+=R(350,780,320,160,"#5a2a4a",30,5)+C(440,800,34,"#d8a070",3)+P("M400 780 Q440 740 480 780Z","#ff8a2a",3)+P("M426 798 Q436 806 446 798",sw=4)+C(580,810,30,"#a86a40",3)+P("M546 792 Q580 756 614 792Z","#8a4ad0",3)
b+=T(560,720,"Z z z",44,"#cfeeff",sw=8)+T(540,1020,"ASK ME ABOUT SATURN",48,"#ffd84a",sw=11)
S.append(b)
# 7 sunrise, heads come down
b=dome(sun=True)+seats(860)+crowd([(200,850,.62),(380,858,.64),(560,850,.62),(740,860,.64),(900,852,.62)],seed=9)
b+=grandpa(980,1080,.7,pose="reach",mood="shock",look=-14,flip=True)+T(540,220,"THE SUN CAME UP",60,"#fff",sw=12)
S.append(b)
# 8 taped sunrise button, wristwatch
b=R(-10,-10,1100,1100,"#1a1a2a")+R(80,420,920,340,"#3a3a4a",24,6)
b+=''.join(C(180+i*120,520,34,["#ff5a3a","#ffd84a","#6ac8e0","#9aff8a","#ff6aa8","#c8cdd6","#8a4ad0"][i],4) for i in range(7))
b+=R(600,470,190,110,"#e8d8a0",6,4,o=.95)+L(600,480,790,570,"#c8b880",5)+T(300,680,"SUNRISE",40,"#fff",sw=0)+P("M620 660 L700 600",sw=6,s="#ffd84a")
b+=C(840,860,110,"#c8cdd6",8)+C(840,860,90,"#fff",4)+L(840,860,840,790,K,8)+L(840,860,890,880,K,8)+R(810,720,60,50,"#5a3a2a",6,4)+R(810,950,60,60,"#5a3a2a",6,4)
b+=nico(340,1070,pose="hold",mood="brave",look=14)+T(540,300,"NEVER LET THE SUN RISE",50,"#ffd84a",sw=11)
S.append(b)
# 9 lobby doors, real meteor shower
b=R(-10,-10,1100,1100,"#2a2440")+R(140,140,800,720,"#8a8f9a",10,8)+R(170,170,740,660,"url(#sky)",4,4)+stars(60,800,11)
b+=''.join(L(x,y,x-160,y+90,"#fff",6,o=.9)+C(x,y,8,"#fff") for x,y in((820,260),(620,220),(880,420),(460,300)))+L(540,170,540,830,"#8a8f9a",10)+R(170,700,740,130,"url(#snowg)")
b+=pia(330,1060,pose="point",mood="happy",look=14)+nico(720,1060,pose="ears",mood="shock",look=-10,flip=True)+T(540,110,"THE REAL STARS",56,"#ffd84a",sw=11)
S.append(b)
# 10 generator coughs, stars flicker, truck outside
b=dome(seed=13)+R(-10,-10,1100,1100,"#000",o=.35)+seats(860)+crowd([(300,850,.6),(700,855,.6),(900,850,.58)],seed=14)
b+=P("M640 300 q30 -40 60 0 q30 -40 60 0",sw=10,s="#c8cdd6")+T(780,400,"COUGH",44,"#ff5a3a",sw=9)+C(540,600,60,"#ffd84a",0,o=.3)
b+=grandpa(170,1080,.9,pose="up",mood="shock",look=10)+T(540,180,"TEN MINUTES",72,"#ffd84a",sw=12)
S.append(b)
# 11 dark dome, choice cards
b=R(-10,-10,1100,1100,"#07060e")+P("M-20 760 Q540 -260 1100 760Z","#0a0a16",4)+seats(860,dark=True)+crowd([(180,850,.6),(420,860,.62),(660,850,.6),(900,860,.62)],seed=15)
b+=R(70,330,440,170,"#2f6a9a",26,8)+T(290,402,"1",62,"#fff",sw=9)+T(290,474,"LIGHT FLARES",34,"#fff",sw=9)
b+=R(570,330,440,170,"#c43c3c",26,8)+T(790,402,"2",62,"#fff",sw=9)+T(790,474,"RUN IN THE DARK",30,"#fff",sw=9)+T(540,258,"WHAT WOULD YOU DO?",52,"#fff",sw=11)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":OUTRO,"text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("planetarium.json","w"))
