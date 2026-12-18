import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats19 import BEATS
import json
# --- cast: Theo (blue beanie, mustard coat), June (pink beanie, braids, teal coat), Mr. Bell (glasses, white mustache, gray coat, flat cap)
def theo(x,y,s=1,**k): return person(x,y,s,hat="#3a6fd0",hatband="#2c58aa",coat="#e0a232",skin="#c98d62",pants="#2b2f4a",**k)
def june(x,y,s=1,**k): return person(x,y,s,hat="#ff6aa0",hatband="#e0508a",coat="#2a9a8f",skin="#c98d62",hair="#2a1a14",braids=True,**k)
def bell(x,y,s=1,**k): return person(x,y,s,hat="#5a4e46",coat="#7d8597",skin="#f0c49c",pants="#3a3340",glasses=True,mustache="#f4f4f4",cap=True,**k)
def conductor(x,y,s=1,flip=False,pose="reach",i=0,punch=False,o=1):
    z=zombie(0,0,1,"#26346a",pose=pose,hat="#26346a",i=i)
    z+=P("M-58 -300 Q-56 -350 0 -352 Q56 -350 58 -300Z","#26346a",5)+R(-62,-306,124,18,"#141c3e",6,4)+P("M-60 -292 Q0 -270 70 -286 L74 -274 Q0 -258 -64 -280Z","#141c3e",4)
    z+=C(0,-330,13,"url(#brass)",4)+''.join(C(14,yy,6,"url(#brass)",2) for yy in(-165,-135,-105))
    if punch: z+=G(R(-12,-30,24,60,"#9aa6bd",8,4)+R(-34,-46,68,22,"#b9c4d8",8,4),118,-196,1,rot=-20)
    return G(z,x,y,s,flip,o=o)
# --- set pieces
def pines(y,n=9,seed=4,c="#16302f",lo=.8,hi=1.4):
    r=random.Random(seed);o=''
    for i in range(n):
        x=i*1080/(n-1)+r.randint(-30,30);s=r.uniform(lo,hi)
        o+=G(R(-12,-30,24,40,"#3a2418",0,4)+P("M-90 -20 L0 -170 L90 -20Z",c,5)+P("M-74 -100 L0 -240 L74 -100Z",c,5)+P("M-54 -180 L0 -300 L54 -180Z",c,5)+P("M-26 -256 L0 -300 L26 -256 Q0 -240 -26 -256Z","#eaf2fc",0)+P("M-44 -114 Q0 -90 44 -114 L24 -150 Q0 -136 -24 -150Z","#eaf2fc",0,o=.8),x,y,s)
    return o
def wall(top=760):
    o=R(-10,-10,1100,top+10,"#6b3a26")
    for x in range(-20,1100,135):o+=R(x,40,120,top-300,"#7c4730",10,5,"#4a2618")+R(x+14,56,92,top-332,"none",8,3,"#a3683f")
    o+=R(-10,top-250,1100,250,"#2f6a58")+''.join(L(x,top-250,x,top,"#265a4a",8) for x in range(20,1100,60))+R(-10,top-262,1100,20,"url(#brass)",0,4)
    return o
def floor(y=760):
    o=R(-10,y,1100,400,"#8a2e36")
    for i in range(-4,12):o+=L(540+i*90,y,540+i*260,1090,"rgba(0,0,0,.22)",5)
    return o+''.join(EL(x,y+130+(x%3)*80,28,9,"#c9a24a",o=.5) for x in range(60,1080,160))+L(-10,y,1090,y,K,7)
def mountains(x,y,w,h):
    r=random.Random(x+y);o=R(x,y,w,h,"url(#sky)")+''.join(C(r.randint(x,x+w),r.randint(y,y+h//2),3,"#fff",o=.8) for _ in range(18))
    o+=C(x+w*.78,y+h*.22,26,"#fff3c8")
    for k,c in((0,"#4a5a8a"),(1,"#2e3a66")):
        pts=' '.join(f"L{x+i*w/6} {y+h*(.45+.2*k)-(r.randint(0,int(h*.25)) if i%2 else 0)}" for i in range(7))
        o+=P(f"M{x} {y+h} {pts} L{x+w} {y+h}Z",c)
    o+=P(f"M{x} {y+h} Q{x+w*.3} {y+h*.7} {x+w*.6} {y+h*.82} T{x+w} {y+h*.76} V{y+h}Z","#e4ecf8")
    return o
def twin(x,y,w=300,h=230):
    o=R(x-20,y-20,w+40,h+40,"url(#brass)",50,6)+f'<clipPath id="tw{x}{y}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="40"/></clipPath><g clip-path="url(#tw{x}{y})">'+mountains(x,y,w,h)+snow(25,x,y,y+h)+'</g>'
    return o+R(x,y,w,h,"none",40,8)+R(x,y-8,w,40,"#3c6a5a",14,5)
def rack(x,y,w,boot=True,eyes=False):
    o=''
    o+=R(x+30,y+20,170,110,"#b8503c",14,6)+R(x+60,y+8,60,22,"#7a2e22",8,4)+R(x+230,y+40,140,90,"#3f6f9a",14,6)+R(x+w-240,y+10,200,120,"#c9a24a",14,6)+L(x+w-220,y+70,x+w-60,y+70,"#8a6a2a",6)
    if eyes:o+=R(x+372,y+50,72,58,"#120c14",8)+C(x+392,y+80,9,"#fff",2)+C(x+424,y+80,9,"#fff",2)+C(x+394,y+82,4,K)+C(x+426,y+82,4,K)
    if boot:o+=G(R(-26,-20,52,70,"#5a3a24",10,5)+P("M-26 40 H40 Q70 44 70 66 H-30Z","#5a3a24",5)+R(-32,62,106,14,"#2a1c16",6,4),x+408,y+118,1,rot=-8)
    o+=R(x,y+128,w,18,"url(#brass)",8,5)+''.join(L(xx,y+146,xx,y+186,"#8a6a2a",8) for xx in(x+40,x+w-40))+''.join(L(x+j,y+128,x+j+20,y+146,"#8a6a2a",3) for j in range(0,w,40))
    return o
def bunk(x,y,w=420):
    return R(x,y-40,w,80,"#e8dcc4",20,6)+R(x,y-10,w,60,"#9a3a4a",14,6)+R(x+10,y-70,120,50,"#f4ead2",20,5)+R(x-12,y+40,w+24,22,"#4a2a1c",8,5)
def cdoor(x,y,s=1,face=None,ajar=False):
    o=R(-170,-600,340,600,"#3c5a4e",10,7)+R(-150,-580,300,580,"#4f7a68",8,5)
    o+=f'<clipPath id="cw{x}"><rect x="-90" y="-500" width="180" height="170" rx="20"/></clipPath>'+R(-90,-500,180,170,"#1a2238",20,0)
    if face:o+=f'<g clip-path="url(#cw{x})">'+face+'</g>'
    o+=R(-90,-500,180,170,"none",20,10,"url(#brass)")+R(-150,-200,300,16,"url(#brass)",4,3)+R(110,-330,26,90,"url(#brass)",10,4)
    o+=R(-130,-18,260,18,"#1a1220",4)  # gap under door
    return G(o,x,y,s)
def table(x,y,tickets=4):
    o=R(x-150,y,300,26,"#8a5a34",8,6)+R(x-14,y+26,28,150,"#5a3a24",4,5)
    for i in range(tickets):o+=G(R(-30,-20,60,40,"#f6e7b8",4,3)+L(-20,-6,20,-6,"#c94a3a",4)+L(-20,6,10,6,"#9a8a6a",3),x-100+i*66,y-16,1,rot=(i*7)%13-6)
    return o
def ticket(x,y,s=1,rot=0,holes=0):
    o=R(-90,-50,180,100,"#f6e7b8",8,5)+R(-90,-50,40,100,"#c94a3a",8,0)+T(25,-8,"TRAIN",28,"#5a3a24",sw=0)+T(25,28,"CAR 9",26,"#5a3a24",sw=0)
    o+=''.join(C(60-j*24,-28,8,"#1a1220") for j in range(holes))
    return G(o,x,y,s,rot=rot)
def bubble(x,y,w,t,size=46,tail=0,c="#fff",f="#1d1a26"):
    o=R(x-w/2,y-52,w,100,c,40,6)+(P(f"M{x-20} {y+44} L{x+tail} {y+110} L{x+24} {y+44}Z",c,6)+R(x-30,y+26,64,22,c) if tail is not None else '')
    return o+T(x,y+16,t,size,f,sw=0)
def lamp(x,y):return glow(x,y+40,200,o=.6)+P(f"M{x-50} {y} L{x+50} {y} L{x+30} {y+50} L{x-30} {y+50}Z","#f3cf6b",5)
def peanuts(x,y,s=1,rot=0):return G(P("M-40 -60 L40 -60 L46 50 L-46 50Z","#d8a04a",5)+P("M-40 -60 L-30 -76 L30 -76 L40 -60",sw=5)+EL(0,0,22,30,"#f0d090",4)+L(-8,-10,8,-10,"#a07030",4)+L(-8,8,8,8,"#a07030",4),x,y,s,rot=rot)
def juice(x,y,s=1):return G(R(-26,-70,52,80,"#ff8a3a",6,5)+R(-26,-40,52,30,"#fff3c8",0,4)+L(10,-70,24,-104,K,7)+L(10,-70,24,-104,"#fff",3),x,y,s)
def knocks(x,y,s=1):return T(x,y,"KNOCK",int(60*s),"#ffd84a",-8,sw=14)
S=[]
cface=conductor(0,-235,.7,pose="down",i=0)
# 1 HOOK: compartment, conductor at the door window, 4 tickets, boot in rack
b=wall()+floor()+lamp(540,0)+rack(30,40,620,boot=True)+cdoor(860,780,1.12,face=cface)
b+=bubble(560,300,430,"TICKETS, PLEASE",44,170,"#c9f0c0")+table(260,770,4)
b+=bell(150,1050,1.25,pose="hug",mood="worry",look=4)+june(400,1060,1.2,pose="ears",mood="shock",look=6)+theo(600,1060,1.3,pose="hold",mood="shock",look=6)
S.append(b)
# 2 train stuck in snowdrift, last car lit
b=R(-10,-10,1100,1100,"url(#sky)")+stars(70,500,3)+C(860,150,55,"#fff3c8")+glow(860,150,220,"glowb")
b+=P("M-10 560 L120 380 L240 520 L390 300 L560 520 L700 340 L860 520 L1000 400 L1090 470 V700 H-10Z","#3a4a7a",5)+P("M330 380 L390 300 L450 380 Q390 360 330 380Z M640 420 L700 340 L760 420 Q700 400 640 420Z","#eaf2fc")
b+=R(-10,640,1100,460,"#b4c5df")+pines(660,9,6,"#16302f",.7,1.1)
for i,(x,lit) in enumerate(((-120,False),(250,False),(620,True))):
    b+=R(x,560,340,190,"#7a2e36",24,7)+R(x,560,340,30,"#4a1c22",12,5)+''.join(R(x+30+j*100,610,70,60,"#ffd25a" if lit else "#2a3050",8,5) for j in range(3))
    if lit:b+=glow(x+170,640,240,o=.6)
    b+=L(x+340,690,x+380,690,K,10)
b+=P("M-10 700 Q200 660 420 720 Q640 650 900 700 Q1000 720 1090 690 V1090 H-10Z","#eef4fc",6,"#c3d2e8")+snow(120,8)+T(780,470,"LAST CAR",54,"#ffd84a",-4,sw=12)+P("M790 500 q-10 40 0 70",sw=10,s="#ffd84a")
S.append(b)
# 3 snack cart, peanut diet
b=wall()+floor()+lamp(300,0)+lamp(800,0)+twin(620,120,330,220)
b+=R(150,560,420,300,"#c9d3e6",20,7)+R(170,580,380,120,"#e8eef8",10,5)+R(170,720,380,120,"#e8eef8",10,5)+C(210,880,30,"#3d4152",6)+C(510,880,30,"#3d4152",6)
b+=''.join(peanuts(200+i*62,670-(i%2)*8,.75,(i*9)%15-7) for i in range(6))+''.join(peanuts(200+i*62,810,.75,(i*7)%15-7) for i in range(6))
b+=june(720,1050,1.35,pose="up",mood="happy",look=-4)+peanuts(612,760,1.0,-20)+peanuts(830,760,1.0,20)+theo(940,1060,1.1,flip=True,pose="hold",mood="worry")+juice(905,900,.9)
b+=T(560,450,"THE PEANUT DIET",76,"#ffd84a",-4,sw=16)
S.append(b)
# 4 close up of the door window: conductor zombie
b=R(-10,-10,1100,1100,"#3c5a4e")+R(30,30,1020,1020,"#4f7a68",30,6)
b+=f'<clipPath id="big"><rect x="140" y="110" width="800" height="700" rx="70"/></clipPath>'+R(140,110,800,700,"#1a2238",70)
b+='<g clip-path="url(#big)">'+glow(540,300,420,"glowb",.5)+conductor(540,1190,2.9,pose="down",i=2)+'</g>'+R(140,110,800,700,"none",70,26,"url(#brass)")
b+=R(140,880,800,90,"#1a1220",10)+bubble(540,930,560,"TICKETS, PLEASE",56,None,"#c9f0c0")+knocks(190,90,.9)+knocks(900,1000,.9)
S.append(b)
# 5 Mr. Bell slides one ticket under the door; zombie boots in the gap
b=wall()+floor(700)+R(380,90,560,610,"#4f7a68",10,7)+R(380,684,560,22,"#1a1220")
b+=G(EL(-36,0,34,14,"#141c3e")+EL(36,0,34,14,"#141c3e"),660,700,1.2)
b+=ticket(600,760,.9,4,0)+T(780,310,"PUNCH!",86,"#ffd84a",8,sw=16)+P("M700 360 l40 60 M760 350 l10 70 M820 360 l-20 60",sw=12,s="#ffd84a")
b+=G(bell(0,0,1,pose="reach",mood="calm"),340,1050,1.35,rot=8)+june(120,1060,1.05,pose="hug",mood="worry",look=5)
b+=bubble(300,250,460,"rules are rules",44,60)
S.append(b)
# 6 corridor: conductor guards our door, others scratching other doors
b=R(-10,-10,1100,1100,"#5a2f22")+''.join(R(x,120,150,560,"#4f7a68",10,6)+R(x+30,170,90,90,"#1a2238",14,5) for x in(-40,250,560,870))+R(-10,680,1100,420,"#8a2e36")+L(-10,680,1090,680,K,7)
b+=''.join(P(f"M{x} {y} l20 50 M{x+30} {y-10} l20 50 M{x+60} {y} l20 50",sw=8,s="#e8dcc4",o=.8) for x,y in((270,380),(590,420)))
b+=crowd([(160,900,.9),(420,930,.95),(700,910,.9)],seed=11)
b+=lamp(950,0)+conductor(950,1050,1.3,flip=True,pose="up",i=1)+T(520,110,"NOT OUR DOOR",64,"#ffd84a",-3,sw=14)+T(950,240,"9",48,"#fff",sw=10)
S.append(b)
# 7 night four: second knock, second ticket, clock at 9
b=wall()+floor()+lamp(540,0)+cdoor(760,780,1.1,face=conductor(0,-235,.7,pose="down",i=3))
b+=G(C(0,0,74,"#f4ead2",7)+L(0,0,0,-50,K,8)+L(0,0,-40,0,K,8)+C(0,0,8,K),190,220,1)+T(190,340,"9:00",52,"#fff",sw=10)
b+=knocks(470,170,1.1)+knocks(500,320,1.0)+ticket(380,830,.7,-6,1)+ticket(560,880,.7,10,1)
b+=bell(330,1060,1.25,pose="point",mood="shock",look=5)+theo(110,1060,1.1,pose="hug",mood="worry",look=5)
b+=T(820,90,"ONE MORE?",62,"#ffd84a",4,sw=14)
S.append(b)
# 8 June counts: 3 of us, 4 tickets
b=wall()+floor()+lamp(540,0)+bunk(40,520,380)+bunk(660,520,380)
b+=june(540,1060,1.55,pose="up",mood="shock")+theo(210,1060,1.05,pose="down",mood="worry",look=5)+bell(880,1060,1.05,pose="hug",mood="worry",look=-5)
b+=''.join(T(130+i*270,200,str(i+1),110,"#fff" if i<3 else "#ff6a6a",sw=16) for i in range(4))+T(940,330,"?",110,"#ff6a6a",sw=16)
b+=T(540,380,"3 OF US. 4 TICKETS.",60,"#ffd84a",0,sw=14)
S.append(b)
# 9 sunrise, cough from the luggage rack
b=R(-10,-10,1100,1100,"#7c4730")+R(-10,-10,1100,300,"url(#dusk)",o=.55)+R(-60,140,1200,420,"#6b3a26")
b+=G(rack(0,0,700,boot=True,eyes=False),20,180,1.45)
b+=T(640,140,"*cough*",70,"#fff",-6,sw=14)+glow(700,450,260,o=.5)
b+=theo(320,1060,1.2,pose="point",mood="shock",look=6)+june(640,1070,1.15,pose="ears",mood="shock",look=6)
S.append(b)
# 10 callback to day one with the boot circled
b=wall()+floor()+lamp(540,0)+rack(30,40,620,boot=True)+cdoor(860,780,1.12)+table(260,770,4)
b+=bell(150,1050,1.25,pose="hug",mood="calm",blink=True)+june(400,1060,1.2,pose="hug",mood="calm",blink=True)+theo(600,1060,1.3,pose="down",mood="calm",blink=True)
b+=R(-10,-10,1100,1100,"#1a1230",o=.45)+C(440,200,110,"none",14,"#ff5a5a")+T(540,520,"SINCE DAY ONE",80,"#ffd84a",-3,sw=16)+T(170,700,"Zzz",58,"#cfeeff",-8,sw=10)
S.append(b)
# 11 choice: one ticket left, conductor knocking, eyes in the rack
b=wall()+floor()+R(-10,-10,1100,1100,"#0c1030",o=.3)+rack(60,30,640,boot=True,eyes=True)+cdoor(880,790,1.0,face=conductor(0,-235,.7,pose="down",i=4))+knocks(840,240,.9)
b+=bubble(420,480,500,"don't tell him...",42,0,"#e8dcc4")
b+=theo(300,1060,1.35,pose="up",mood="shock",look=4)+ticket(170,640,.75,-8,0)+june(550,1070,1.15,pose="hug",mood="worry",look=5)
def card(x,n,t,c): return R(x,235,330,140,c,26,8)+T(x+165,295,n,54,"#fff",sw=9)+T(x+165,352,t,36,"#fff",sw=8)
b+=card(70,"1","GIVE THE TICKET","#c4632a")+card(430,"2","TELL HIM","#2f5fae")
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    o=sys.argv[1]; sheet(S,o+"/sheet.png",4,400)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":"Zombie Outbreak: 5 Days Trapped on a Snowed-In Train","title":"The Conductor Still Checks Our Tickets","outro":"Give the ticket or tell him? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":"s.wav"},open(o+"/train.json","w"))
