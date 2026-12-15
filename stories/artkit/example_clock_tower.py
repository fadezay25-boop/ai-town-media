import sys; sys.path.insert(0,'/home/claude/ai-town-media/stories/artkit')
from artkit import *
from beats import BEATS
import json
def nora(x,y,s=1,**k): return person(x,y,s,hat="#7a4fd0",coat="#f2b632",skin="#f6d0ab",braids=True,hair="#8a4423",**k)
def eli(x,y,s=1,**k): return person(x,y,s,hat="#2f9a6a",coat="#d8483f",skin="#8d5a3b",hair="#2a1a16",**k)
def gramps(x,y,s=1,z=False,**k):
    return person(x,y,s,hat="#4a5a78",cap=True,coat="#7a5236",skin="#a9c09a" if z else "#f0c8a4",mustache="#e6e6ea",scarf="#b8323c",glasses=False,zombie=z,**k)
def face(x,y,r,h=12,m=0,lit=True,back=False):
    if back: return G(face(0,0,r,h,m,lit),x,y,1,True)
    o=(glow(x,y,r*1.6) if lit else '')+C(x,y,r*1.1,"url(#brass)",5)+C(x,y,r,"#fff3cf" if lit else "#9fb0cc",4)
    nums=["XII","I","II","III","IIII","V","VI","VII","VIII","IX","X","XI"]
    for i in range(12):
        a=math.radians(i*30-90);o+=L(x+math.cos(a)*r*.9,y+math.sin(a)*r*.9,x+math.cos(a)*r*.97,y+math.sin(a)*r*.97,sw=max(3,r*.03))
        n=G(T(0,0,nums[i],r*.17,K,sw=0),x+math.cos(a)*r*.73,y+math.sin(a)*r*.73+r*.06,1,flip=back);o+=n
    def hand(deg,l,w):
        a=math.radians(deg-90);return L(x,y,x+math.cos(a)*l,y+math.sin(a)*l,sw=w)
    return o+hand((h%12+m/60)*30*(-1 if back else 1),r*.48,r*.07)+hand(m*6*(-1 if back else 1),r*.72,r*.045)+C(x,y,r*.06,"#b8323c",3)
def gear(x,y,r,n=12,f="url(#brass)",rot=0,dust=False):
    o=''.join(G(R(-r*.13,-r*1.18,r*.26,r*.3,f,4,4),0,0,1,rot=rot+i*360/n) for i in range(n))+C(0,0,r,f,5)+C(0,0,r*.62,"#3a2a2c",5)
    o+=''.join(G(R(-r*.08,-r*.7,r*.16,r*1.4,f,0,3),0,0,1,rot=rot+a) for a in(0,60,120))+C(0,0,r*.22,f,5)
    if dust:o+=P(f"M{-r*.8} {-r*.62} Q{-r*.3} {-r*1.2} {r*.75} {-r*.66} Q0 {-r*.82} {-r*.8} {-r*.62}Z","#d9d4d0",o=.75)
    return G(o,x,y)
def brick(col="#4a3f5c",seed=5,y0=0,y1=1080):
    r=random.Random(seed);o=R(-10,y0,1100,y1-y0,col)
    for i,y in enumerate(range(y0,y1,54)):
        for x in range(-60+(i%2)*60,1090,120):
            if r.random()<.5:o+=R(x+4,y+4,112,46,r.choice(["#fff","#000"]),8,o=.06)
    return o
def floor(y=850,c="#4a3024"):
    o=R(-10,y,1100,500,c)
    for i in range(-5,12):o+=L(540+i*70,y,540+i*230,1090,"rgba(0,0,0,.3)",4)
    return o+L(-10,y,1090,y,K,6)
def tower(x,y,s,h=12,m=0,bell=False):
    o=P("M-130 0 L-130 -620 L130 -620 L130 0Z","#7b6a86",5)
    for i in range(9):
        for j in range(3):o+=R(-120+j*84+(i%2)*14,-600+i*66,60,26,"#000",6,o=.1)
    o+=P("M-160 -620 L160 -620 L120 -780 L-120 -780Z","#5c4f70",5)+P("M-150 -780 L0 -960 L150 -780Z","#3b4f7a",5)+C(0,-968,12,"url(#brass)",4)
    o+=R(-62,-765,124,130,"#1b1730",50,4)+(glow(0,-700,130) if bell else '')+P("M-38 -655 Q-34 -735 0 -742 Q34 -735 38 -655Z","url(#brass)",4)+C(0,-650,11,"#7d5318",4)
    return G(o+face(0,-480,96,h,m)+R(-44,-118,88,118,"#3a2228",40,5),x,y,s)
def houses(y,seed=4):
    r=random.Random(seed);o='';x=-30
    while x<1090:
        w=r.randint(110,170);h=r.randint(130,240);c=r.choice(["#2a2f5a","#352a55","#263a5c","#40305a"])
        o+=R(x,y-h,w,h+30,c,0,4)+P(f"M{x-10} {y-h} L{x+w/2} {y-h-70} L{x+w+10} {y-h}Z","#dfe9f7",4)
        for wx in(x+22,x+w-54):o+=R(wx,y-h+35,32,40,"#ffd25a" if r.random()<.25 else "#151936",4,3)
        x+=w+6
    return o
def stairs():
    o=brick("#3d3550",8)
    for i in range(9):o+=R(-20,1010-i*92,1120-i*112,100,["#6b5a50","#5c4d46"][i%2],0,5)
    return o
S=[]
# 1 tower at 13, frozen crowd in square, kids running
b=R(-10,-10,1100,1100,"url(#sky)")+stars()+houses(720)+R(-10,715,1100,400,"url(#snowg)")+tower(560,800,.80,12,0,True)
b+=T(815,215,"BONG!",74,rot=-10)+T(330,290,"BONG!",52,rot=8)
b+=crowd([(70,830,.55),(170,790,.5),(270,850,.55),(860,790,.5),(960,840,.55),(1040,800,.5),(790,830,.5)],4,True)
b+=gramps(360,1040,.98,pose="point",mood="brave",walk=14)+nora(560,1050,.82,mood="shock",pose="wave",walk=14)+eli(745,1045,.82,mood="shock",pose="up",walk=14)+snow()
S.append(b)
# 2 ladder + key
b=brick()+floor(900)+R(150,-10,24,930,"#8a5a34",6,5)+R(330,-10,24,930,"#8a5a34",6,5)+''.join(R(150,y,204,22,"#a06a3c",6,4) for y in range(60,900,105))
b+=glow(720,330,420)+L(720,-10,720,150,K,6)+R(680,150,80,110,"#ffd25a",14,6)+P("M670 150 L770 150 L745 120 L695 120Z","#5c4f70",5)
b+=nora(255,640,1.0,pose="reach",mood="sad",look=3)+gramps(640,1030,1.5,flip=True,pose="reach",mood="sad",look=3)
b+=glow(420,500,120)+G(C(0,0,24,"none",12,"#1d1a26")+C(0,0,24,"none",7,"#ffd84a")+L(24,0,92,0,K,18)+L(24,0,92,0,"#ffd84a",11)+L(76,0,76,24,"#ffd84a",10)+L(92,0,92,22,"#ffd84a",10),440,620,1.1,rot=-40)
b+=eli(930,1030,1.0,mood="worry",pose="hug",look=-4); S.append(b)
# 3 from behind the glass clock
b=R(-10,-10,1100,1100,"#17142a")+C(540,470,455,"url(#brass)",8)+C(540,470,420,"url(#dusk)",6)
inner=houses(560,9)+R(100,540,900,400,"url(#snowg)")+crowd([(x,y,.2+(y-560)/900) for y in range(600,880,52) for x in range(190+(y%3)*20,900,66)],7)
b+='<clipPath id="cf"><circle cx="540" cy="470" r="416"/></clipPath><g clip-path="url(#cf)">'+inner+snow(40,5,60,880)+'</g>'
b+=G(T(0,0,"XII",74,"#fff3cf",sw=8),540,150,1,True)+G(T(0,0,"III",66,"#fff3cf",sw=8),190,490,1,True)+G(T(0,0,"IX",66,"#fff3cf",sw=8),892,490,1,True)
b+=L(540,470,540,270,K,26)+L(540,470,540,185,K,14)+C(540,470,22,"#b8323c",5)
b+=nora(370,1120,1.15,pose="hug",mood="sad",look=3)+eli(720,1120,1.15,pose="ears",mood="shock",look=-3); S.append(b)
# 4 hatch, toolbox, hands from stairs below (cutaway)
b=brick("#4a3f5c",3,0,560)+glow(540,250,420,"glow",.6)+stairs().replace('y="0"','y="0"',1)
b=brick("#2f2945",8,560,1090)+''.join(R(-20+i*118,1030-i*28,1200,400,["#5f5048","#524540"][i%2],0,5) for i in range(9))
b+=brick("#54486a",3,0,540)+glow(570,160,360)+L(570,0,570,60)+R(530,60,80,96,"#ffd25a",14,5)
b+=R(-10,530,1100,52,"#7a4c30",0,6)+R(400,522,290,64,"#a06a3c",6,6)+C(660,552,12,"url(#brass)",4)
b+=G(R(-110,-84,220,84,"#c43c3c",10,6)+P("M-50 -84 Q-50 -130 0 -130 Q50 -130 50 -84",sw=14)+R(-110,-58,220,12,"#1d1a26",0,0,o=.3)+R(-22,-68,44,28,"url(#brass)",4,4),545,520)
b+=eli(345,530,1.12,pose="reach",mood="brave",look=4)+nora(800,530,1.12,flip=True,pose="hug",mood="shock",look=3)
b+=crowd([(60,1040,.66),(190,1012,.66),(320,984,.66),(450,956,.66),(590,928,.66),(715,900,.66),(850,872,.66),(1000,850,.66),(250,1130,.8),(620,1120,.8),(930,1110,.8)],12)
b+=T(240,680,"SCRAPE",46,"#ff9a7a",-8)+T(890,690,"THUMP",46,"#ff9a7a",7); S.append(b)
# 5 bell closeup, thirteen
b=R(-10,-10,1100,1100,"url(#sky)")+stars(60,900,6)+glow(540,430,560)
b+=R(70,-10,90,1100,"#7b6a86",0,6)+R(920,-10,90,1100,"#7b6a86",0,6)+R(60,40,960,80,"url(#wood)",10,6)
b+=G(R(-40,-60,80,70,"#5a3b2c",8,6)+P("M-230 390 Q-190 330 -170 200 Q-150 20 0 0 Q150 20 170 200 Q190 330 230 390Z","url(#brass)",9)+P("M-205 345 Q0 385 205 345",sw=10,s="#7d5318")+P("M-110 110 Q-90 60 -40 45",sw=16,s="#fff3c8",o=.8)+C(40,420,44,"#7d5318",8),540,170,1.05,rot=9)
for r0 in(340,420,500):b+=P(f"M{540-r0} {450-70} Q{540-r0-40} 450 {540-r0} 520",sw=12,s="#ffd84a",o=.8)+P(f"M{540+r0} 380 Q{580+r0} 450 {540+r0} 520",sw=12,s="#ffd84a",o=.8)
b+=T(540,900,"13",250,"#ffd84a",sw=26)+crowd([(x,1120,.62) for x in range(60,1060,120)],5,True)+snow(40,9); S.append(b)
# 6 tiptoe past frozen
b=R(-10,-10,1100,1100,"url(#sky)")+stars(40,300,8)+houses(520,14)+R(-10,515,1100,600,"url(#snowg)")+tower(150,560,.42,12,0)
b+=R(760,300,300,240,"#8a4a3a",0,6)+R(750,280,320,50,"#d8483f",6,5)+T(910,320,"SHOP",40,"#fff3c8",sw=8)+R(800,380,100,160,"#ffd25a",6,5)+R(930,380,100,90,"#ffe9a8",6,5)+glow(860,470,200)
b+=crowd([(330,650,.62),(520,620,.58),(690,680,.65)],31,True)
b+=nora(430,960,1.1,pose="hug",mood="shock",look=5,rot=4,walk=16)+eli(625,985,1.05,pose="hold",mood="worry",look=5,rot=4,walk=16)
b+=zombie(175,1060,1.6,"#4e6078",frost=True,i=2)+zombie(935,1065,1.6,"#75614c",flip=True,frost=True,hat="#9a5a5a",i=1)
b+=T(540,150,"10:00",110,"#ffffff",sw=16)+snow(50,12); S.append(b)
# 7 cake
b=brick("#5a4a66",6)+floor(820)+face(540,300,230,12,0,True,True)+glow(540,800,480)
b+=R(330,800,420,130,"#8a5a34",12,6)+R(330,800,420,30,"#a06a3c",10,5)
b+=G(P("M-130 0 L-118 -70 Q-60 -105 0 -78 Q70 -110 124 -58 L132 0Z","#ffd9e6",6)+P("M-120 -62 Q-95 -40 -70 -62 Q-45 -30 -15 -66 Q15 -36 45 -68 Q80 -38 124 -56 Q70 -112 0 -80 Q-60 -108 -120 -62Z","#ff8fb4",5)+''.join(G(R(-5,-48,10,46,c,3,3)+EL(0,-60,8,14,"#ffd84a",3),xx,-84+abs(xx)*.1,1,rot=a) for xx,c,a in((-60,"#5ad1ff",-18),(0,"#7dff9a",6),(62,"#c78bff",20))),540,800,1.25)
b+=''.join(G(R(-30,-70,60,70,c,6,5)+R(-30,-48,60,24,"#fff3c8",0,3),xx,y) for xx,y,c in((385,800,"#c43c3c"),(700,800,"#3a8a5a")))
b+=nora(210,1010,1.35,pose="up",mood="happy",look=3)+eli(880,1010,1.35,pose="up",mood="happy",look=-3)
r=random.Random(4);b+=''.join(G(R(-8,-8,16,16,r.choice(["#5ad1ff","#ffd84a","#ff8fb4","#7dff9a"]),3),r.randint(40,1040),r.randint(140,760),1,rot=r.randint(0,90)) for _ in range(40)); S.append(b)
# 8 dusty gears
b=brick("#3a3350",9)+glow(330,700,480,"glow",.6)+gear(700,330,230,14,rot=6,dust=True)+gear(330,470,150,10,rot=10,dust=True)+gear(905,680,170,12,rot=2,dust=True)+gear(560,700,95,9,rot=0,dust=True)
for(x0,y0,x1,y1)in((470,140,330,320),(880,170,960,480)):
    b+=''.join(P(f"M{x0} {y0} Q{(x0+x1)/2+k} {(y0+y1)/2-k} {x1} {y1}",sw=3,s="#e6e6f0",o=.6) for k in(-30,0,30))
b+=P("M330 830 L560 560 L720 640Z","#fff6c8",o=.22)+nora(270,1070,1.35,pose="point",mood="shock",look=4)+eli(800,1080,1.2,flip=True,pose="hug",mood="worry",look=4)
b+=T(600,170,"?",150,"#ffd84a",8,sw=18); S.append(b)
# 9 rope pulled tight
b=brick("#2f2a48",12)+floor(800,"#3f2a24")+face(820,260,150,12,0,True,True)+EL(540,905,170,52,"#07060f",8)+glow(540,900,230,"glowr",.7)+EL(540,905,150,42,"#0c0a18")
b+=L(540,-10,540,900,K,34)+L(540,-10,540,900,"#d9a860",24)+''.join(L(530,y,550,y+18,"#8a5a2a",5) for y in range(0,890,34))
b+=R(512,420,56,130,"#c43c3c",22,5)
for yy,d in((360,1),(640,1)):
    for xx in(440,640):b+=P(f"M{xx} {yy} l0 80 m-26 -30 l26 32 l26 -32",sw=14,s="#ffd84a",o=.9)
b+=nora(215,1010,1.3,pose="hug",mood="shock",look=6)+eli(880,1010,1.25,flip=True,pose="ears",mood="worry",look=5); S.append(b)
# 10 reveal: grandpa pulling rope in flashlight
b=brick("#241f3a",15)+floor(880,"#2c201f")+P("M-10 900 L620 60 L1090 40 L1090 1090 L300 1090Z","#fff6c8",o=.16)+glow(690,560,520,"glow",.75)
b+=L(792,-10,792,1000,K,34)+L(792,-10,792,1000,"#d9a860",24)+''.join(L(782,y,802,y+18,"#8a5a2a",5) for y in range(0,990,34))
b+=gramps(620,1015,2.15,True,pose="pull",mood="calm")+R(150,380,170,210,"#5a3b2c",6,6)+R(166,396,138,178,"#cfe2f5",4,4)
b+=gramps(206,574,.4,mood="happy")+nora(266,574,.3,mood="happy")
b+=G(R(-70,-24,90,48,"#3a3d4c",10,5)+P("M20 -24 L60 -42 L60 42 L20 24Z","#5a5f78",5)+EL(60,0,12,42,"#fff6c8",4),70,960,1.3,rot=-34); S.append(b)
# 11 memory: grandpa + tiny nora ringing, warm
b=R(-10,-10,1100,1100,"#6a4436")+brick("#8a5a48",17)+glow(540,480,760)+floor(880,"#7a4c30")+face(160,340,118,12,0,True,True)
b+=L(600,-10,600,820,K,30)+L(600,-10,600,820,"#e6bb74",20)+''.join(L(591,y,609,y+16,"#9a6a34",5) for y in range(0,810,32))
b+=gramps(448,1020,1.9,pose="pull",mood="happy",look=5)+person(800,1010,.95,hat="#ff8fb4",coat="#f2b632",skin="#f6d0ab",braids=True,hair="#8a4423",pose="up",mood="happy",look=-4)
b+=T(850,300,"12 + 1",100,"#fff3c8",-5,sw=14)+P("M850 350 c-30 -42 -92 -8 0 60 c92 -68 30 -102 0 -60Z","#ff6a7a",6)+''.join(C(x,y,6,"#ffe9a8",o=.8) for x,y in((120,620),(330,700),(430,180),(960,560),(1000,200),(700,640))); S.append(b)
# 12 hatch choice
b=brick("#2c2644",20)+floor(700,"#4a3024")+glow(540,800,520,"glowr",.85)+L(700,-10,690,330,K,30)+L(700,-10,690,330,"#d9a860",20)+P("M690 330 l-22 40 M690 330 l0 50 M690 330 l22 40",sw=8,s="#d9a860")
b+=R(330,700,420,250,"#a06a3c",10,9)+''.join(L(330,y,750,y,"rgba(0,0,0,.35)",6) for y in(760,822,886))+R(345,740,40,30,"url(#brass)",4,4)+R(345,880,40,30,"url(#brass)",4,4)+C(700,825,20,"url(#brass)",6)
b+=P("M610 825 a22 22 0 0 1 44 0",sw=10,s="#c8ccd8")+R(602,825,60,50,"url(#brass)",8,5)
b+=T(540,660,"knock... knock...",50,"#fff3c8",-3)
b+=nora(180,1010,1.45,pose="reach",mood="sad",look=5)+eli(910,1010,1.4,flip=True,pose="hug",mood="worry",look=5)
def card(x,n,t,c): return R(x,270,360,160,c,26,8)+T(x+180,338,n,62,"#fff",sw=9)+T(x+180,406,t,50,"#fff",sw=9)
b+=card(150,"1","OPEN IT","#2f9a6a")+card(570,"2","LOCKED","#c43c3c"); S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    sheet(S,"sheet.png",4,480)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":"Zombie Outbreak: 6 Days Trapped in a Clock Tower","title":"The Clock Struck Thirteen and They All Froze","outro":"Open or locked? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"clock3.wav"},open("clock.json","w"))
