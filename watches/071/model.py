# Philippe Dufour Simplicity, 37 mm. Case 143 units, so 1 mm = 3.86 units. 9 mm = 35 units thick.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
F=Front('071/front.svg');M,ML,MD='#d9a27c','#ecc3a4','#a9704c';DARK,EDGE,LIN_='#4b2e22','#3b231a','#c98f5e'
R=71.5
parts=[body(circle(70.5),[(-16,0),(-9,.8),(-4,3.4),(-1.2,7.6),(-1,9)],M,bottom=M),
 body(circle(70.5),[(-1,9),(0,11.5),(0,16),(-1,18.5)],M),
 body(circle(R),[(-1,18.5),(0,20.5),(-.2,25),(-2,29),(-5.5,31.6),(-10.5,32.4)],ML,cap=ML,layer=1),
 flat(F,(19,len(F.kids)-1),32.4),
 body(circle(59.5),[(0,32.3),(-1,34),(-6,35)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 rod(90,69,81,11.2,14.5,M,ML,ridges=20,cap_ring=.72)]
top=[(44,18)]+smooth([(56,18),(64,16),(73,11),(82,4),(90,-3.5)]);low=smooth([(87.5,-9),(78,-5),(70,0),(62,3.5),(54,5)])+[(44,5)]
parts+=lugs(top+low,38.4,lambda d:53-(d-44)*.09 if d<62 else 51.4-(d-62)*.23,ML,M,MD,crease=(0,len(top)-1,len(top)))
parts+=Band(strap_curve(76,-2.5),37,8,DARK,EDGE,LIN_,F,[0,1,2,3,4,5]).parts()
if __name__=='__main__':
    q=placed(316,335,(-.554,-.8326),.2531);SI,SID,GO='#cfd2d4','#b3b7ba','#d6a94a'
    j=lambda x,y,r=1.9:dot_(q,x,y,r+1.1,'#e4e6e8',.5)+dot_(q,x,y,r,'#a52a5a',.6)
    a=lining(37,76,142,DARK,LIN_,9,'#f0d9bb')+C(71.5,M,2)+C(67.4,'none',3,ML)+C(62.4,MD,1.2)+C(61,'#6e7175',1)
    m=gear(q,140,235,17,'#a8adb1',36)+gear(q,215,190,11,'#bcc0c3',26)
    m+=gear(q,340,345,14.5,GO,44)+C(9.5,'#6e7175',.6,x=q(340,345)[0],y=q(340,345)[1])+gear(q,392,435,11,GO,34)
    m+=C(21.5,'none',3.2,INK,*()) .replace('cx="100" cy="140"','cx="%s" cy="%s"'%tuple(f(v) for v in q(440,275)))+C(21.5,'none',1.8,GO).replace('cx="100" cy="140"','cx="%s" cy="%s"'%tuple(f(v) for v in q(440,275)))
    m+=poly(q,[(560,285),(585,420),(500,560),(500,470),(470,440),(425,440),(405,395),(440,378),(500,350)],SI,1.2)
    m+=poly(q,[(306,610),(312,500),(330,462),(350,432),(380,415),(415,430),(425,455),(505,455),(560,500),(430,600)],SI,1.2)
    plate_=[(205,142),(262,95),(332,92),(352,140),(366,185),(330,220),(328,268),(352,292),(362,330),(352,378),(326,404),(332,436),(308,462),(298,505),(296,600),(200,590),(60,470),(60,330),(115,332)]
    m+='<clipPath id="pl71"><path d="%s"/></clipPath>'%pd([q(x,y) for x,y in plate_])+poly(q,plate_,SI,1.4,round_=False)
    st=''.join('M%s %sL%s %s'%tuple(f(v) for v in q(0,y)+q(420,y-55)) for y in range(110,700,44))
    m+=f'<g clip-path="url(#pl71)">'+P(st,'none',4.6,SID)+'</g>'+poly(q,plate_,'none',1.4,round_=False)
    m+=poly(q,[(338,95),(400,88),(478,150),(462,205),(474,270),(440,306),(402,284),(388,205)],SI,1.3)
    for x,y in((200,265),(305,425),(378,442),(438,403),(440,276),(430,350)):m+=j(x,y)
    m+=dot_(q,311,336,6.2,'#e4e6e8',.6)+dot_(q,311,336,4.8,'#a52a5a',.8)+dot_(q,311,336,1.5,'#d9dcde',.5)
    for x,y,r,b in((318,165,3.9,-30),(420,152,3.9,20),(95,362,3.9,40),(135,497,2.4,0),(258,553,3.9,-20),(345,558,3.9,60),(474,494,3.9,10),(521,404,3.9,-50),(222,135,3.4,30)):m+=scr(q,x,y,r,b)
    A=lambda x,y:degrees_(q,x,y)
    def degrees_(q,x,y):
        X,Y=q(x,y);return math.degrees(math.atan2(X-100,140-Y))%360
    b0,b1=A(275,528),A(131,352)
    m+=arcbar(47.6,b0,b1,10.6,INK)+arcbar(47.6,b0,b1,8.6,'#dcb95c')+arcbar(47.6,b0+6,b1-6,2.2,'#8a6a24')+arcbar(51,b0+7,b1-7,1,'#8a6a24')
    for x,y in((270,516),(131,356)):X,Y=q(x,y);m+=C(1.7,'#2b4fa0',.6,x=X,y=Y)
    (x0,y0),(x1,y1)=q(376,543),q(448,508);d_=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
    m+=P(d_,'none',9,INK,'stroke-linecap="round"')+P(d_,'none',7.2,'#dcb95c','stroke-linecap="round"')
    for X,Y in((x0,y0),(x1,y1)):m+=C(1.6,'#2b4fa0',.6,x=X,y=Y)
    a+=clipped('w71',60.6,m)+C(61,'none',1.2)
    back(71,'6 8 10 12 14-16',a);sheet(71,parts)
