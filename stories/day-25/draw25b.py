import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats25b import BEATS,SERIES,TITLE
import json
# cast: Sam (blue beanie, yellow hoodie), Mom / Captain (red helmet, tan turnout coat), Dex (rookie, black helmet, freckles), Chief Ortiz (old coat, white helmet)
def helmet(c,band="#ffd84a"):
    return P("M-62 -262 Q-60 -330 0 -334 Q60 -330 62 -262Z",c,4)+P("M-80 -262 Q0 -250 90 -258 Q96 -246 80 -244 Q0 -238 -82 -250Z",c,4)+P("M-12 -330 L0 -300 L12 -330Z",band,3)+R(-20,-300,40,26,band,6,3)
def turnout(o):  # reflective stripes on the coat
    return o
def sam(x,y,s=.95,**k): return person(x,y,s,hat="#2a6ad0",hatband="#1a4aa0",coat="#f2c232",skin="#e8b890",hair="#3a2a1a",**k)
def mom(x,y,s=1.15,**k):
    o=person(0,0,1,hat=None,coat="#c8a46a",skin="#a8724a",hair="#2a1a14",**k)+R(-55,-120,110,16,"#e8f060",0,3)+R(-55,-160,110,12,"#e8f060",0,3)+G(helmet("#d8383a"),0,0)
    return G(o,x,y,s)
def dex(x,y,s=1.15,**k):
    o=person(0,0,1,hat=None,coat="#c8a46a",skin="#f2c9a0",hair="#c8602a",**k)+''.join(C(dx,-232,3,"#c8602a") for dx in(-36,-28,28,36))+R(-55,-120,110,16,"#e8f060",0,3)+G(helmet("#2a2d3c"),0,0)
    return G(o,x,y,s)
def chief(x,y,s=1.2,flip=False,pose="down"):
    o=zombie(0,0,1,coat="#8a7a5a",pose=pose,hat=None,i=4)+R(-55,-120,110,16,"#c8c8a0",0,3,o=.9)+G(helmet("#f4f4ee","#c8902f"),0,0)
    return G(o,x,y,s,flip)
def truck(x,y,s=1,lights=True):
    o=R(-420,-330,700,260,"#d8383a",24,6)+R(280,-300,200,230,"#d8383a",24,6)+R(300,-280,140,90,"#9fd0ff",10,5)
    o+=R(-400,-300,560,18,"#f4f4f4",6,0)+''.join(L(xx,-360,xx,-330,"#c8c8d0",10) for xx in(-380,-100,180))+R(-400,-372,620,20,"#c8c8d0",8,4)
    o+=R(-420,-160,900,22,"#f4f4f4",0,0)+T(-60,-200,"ENGINE 9",56,"#fff3c8",sw=0)
    o+=''.join(C(xx,-60,58,K)+C(xx,-60,24,"#8a8a9a") for xx in(-260,320))
    if lights:o+=C(340,-320,20,"#ff5a3a",4)+C(400,-320,20,"#5ac8ff",4)+glow(340,-320,70,"glowr")+glow(400,-320,70,"glowb")
    return G(o,x,y,s)
def bay(door=1.0,c="#2a2a3a"):
    o=R(-10,-10,1100,1100,"#3a2e3a")+''.join(R(x,0,100,44,"#4a3a46",0,3,"#2a2030") for x in range(-50,1100,100))
    o+=R(-10,860,1100,240,"#5a5a66")+''.join(L(x,860,x-60,1090,"#4a4a56",4) for x in range(100,1100,200))
    return o
def garage(x0,x1,y0,y1,down=1.0):
    yy=y0+(y1-y0)*down;o=R(x0-20,y0-30,x1-x0+40,y1-y0+30,"#8a2a2a",10,6)+R(x0,y0,x1-x0,yy-y0,"#c8ccd8",0,5)
    for k in range(int(y0)+40,int(yy),50):o+=L(x0,k,x1,k,"#8a90a4",6)
    return o+''.join(R(x0+20+i*((x1-x0-40)/4),y0+60,(x1-x0-40)/4-20,50,"#9fd0ff",6,4) for i in range(4))
def siren(x,y,s=1,on=False):
    o=R(-60,-40,120,60,"#5a5f70",12,5)+P("M-60 -40 Q0 -140 60 -40Z","#e0383a",5)
    if on:o+=''.join(P(f"M{a} {b} q{c} {d} 0 {e}",sw=8,s="#ffd84a") for a,b,c,d,e in((80,-90,40,30,60),(110,-110,60,50,100),(-80,-90,-40,30,60),(-110,-110,-60,50,100)))
    return G(o,x,y,s)
def button(x,y,s=1,pressed=False): return G(R(-80,-100,160,160,"#3a3d4c",20,6)+C(0,-20,52 if not pressed else 46,"#e0383a",6)+C(-14,-34,12,"#fff",o=.4),x,y,s)
def card(x,n,t,c): return R(x,190,440,170,c,26,8)+T(x+220,262,n,62,"#fff",sw=9)+T(x+220,334,t,38,"#fff",sw=9)
S=[]
# 1 hook: snowy night, station lit, radios crackle
b=R(-10,-10,1100,1100,"url(#sky)")+stars(40,300,4)+R(100,180,880,700,"#7a2a2a",10,6)+P("M80 190 L540 60 L1000 190Z","#5a1a1a",6)+T(540,160,"STATION 9",54,"#ffd84a",sw=0)
b+=garage(160,920,330,880,1.0 if False else .05)+R(160,360,760,520,"#2a2440",0,0,o=.0)+truck(500,880,.6)
b+=R(-10,860,1100,240,"url(#snowg)")+snow(60,8)+sam(150,1075,1.0,pose="ears",mood="shock",look=8)+mom(930,1075,.95,pose="point",mood="worry",flip=True)
b+=R(560,560,340,110,"#fff",22,5,o=.0)+T(320,640,"KSHHH",52,"#5ad0ff",-6,sw=10)+T(760,640,"KSHHH",52,"#5ad0ff",6,sw=10)
S.append(b)
# 2 doors slam, hands slap metal
b=bay()+garage(80,1000,120,860,1.0)+''.join(G(EL(0,0,22,30,"#a9c48f",3)+''.join(EL(dx,-34,6,16,"#a9c48f",3) for dx in(-15,-5,5,15)),x,y,1,rot=r) for x,y,r in((220,380,-8),(480,330,5),(720,400,-4),(880,300,9),(360,560,3)))
b+=T(540,90,"SLAP. SLAP. SLAP.",56,"#ff6a5a",-2,sw=12)+mom(300,1075,1.0,pose="pull",mood="brave")+dex(760,1075,1.0,pose="pull",mood="brave",flip=True)+sam(540,1075,.75,pose="hug",mood="shock")
S.append(b)
# 3 window breaks, Mom hits the red button, siren howls, they run
b=bay()+R(620,160,400,300,"#1a2440",10,6)+P("M700 220 l60 40 l-30 50 l80 30 M900 200 l-40 70 l60 40",sw=6,s="#cfe8ff")+crowd([(720,520,.5),(860,530,.5)],seed=9)
b+=button(300,820,1.2,True)+mom(170,1075,1.0,pose="point",mood="brave")+siren(540,300,1.3,True)+T(540,100,"WOOOOO!",80,"#ffd84a",-4,sw=14)
b+=G(zombie(0,0,1,"#6b5a6a",pose="ears",i=3),880,1075,.7,True)+G(zombie(0,0,1,"#4e6078",pose="ears",i=5),720,1075,.65,True)
S.append(b)
# 4 the rule: one blast = one hour
b=bay()+R(160,140,760,560,"#fffaf0",16,6)+T(540,230,"STATION RULES",58,"#d8383a",0,sw=0)+T(540,340,"1. THEY COME CLOSE",44,"#2a3a8a",0,sw=0)+T(540,420,"2. RING THE SIREN",44,"#2a3a8a",0,sw=0)
b+=T(540,520,"1 BLAST = 1 HOUR",56,"#e0383a",-2,sw=0)+C(840,620,50,"#fff",5)+L(840,620,840,585,K,6)+L(840,620,866,630,K,6)
b+=dex(250,1075,1.05,pose="point",mood="calm")+sam(800,1075,.95,pose="hold",mood="worry",flip=True)
S.append(b)
# 5 chili, cocoa and the pole
b=bay()+R(470,-10,40,880,"url(#brass)",8,4)+R(380,-10,220,60,"#3a2e3a",0,0)+G(sam(0,0,.9,pose="up",mood="happy"),490,700,1)
b+=R(-10,780,420,300,"#6a4a3a",0,5)+EL(150,780,90,30,"#c8502a",5)+P("M110 760 q10 -30 0 -60 M170 760 q10 -30 0 -60",sw=5,s="#fff",o=.6)
b+=dex(850,1075,1.05,pose="wave",mood="happy",flip=True)+mom(660,1075,1.0,pose="hug",mood="calm",look=8)+T(250,640,"x40",70,"#fff",-8,sw=12)
S.append(b)
# 6 siren weak, wired to the truck, half a tank
b=bay()+truck(420,880,.9,False)+L(720,520,860,300,"#ffd84a",8)+siren(900,300,1.1)+P("M960 230 q20 20 0 40",sw=5,s="#ffd84a",o=.5)
b+=R(700,560,300,230,"#fff",20,6)+C(850,740,110,"#3a3d4c",5)+P("M760 740 A90 90 0 0 1 940 740",sw=14,s="#ffd84a")+L(850,740,850,650,"#e0383a",10)+T(850,610,"FUEL",40,K,sw=0)+T(780,770,"E",34,K,sw=0)+T(920,770,"F",34,K,sw=0)
b+=dex(160,1075,1.0,pose="hold",mood="worry")
S.append(b)
# 7 the one who didn't run
b=R(-10,-10,1100,1100,"url(#sky)")+R(-10,700,1100,400,"url(#snowg)")+snow(50,11)
b+=''.join(G(zombie(0,0,1,c,pose="ears",i=i),x,y,s,True) for x,y,s,c,i in((140,880,.55,"#6b5a6a",1),(300,850,.5,"#4e6078",2),(80,950,.6,"#7a5050",6)))
b+=chief(720,1060,1.15,pose="reach")+siren(980,180,1,True)+P("M520 820 l-60 0 M520 860 l-80 0",sw=6,s="#fff",o=.6)+T(540,100,"HE WALKED TOWARD IT",50,"#ffd84a",-2,sw=12)
S.append(b)
# 8 Mom goes pale: Chief Ortiz, photo on the wall
b=bay()+R(560,120,420,360,"#5a3b2c",14,6)+R(590,150,360,300,"#e8d8b0",6,0)+G(person(0,0,1,hat=None,coat="#c8a46a",skin="#c98d5e",mustache="#ddd",pose="wave",mood="happy")+G(helmet("#f4f4ee","#c8902f"),0,0),770,440,.8)
b+=T(770,530,"CHIEF ORTIZ",40,"#ffd84a",sw=9)+mom(300,1075,1.2,pose="hug",mood="sad",look=10)+sam(720,1075,.85,pose="hold",mood="worry",flip=True)
S.append(b)
# 9 the chief stands guard at the door, the crowd held back
b=R(-10,-10,1100,1100,"url(#sky)")+R(-10,700,1100,400,"url(#snowg)")+R(-10,-10,420,1100,"#7a2a2a")+R(60,300,300,560,"#c8ccd8",0,5)+R(80,330,120,90,"#ffd84a",6,4)+glow(140,375,90)
b+=chief(470,1060,1.1,pose="down")+crowd([(720,900,.6),(860,920,.62),(960,890,.55),(800,1000,.7)],seed=17)+P("M590 700 L590 1080",sw=6,s="#ffd84a",o=.0)
b+=T(720,120,"STILL ON DUTY",56,"#ffd84a",-2,sw=12)
S.append(b)
# 10 the siren never scared him: he's answering it
b=R(-10,-10,1100,1100,"#140f22")+glow(540,420,420,"glowr")+siren(540,360,1.6,True)+chief(540,1070,1.3,pose="up")
b+=T(540,120,"HE WAS ANSWERING IT",54,"#ffd84a",-2,sw=12)
S.append(b)
# 11 choice: drive out or stay
b=bay()+truck(560,900,.75,True)+siren(960,640,.7)+T(960,560,"croak",36,"#aaa",8,sw=6)
b+=card(70,"1","DRIVE OUT NOW","#2f6a9a")+card(570,"2","STAY WITH CHIEF","#c43c3c")
b+=sam(160,1075,.95,pose="point",mood="brave")+mom(380,1075,1.0,pose="down",mood="worry")
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Drive or stay? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("fire-station.json","w"))
