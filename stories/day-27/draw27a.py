import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats27a import BEATS,SERIES,TITLE
import json,random
# cast: Milo (blue beanie, yellow hoodie), Rae (purple beanie, glasses, pink apron jacket), Mr. Ortiz (navy cap, gray guard coat, black mustache)
def milo(x,y,s=.85,**k): return person(x,y,s,hat="#3a7ae0",hatband="#2a5ab0",coat="#f2b632",skin="#e8b890",**k)
def rae(x,y,s=1.0,**k):
    o=person(0,0,1,hat="#8a4fd0",hatband="#6a30b0",coat="#ff7aa8",skin="#9a6440",glasses=True,hair="#1a1010",**k)+T(0,-120,"CANDY CO",17,"#fff",sw=0)
    return G(o,x,y,s)
def ortiz(x,y,s=1.05,**k): return person(x,y,s,hat="#24305a",cap=True,coat="#8a8f9a",skin="#c88a5a",mustache="#1a1414",**k)
def cane(x,y,s=1,rot=0):
    o=P("M0 120 L0 -40 Q0 -80 -36 -80 Q-70 -80 -70 -46",sw=26)+P("M0 120 L0 -40 Q0 -80 -36 -80 Q-70 -80 -70 -46",sw=18,s="#fff")
    o+=''.join(L(-8,yy,8,yy-16,"#e0383a",7) for yy in range(110,-40,-28))+L(-20,-76,-30,-88,"#e0383a",7)+L(-54,-74,-66,-62,"#e0383a",7)
    return G(o,x,y,s,rot=rot)
def wall(): return R(-10,-10,1100,1100,"#3a3350")+''.join(R(x,0,6,640,"#2c2640") for x in range(60,1080,140))+''.join(R(x,60,90,120,"#ffd84a",8,4,o=.25) for x in range(90,1080,280))
def floor(y=700): return R(-10,y,1100,1100-y,"#5a5468")+''.join(L(x,y,x-200,1080,"#4a4458",4) for x in range(0,1400,160))
def conveyor(x,y,w,canes=True,seed=1):
    o=R(x,y,w,40,"#2a2d3c",16,5)+''.join(C(x+20+i*60,y+20,14,"#8a8f9a",4) for i in range(w//60))+R(x,y+40,20,120,"#5a5f6a",3,4)+R(x+w-20,y+40,20,120,"#5a5f6a",3,4)
    if canes:o+=''.join(G(P("M0 0 L0 -50 Q0 -66 -16 -66 Q-30 -66 -30 -52",sw=16)+P("M0 0 L0 -50 Q0 -66 -16 -66 Q-30 -66 -30 -52",sw=10,s="#fff")+L(-4,-14,4,-22,"#e0383a",5)+L(-4,-34,4,-42,"#e0383a",5),x+40+i*70,y) for i in range(w//70-1))
    return o
def mixer(x,y,s=1,on=True,jam=False):
    o=R(-110,-260,220,260,"#c8cdd6",30,6)+P("M-110 -260 L-60 -330 L60 -330 L110 -260Z","#9aa2b0",6)+R(-30,-420,60,90,"#7a8290",6,5)+C(0,-140,50,"#ffb0c8",5)+P("M-30 -140 Q0 -180 30 -140 Q0 -100 -30 -140",sw=6,s="#e0383a")
    o+=R(-60,-40,120,40,"#2a2d3c",8,4)+C(70,-220,14,"#3ac06a" if on and not jam else "#e0383a",4)
    if jam:o+=''.join(C(dx,-460-i*40,30+i*10,"#9aa0a8",o=.6) for i,dx in enumerate([-20,20,-10]))
    return G(o,x,y,s)
def window(x,y,w,h,inside=''): return R(x-14,y-14,w+28,h+28,"#7a8290",10,6)+R(x,y,w,h,"#1c2238",4,4)+inside+L(x+w/2,y,x+w/2,y+h,"#7a8290",10)+R(x,y,w,h,"#cfeeff",4,0,o=.12)
def card(x,n,t,c): return R(x,190,440,170,c,26,8)+T(x+220,262,n,62,"#fff",sw=9)+T(x+220,334,t,34,"#fff",sw=9)
def bulb(x,y,on=True): return L(x,0,x,y-40,K,4)+(glow(x,y,120,o=.8) if on else '')+C(x,y,26,"#fff3b0" if on else "#4a4a58",4)
def stairs(x,y,n=8):
    return ''.join(R(x+i*60,y-i*50,80,18,"#8a8f9a",3,4) for i in range(n))+L(x,y-60,x+n*60,y-n*50-60,"#7a8290",8)+''.join(L(x+i*60+20,y-i*50,x+i*60+20,y-i*50-60,"#7a8290",5) for i in range(n))
S=[]
# 1 factory floor, workers turn
b=wall()+floor(700)+bulb(240,110)+bulb(840,110)+conveyor(60,660,960)+mixer(880,660,.8)
b+=T(540,230,"THE DAY AFTER CHRISTMAS",48,"#ffd84a",-2,sw=11)
b+=crowd([(150,860,.55),(330,880,.6),(520,850,.55)],seed=27)
b+=milo(760,1070,.9,pose="point",mood="shock",flip=True,look=-10)+rae(940,1070,1.0,pose="hug",mood="worry",look=-10)
S.append(b)
# 2 up the stairs, lock the door
b=wall()+floor(780)+stairs(240,880,9)+R(780,180,280,300,"#4a4458",8,6)+R(800,200,240,140,"#cfeeff",4,4,o=.5)+R(760,430,60,50,"#e0383a",6,4)
b+=rae(870,470,.55,pose="pull",mood="brave")+milo(990,470,.48,pose="up",mood="shock",flip=True)
b+=crowd([(120,1060,.55),(320,1075,.6),(520,1080,.55)],seed=5)+T(380,250,"LOCK THE DOOR",58,"#ffd84a",-3,sw=12)
b+=mixer(100,800,.5)
S.append(b)
# 3 from the control room, crowd at the roaring mixers, lights flicker
ins=floor(560).replace('y="560"','y="560"')
b=R(-10,-10,1100,1100,"#2c2640")+window(80,240,920,560,R(80,240,920,560,"#4a4458")+''.join(mixer(x,760,.55,True) for x in(250,540,830))+crowd([(200,800,.35),(330,800,.33),(470,805,.35),(610,800,.34),(760,805,.35),(880,800,.33)],seed=8))
b+=T(320,450,"ROAR",70,"#ff9a5a",-8,sw=12)+T(800,430,"ROAR",60,"#ff9a5a",8,sw=12)+bulb(540,120,False)+T(540,190,"FLICKER",44,"#fff3b0",0,sw=10)
b+=R(-10,860,1100,240,"#5a5f6a")+''.join(R(120+i*120,890,70,40,c,8,4) for i,c in enumerate(["#e0383a","#3ac06a","#ffd84a","#5ad0ff","#e0383a","#3ac06a","#ffd84a"]))
b+=milo(960,1080,.6,pose="hold",mood="worry",flip=True)
S.append(b)
# 4 three seconds of quiet, every face turns up
b=R(-10,-10,1100,1100,"#151225")+R(-10,700,1100,400,"#26223a")
b+=''.join(G(person(0,0,1,coat=c,skin="#a9c48f",pants="#3a3d4c",pose="down",mood="calm",zombie=True,hat=None,look=0)+EL(0,-221,20,12,"#a9c48f")+EL(0,-219,9,13,"#3a3a3a",3),x,y,s) for (x,y,s),c in zip([(140,1000,.6),(330,960,.55),(540,1010,.62),(740,960,.55),(930,1000,.6),(240,860,.42),(640,850,.42),(860,860,.4)],["#5b6b5a","#6b5a6a","#4e6078","#75614c","#5a4f70","#7a5050","#5b6b5a","#4e6078"]))
b+=T(540,300,"3 SECONDS OF QUIET",60,"#cfeeff",0,sw=12)+P("M540 400 l-30 60 h60z","#cfeeff",4)+T(540,560,"THEY LOOKED UP",50,"#ff6a5a",-2,sw=11)
S.append(b)
# 5 candy canes and half an orange, the rule
b=R(-10,-10,1100,1100,"#4a4458")+R(-10,640,1100,460,"#7a5a3c")+''.join(L(0,y,1080,y,"#6a4a2c",4) for y in range(680,1080,60))
b+=R(120,230,840,320,"#2a2d3c",14,6)+''.join(C(180+i*70,300,12,c,3) for i,c in enumerate(["#3ac06a","#e0383a","#ffd84a"]*4))+''.join(R(200+i*140,360,90,60,"#5ad0ff",6,4,o=.6) for i in range(5))
b+=''.join(cane(400+i*50,700,.6,rot=-10+i*5) for i in range(2))+C(640,760,56,"#ff9a2a",5)+L(640,704,640,816,K,5)+R(560,880,220,90,"#fff",12,5)+T(670,940,"2 A DAY",44,"#e0383a",sw=0)
b+=rae(200,1070,.95,pose="point",mood="calm",look=12)+milo(920,1070,.75,pose="hold",mood="happy",flip=True,look=-10)
S.append(b)
# 6 walkie crackles: Mr. Ortiz in the warehouse
b=R(-10,-10,1100,1100,"#3a3350")+R(80,170,180,300,"#2a2d3c",20,6)+L(220,170,240,80,K,8)+R(110,220,120,90,"#5ad0ff",8,4)+''.join(C(140+i*30,380,9,K) for i in range(4))+T(330,230,"KSSHH",52,"#fff3b0",-8,sw=10)
b+=R(470,160,560,420,"#1c2238",20,6)+''.join(R(500+i*130,380-j*90,110,80,"#c89a5a",4,4) for i in range(4) for j in range(3))+ortiz(760,560,.75,pose="wave",mood="happy")+glow(760,300,260,o=.3)
b+=T(750,640,"MR. ORTIZ, NIGHT GUARD",40,"#ffd84a",0,sw=9)
b+=milo(330,1070,.9,pose="hold",mood="happy",look=10)+rae(560,1070,.9,pose="down",mood="calm",look=10)+T(820,900,"HA HA",60,"#ffd84a",8,sw=12)
S.append(b)
# 7 mixer jams, quiet spreads, crowd on the stairs
b=wall()+floor(780)+mixer(220,800,.75,on=False,jam=True)+T(220,320,"CLUNK",66,"#ff6a5a",-6,sw=12)+stairs(470,900,8)
b+=crowd([(560,880,.5),(680,820,.48),(800,770,.46),(420,1060,.6)],seed=41)+T(760,230,"THE QUIET SPREAD",50,"#cfeeff",2,sw=11)
S.append(b)
# 8 Milo in the conveyor, pulls the tray; walkie silent
b=R(-10,-10,1100,1100,"#2a2d3c")+''.join(G(C(0,0,120,"#5a5f6a",6)+''.join(R(-20,-150,40,40,"#5a5f6a",4,5,o=1).replace('x="-20"',f'x="-20" transform="rotate({a})"') for a in range(0,360,45))+C(0,0,40,"#2a2d3c",5),x,y,s) for x,y,s in((180,240,.9),(900,300,.7),(150,860,.6)))
b+=R(220,560,640,120,"#4a4458",10,6)+milo(520,800,.85,pose="pull",mood="brave")+R(600,420,120,30,"#c8cdd6",4,4)+T(540,180,"PULL IT OUT",60,"#ffd84a",-2,sw=12)
b+=R(860,760,140,220,"#1c2238",16,5)+R(885,800,90,60,"#3a3d4c",6,4)+T(930,940,"...",60,"#8a8f9a",0,sw=8)+T(930,1040,"SILENT",36,"#ff6a5a",0,sw=8)
S.append(b)
# 9 dawn whistle in the yard, crowd walks out
b=R(-10,-10,1100,700,"url(#dusk)")+R(-10,660,1100,440,"#dbe6f5")+snow(30,6,0,640)+R(40,240,420,440,"#5a5468",8,6)+R(150,460,200,220,"#2a2d3c",6,5)+T(250,320,"CANDY CO",40,"#ff7aa8",sw=0)
b+=L(820,700,820,260,"#7a8290",14)+R(780,220,80,60,"#c8cdd6",10,5)+T(900,210,"WHEEEE",50,"#fff3b0",10,sw=10)+''.join(P(f"M{860+i*20} {250-i*10} q30 -10 60 0",sw=5,s="#fff",o=.8) for i in range(3))
b+=crowd([(300,760,.4),(420,800,.42),(540,850,.46),(650,900,.5),(760,960,.52)],seed=12)
S.append(b)
# 10 Mr. Ortiz waves, points to the truck
b=R(-10,-10,1100,700,"url(#dusk)")+R(-10,640,1100,460,"#dbe6f5")+snow(25,14,0,640)
b+=R(560,420,460,260,"#f4f4f4",10,6)+R(560,470,460,50,"#ff7aa8",0,0)+T(790,610,"DELIVERY",44,"#e0383a",sw=0)+R(440,500,140,180,"#3a7ae0",14,6)+R(460,520,90,60,"#cfeeff",6,4)+C(500,690,40,K)+C(900,690,40,K)
b+=ortiz(300,1000,1.1,pose="point",mood="happy",flip=False)+R(370,770,40,24,"#c8cdd6",8,3)+T(540,180,"HE PULLED THEM AWAY",50,"#ffd84a",-2,sw=11)
S.append(b)
# 11 choice
b=wall()+floor(720)+conveyor(60,700,960)+crowd([(860,1060,.5),(1000,1070,.5)],seed=19)
b+=card(70,"1","SHUT IT OFF","#2f6a9a")+card(570,"2","KEEP RUNNING","#c43c3c")
b+=milo(360,1070,.85,pose="point",mood="brave",look=12)+rae(560,1070,.95,pose="hug",mood="worry",look=12)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Shut it off or keep running? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("candy-factory.json","w"))
