import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats24a import BEATS,SERIES,TITLE
import json
# cast: Ivy (red beanie, mint hoodie), Dad Marcus (blue mail cap, navy jacket), Mr. Okafor (gray hair, glasses, brown cardigan), Mom (green beanie, in the truck)
def ivy(x,y,s=1,**k): return person(x,y,s,hat="#e0383a",hatband="#b82428",coat="#5ad0b0",skin="#d9a070",braids=True,hair="#3a2216",**k)
def dad(x,y,s=1.2,**k): return person(x,y,s,hat="#2a5ab0",cap=True,coat="#23315a",skin="#8a5a3a",mustache="#2a1a14",**k)
def okafor(x,y,s=1.15,torn=False,**k):
    o=person(0,0,1,hat=None,coat="#8a5a3a",skin="#6a4228",glasses=True,hair="#c8c8c8",**k)
    if torn:o+=P("M40 -170 l20 18 l-8 10 l22 16",sw=6,s="#f2e8d0")
    return G(o,x,y,s)
def box(x,y,w=110,h=80,c="#c8935a",label=None,rot=0):
    o=R(-w/2,-h,w,h,c,6,5)+L(-w/2,-h*.62,w/2,-h*.62,"#a8743a",5)+R(-w*.12,-h,w*.24,h,"#e8d0a0",0,0,o=.6)
    if label:o+=R(-w*.38,-h*.5,w*.76,h*.32,"#fff",4,3)+T(0,-h*.26,label,int(h*.22),K,sw=0)
    return G(o,x,y,1,rot=rot)
def letter(x,y,s=1,rot=0,c="#fffaf0"):
    return G(R(-60,-40,120,80,c,6,5)+P("M-60 -40 L0 8 L60 -40",sw=5)+R(26,-32,26,26,"#e0383a",3,3),x,y,s,rot=rot)
def bins(x,y,n=3,full=True):
    o=''
    for i in range(n):
        xx=x+i*170;o+=R(xx,y-110,150,110,"#3a6ab0",10,5)+R(xx+10,y-100,130,20,"#2a4a8a",6,0)
        if full:o+=''.join(letter(xx+40+j*35,y-112,.35,rot=j*12-12) for j in range(3))
    return o
def poboxes(x0,y0,cols=8,rows=4,cw=120,ch=90):
    o=R(x0-10,y0-10,cols*cw+20,rows*ch+20,"#5a4a3a",8,6)
    for i in range(cols):
        for j in range(rows):o+=R(x0+i*cw+6,y0+j*ch+6,cw-12,ch-12,"url(#brass)",6,4)+C(x0+i*cw+cw-26,y0+j*ch+ch/2,6,K)
    return o
def belt(y=820,x0=-10,x1=1090,moving=True):
    o=R(x0,y,x1-x0,60,"#3a3d4c",10,6)+''.join(C(xx,y+30,20,"#6a6e80",4) for xx in range(int(x0)+40,int(x1),90))+R(x0,y+60,x1-x0,140,"#2a2d3c")
    if moving:o+=''.join(P(f"M{xx} {y-40} l40 0 M{xx+20} {y-60} l20 20 l-20 20",sw=6,s="#ffd84a",o=.7) for xx in(120,560))
    return o
def shutter(x0,x1,y0,y1,down=1.0):
    yy=y0+(y1-y0)*down;o=R(x0,y0,x1-x0,yy-y0,"#9aa2b4",0,5)
    for k in range(int(y0)+30,int(yy),34):o+=L(x0,k,x1,k,"#6a7286",5)
    return o+R(x0-16,y0-30,x1-x0+32,36,"#5a5f70",8,6)
def mailbox(x,y,s=1,rot=0):
    o=R(-60,-200,120,160,"#2a5ab0",50,6)+R(-40,-150,80,14,"#1a3a80",6,3)+R(-14,-40,28,40,"#3a3d4c",4,4)+T(0,-90,"MAIL",30,"#fff",sw=0)
    return G(o,x,y,s,rot=rot)
def truck(x,y,s=1,driver=None,honk=False,flip=False):
    o=R(-260,-300,360,240,"#f4f4f4",20,6)+R(-240,-280,320,40,"#2a5ab0",8,0)+R(-240,-130,320,22,"#e0383a",4,0)+R(100,-230,150,170,"#f4f4f4",20,6)+R(120,-210,100,70,"#9fd0ff",10,5)
    if driver:o+=G(driver,170,-120,.45)
    o+=C(-150,-50,46,K)+C(-150,-50,18,"#8a8a9a")+C(170,-50,46,K)+C(170,-50,18,"#8a8a9a")+C(250,-100,14,"#fff3b0",3)+glow(270,-100,70)
    if honk:o+=T(200,-340,"HONK!",58,"#ffd84a",-8,sw=12)
    return G(o,x,y,s,flip)
def room(seed=1,c="#262236"):
    return R(-10,-10,1100,1100,c)+R(-10,820,1100,280,"#3a3448")+''.join(R(x,30,140,30,"#fff6c8",12,0,o=.45) for x in(120,470,820))
def lobby():
    o=R(-10,-10,1100,1100,"#2a2640")+poboxes(60,120,8,4)+R(-10,820,1100,280,"#4a4458")
    o+=''.join(R(x,840,90,250,"#3a3448",0,0,o=.6) for x in range(0,1100,180))
    return o
def card(x,n,t,c): return R(x,200,420,170,c,26,8)+T(x+210,270,n,62,"#fff",sw=9)+T(x+210,342,t,40,"#fff",sw=9)
S=[]
# 1 HOOK: Ivy holding a box with her name, sorting room, Christmas mail piles
b=room()+bins(40,820,3)+''.join(box(x,y,w,h,c) for x,y,w,h,c in((760,820,140,100,"#c8935a"),(900,820,120,90,"#b07a4a"),(830,720,110,80,"#d8a56a"),(980,730,90,70,"#c8935a")))
b+=ivy(540,1075,1.25,pose="hold",mood="shock",look=0)+G(box(0,0,170,115,"#d8a56a","IVY"),540,1000,1)+T(540,560,"2 DAYS TO XMAS",54,"#ffd84a",-3,sw=12)
b+=''.join(G(P("M0 0 l14 -40 l14 40 l-38 -26 l48 0Z","#ffd84a",3),x,y,.9) for x,y in((140,200),(940,240),(300,420)))
S.append(b)
# 2 truck crashes into the mailbox, driver climbs out, Dad pulls shutter
b=R(-10,-10,1100,1100,"url(#sky)")+stars(40,400,7)+R(-10,700,1100,400,"#4a4a5a")+snow(40,3,0,700)+truck(330,880,.9)+mailbox(620,860,1,-35)
b+=zombie(720,1000,.75,"#2a5ab0",pose="reach",i=2)+T(600,560,"CRASH",80,"#ff6a5a",8,sw=14)
b+=R(-10,-10,1100,170,"#2a2640",0,0)+shutter(-10,1090,-10,150,1)+dad(140,1075,.8,pose="pull",mood="brave")
S.append(b)
# 3 lobby full of them, hands on the glass, heads snap to movement
b=lobby()+crowd([(140,900,.75),(300,880,.8),(470,900,.78),(640,880,.8),(800,900,.78),(960,890,.75),(220,980,.9),(560,990,.92),(880,990,.9)],seed=33)
b+=R(-10,560,1100,520,"#cfe8ff",0,0,o=.12)+''.join(G(EL(0,0,16,22,"#a9c48f",3)+''.join(EL(dx,-26,5,12,"#a9c48f",3) for dx in(-11,-4,4,11)),x,y,1,rot=r) for x,y,r in((200,640,-10),(460,660,6),(720,630,-4),(940,660,8)))
b+=letter(560,520,.8,20)+P("M500 470 l-30 -20 M620 470 l30 -20",sw=7,s="#ffd84a")+T(540,90,"EVERY HEAD TURNS",52,"#ff6a5a",-2,sw=12)
S.append(b)
# 4 conveyor: boxes ride out, crowd stumbles after them
b=R(-10,-10,1100,1100,"#2a2640")+R(560,-10,540,1110,"#36304a")+belt(780)+''.join(box(x,780,w,h,c) for x,w,h,c in((150,110,80,"#c8935a"),(330,90,70,"#d8a56a"),(700,120,90,"#b07a4a"),(900,100,80,"#c8935a")))
b+=crowd([(760,1060,.7),(900,1050,.72),(1010,1070,.7)],seed=44)+R(300,500,240,140,"#3a3d4c",10,5)+C(370,570,30,"#7affb0",4)+T(370,582,"ON",26,K,sw=0)+C(470,570,30,"#ff4a5a",4)+okafor(160,700,.85,pose="point",mood="brave")
b+=T(700,240,"THEY CHASE IT",58,"#ffd84a",-4,sw=12)
S.append(b)
# 5 opening holiday packages: cookies, fruitcake, cocoa; sorry notes
b=room(5)+R(160,700,760,40,"#6a4a3a",8,5)+R(200,740,30,300,"#4a3428",0,4)+R(850,740,30,300,"#4a3428",0,4)
b+=box(300,700,170,110,"#d8a56a")+''.join(C(260+i*40,600,18,"#c88a4a",3)+C(260+i*40,600,6,"#5a2a1a") for i in range(3))
b+=R(470,640,170,60,"#8a3a2a",14,5)+''.join(C(500+i*35,660,7,c) for i,c in enumerate(("#e0383a","#7ac85a","#ffd84a","#e0383a")))
b+=''.join(R(690+i*45,610-i*8,40,90,"#7a4a2a",6,4)+T(710+i*45,665-i*8,"C",24,"#fff",sw=0) for i in range(4))
b+=R(330,470,420,120,"#fffaf0",10,5,o=1)+T(540,520,"SORRY!",44,"#e0383a",sw=0)+T(540,570,"WE OWE YOU ONE",30,K,sw=0)
b+=ivy(140,1075,.95,pose="hold",mood="happy")+dad(940,1075,1.0,pose="hold",mood="happy")
S.append(b)
# 6 bed of mail bins, Okafor's ski story
b=R(-10,-10,1100,1100,"#1a1630")+R(-10,820,1100,280,"#2a2638")+bins(40,960,3,False)+R(40,800,500,70,"#e8e2f0",30,5)+ivy(230,860,.55,blink=True,mood="calm",rot=-88)
b+=okafor(820,1075,1.05,pose="up",mood="happy")+R(560,120,480,330,"#fff",30,6)+R(600,160,400,200,"#cfe8ff",10,0)
b+=P("M640 340 L760 220 L860 300 L960 200 L960 360 L640 360Z","#fff",3)+person(790,340,.35,hat="#8a5a3a",coat="#2a5ab0",pose="down",mood="happy")+L(730,345,860,330,"#c8902f",8)+L(740,355,870,340,"#c8902f",8)
b+=T(800,410,"ON SKIS!",40,K,sw=0)+T(230,640,"z z z",54,"#cfeeff",-8,sw=10)+glow(540,560,300,"glow",.25)
S.append(b)
# 7 midnight: the mail slot clanks, a letter slides in
b=R(-10,-10,1100,1100,"#14102a")+R(220,60,640,960,"#4a3a2c",10,6)+R(260,100,560,880,"#5a4632",6,4)+R(360,420,360,60,"url(#brass)",8,5)+R(380,436,320,26,K,6)
b+=letter(560,600,1.1,8)+P("M470 520 l-20 30 M650 520 l20 30",sw=7,s="#ffd84a")+T(540,300,"CLANK",86,"#ffd84a",-4,sw=14)+T(860,980,"12:00",64,"#ff6a5a",0,sw=12)
b+=R(-10,860,1100,240,"#2a2440")+glow(540,620,240,"glowb",.4)
S.append(b)
# 8 Mom's handwriting: I SEE YOUR LIGHT
b=R(-10,-10,1100,1100,"#1e1830")+R(160,160,760,560,"#fffaf0",20,6)+P("M200 230 Q540 200 880 240",sw=3,s="#cfc0a0")
b+=T(540,320,"Ivy,",60,"#2a3a8a",-2,sw=0)+T(540,430,"I see your light.",56,"#2a3a8a",-2,sw=0)+T(540,540,"Noon. Look out back.",50,"#2a3a8a",-2,sw=0)+T(700,650,"Love, Mom",44,"#2a3a8a",-2,sw=0)
b+=ivy(220,1075,.95,pose="hold",mood="sad")+dad(860,1075,1.0,pose="hug",mood="worry")+P("M640 640 l18 -8 l-6 18Z","#e0383a",3)
S.append(b)
# 9 noon: Mom's mail truck roars around the lot, three fingers
b=R(-10,-10,1100,1100,"#9fc8e8")+R(-10,620,1100,480,"#c8ccd8")+snow(30,9,0,620)+crowd([(150,800,.55),(260,820,.55),(900,810,.55)],seed=91,frost=True)
b+=truck(560,980,1.05,driver=person(0,0,1,hat="#3ac06a",coat="#e0a03a",skin="#c98d5e",pose="up",mood="brave"),honk=True)
b+=R(700,90,300,160,"#fff",26,6)+T(850,170,"3 PM",72,"#e0383a",0,sw=0)+R(60,60,480,110,"#2a2440",18,0,o=.8)+T(300,130,"MOM!",70,"#ffd84a",-3,sw=12)
S.append(b)
# 10 Okafor back with torn sleeve, won't look at Ivy
b=R(-10,-10,1100,1100,"#262236")+belt(860,-10,1090,False)+box(820,860,120,90,"#c8935a",rot=-12)+R(-10,820,1100,40,"#2a2638")
b+=okafor(700,820,1.2,torn=True,pose="hug",mood="sad",look=10)+ivy(260,1075,1.0,pose="reach",mood="worry",look=6)
b+=R(480,160,520,140,"#fff",26,6)+T(740,220,"just the",44,K,sw=0)+T(740,275,"rollers",44,K,sw=0)
S.append(b)
# 11 the last box rides up: IVY, Dad's cap and note
b=R(-10,-10,1100,1100,"#1e1830")+belt(760)+G(box(0,0,260,190,"#d8a56a","IVY"),560,760,1)
b+=G(P("M-56 -270 Q-60 -316 0 -318 Q60 -316 56 -270Z","#2a5ab0",5)+P("M-62 -268 Q0 -284 78 -262 Q80 -252 60 -254 Q0 -268 -60 -256Z","#2a5ab0",5),560,950,1.3)
b+=R(240,80,620,150,"#fffaf0",16,6)+T(550,140,"Go with Mom.",46,"#2a3a8a",-2,sw=0)+T(550,200,"I'll keep them busy.",40,"#2a3a8a",-2,sw=0)
b+=ivy(190,1075,1.0,pose="ears",mood="shock",look=6)+R(870,500,220,320,"#9fc8e8",6,6)+T(980,560,"DOCK",34,"#fff",sw=8)
S.append(b)
# 12 choice: the truck or Dad
b=R(-10,-10,1100,1100,"#1e1830")+R(-10,820,1100,280,"#3a3448")+shutter(560,1090,420,880,1)+T(820,600,"knock knock",40,"#cfeeff",0,sw=8)
b+=R(-10,420,520,460,"#9fc8e8",0,6)+truck(220,880,.55,honk=False)+card(70,"1","THE TRUCK","#2f6a9a")+card(590,"2","GO BACK","#c43c3c")
b+=ivy(540,1075,1.1,pose="point",mood="brave",look=-4)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Truck or Dad? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"/tmp/claude-0/work/a.wav"},open("post-office.json","w"))
