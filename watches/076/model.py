# George Daniels Space Traveller, 62.5 mm. Case 143 units, so 1 mm = 2.29 units. Thickness is an estimate from an angled photo: about 13 mm = 30 units.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
F=Front('076/front.svg');n=len(F.kids);M,ML,MD='#ddb04c','#f2da96','#a07a26';Z=15;R=71.5
sm=lambda P:smooth(P,4)
ringp=[(17.2*sin(2*pi*i/60),-99-17.2*cos(2*pi*i/60)) for i in range(61)]
def bow(V):
    d=pd([V.pr(x,y,Z) for x,y in ringp],False);return path(d,s=8.4)+path(d,s=5,c=M)
base=[(-7.5,-68),(-7.5,-74),(-10.5,-80.5),(-16.5,-89),(-8,-84),(0,-83.2),(8,-84),(16.5,-89),(10.5,-80.5),(7.5,-74),(7.5,-68)]
parts=[body(circle(R),sm([(-40,0),(-20,1),(-7,3.4),(-1.6,6.4),(-.8,8)]),M,bottom=M),
 body(circle(R),[(-.8,8),(-1,8.6),(-1,11.8)],M,knurl=150,line=MD),
 body(circle(R),[(-1,11.8),(-.2,12.6),(0,15),(-.2,17.4),(-1,18.2)],ML),
 body(circle(R),[(-1,18.2),(-1,21.6)],M,knurl=150,line=MD),
 body(circle(R),[(-1,21.6),(-.6,22.2),(-1.4,25),(-4.3,26)],ML,cap=M,layer=1),
 flat(F,(6,n-1),26),
 body(circle(66),sm([(0,25.9),(-3,27.6),(-14,29.4),(-32,30)]),GL,s=1.2,layer=1,views=SIDES,bias=20),
 free(bow,(0,-99,Z),bias=-1),solid([(base,Z-5.5),(base,Z+5.5)],M,ML,1.4,at=(0,-78,Z),bias=2)]
if __name__=='__main__':
    q=placed(518,512,(-.645,-.766),.2);GO,GOL,GD,ST_,BL='#d9b45a','#e8cc83','#a5802f','#b9bec3','#2b4fa0'
    a=P('M88 210.5H112V215.5H88Z',M,1.4)+P('M94 210.5V215.5M106 210.5V215.5','none',1)+f'<rect x="40" y="215.5" width="120" height="7.5" rx="3.6" fill="{M}" stroke="{INK}" stroke-width="1.8"/>'+P('M45 218H155','none',1.3,ML)
    a+=C(71.5,M,2)+C(68.4,'none',2,ML)+C(65.4,MD,1.1)+C(62.4,'#caa349',1)
    m=gear(q,340,470,23,'#c99f45',60)+gear(q,540,330,23,'#c99f45',60)+gear(q,470,420,13,'#c99f45',40)
    m+=gear(q,336,455,16.5,ST_,44)+gear(q,518,325,16.5,ST_,44)
    for x,y in((336,455),(518,325)):m+=dot_(q,x,y,12.5,'none',.5,'#8b9197')
    m+=gear(q,490,640,12,'#c99f45',44)+gear(q,475,705,11,'#c99f45',40)+gear(q,690,520,12,'#c99f45',44)+gear(q,755,615,11,'#c99f45',40)
    m+=poly(q,[(560,790),(495,790),(520,668),(560,650),(640,690)],GOL,1.1)+poly(q,[(700,640),(690,560),(780,520),(840,560),(790,630)],GOL,1.1)
    m+=poly(q,[(265,630),(360,545),(490,432),(620,360),(710,300),(790,395),(700,430),(655,490),(570,512),(510,585),(430,650),(375,715)],GOL,1.4,round_=False)
    m+=poly(q,[(372,478),(312,482),(292,380),(338,292),(430,260),(556,306),(538,358),(465,350),(405,372),(378,430)],GOL,1.3)
    for x,y in((435,287),(317,371)):m+=scr(q,x,y,3.1,30,BL)
    m+=dot_(q,381,331,6.4,GO,.8)+dot_(q,381,331,3.8,'#e8cc83',.7);X,Y=q(381,331);m+=f'<rect x="{f(X-1.9)}" y="{f(Y-1.9)}" width="3.8" height="3.8" fill="{INK}"/>'
    for x,y in((336,455),(518,323)):X,Y=q(x,y);m+=C(3.6,'#d9dcde',.7,x=X,y=Y)+f'<rect x="{f(X-1.3)}" y="{f(Y-1.3)}" width="2.6" height="2.6" fill="#8b9197" stroke="{INK}" stroke-width=".5"/>'
    for x,y,b in((327,670,20),(727,365,-30)):m+=scr(q,x,y,4.6,b,BL)
    for x,y in((398,560),(616,395)):m+=dot_(q,x,y,3.6,'#e8cc83',.8)+dot_(q,x,y,1.7,INK,0)
    for x,y in((485,598),(634,486),(530,682),(735,612),(617,692),(690,637)):m+=dot_(q,x,y,1.6,'#8d3a86',.5)
    for x,y in((513,767),(782,560)):m+=scr(q,x,y,3.6,50,BL)
    # balance wheel with its spring, under a steel bridge
    X,Y=q(615,617);m+=C(21.5,'#8a6d2e',1,x=X,y=Y,more='fill-opacity=".35"')+C(21.5,'none',3,INK,x=X,y=Y)+C(21.5,'none',1.7,'#d9dcde',x=X,y=Y)+P(f'M{f(X-20)} {f(Y)}H{f(X+20)}M{f(X)} {f(Y-20)}V{f(Y+20)}','none',2.6,INK)+P(f'M{f(X-20)} {f(Y)}H{f(X+20)}M{f(X)} {f(Y-20)}V{f(Y+20)}','none',1.4,'#d9dcde')
    for r in(4.6,6.4,8.2,10):m+=C(r,'none',.55,'#5a5f65',x=X,y=Y)
    m+=poly(q,[(462,455),(492,432),(560,522),(612,590),(652,640),(638,656),(598,606),(540,540)],'#d9dcde',1.1,round_=False)+scr(q,512,488,2.6,60,'#c3c8cc')+dot_(q,619,608,2.6,'#e4e6e8',.6)+dot_(q,619,608,1.5,'#a52a5a',.4)
    (x0,y0),(x1,y1)=q(400,622),q(470,548);m+=P(f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}','none',2.6,GD,'stroke-linecap="round"')
    (x0,y0),(x1,y1)=q(590,452),q(672,412);m+=P(f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}','none',2.6,GD,'stroke-linecap="round"')
    a+=clipped('w76',61.9,m)+C(62.4,'none',1.1)
    back(76,'0-3',a);sheet(76,parts)
