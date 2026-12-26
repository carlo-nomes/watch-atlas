# Audemars Piguet Royal Oak 15202BA. Case 147 units = 39 mm, so 1 mm = 3.77 units. 8.1 mm = 30.5 units thick.
# The front comes from draw.py. Back after a straight dealer photo of the same watch, side after two angled photos.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'001'))
from parts import *
G,GL_,GD,GE,GW='#dcb968','#efd896','#b9933f','#8f6d2a','#f6e7b8';WG='#e6e8ea'
F=Front('107/front.svg')
out=plin([(0,73.5),(19,73.5),(30,71),(74.5,53.6),(90.6,48.7)])
top=plin([(0,18),(45,18),(74.5,14.5),(90.6,4.5)]);bot=plin([(0,3),(40,3),(70,1),(80,-4),(90.6,-6)])
E8=[22.5+45*i for i in range(8)];A,B=rays(pts(F,7),E8),rays(pts(F,8),E8)
C8=[(28.78,-69.48),(69.48,-28.78),(69.48,28.78),(28.78,69.48),(-28.78,69.48),(-69.48,28.78),(-69.48,-28.78),(-28.78,-69.48)]
D8=[(26.86,-64.86),(64.86,-26.86),(64.86,26.86),(26.86,64.86),(-26.86,64.86),(-64.86,26.86),(-64.86,-26.86),(-26.86,-64.86)]
def edge(V):
    o=''
    for (x,y),(u,v) in zip(C8,D8):
        d=(x/75.2,y/75.2,.9 if V.v[2]>.01 else 0)
        o+=lines([((x,y,20),(x,y,24.5),(x/75.2,y/75.2,0)),((x,y,24.5),(u,v,29.6),d)],V,1)
    return o
def side(V):  # corner line in the side and the white gold screw that holds the bracelet
    o=''
    for h in(-1,1):
        o+=lines([((h*73.5,v*21,3),(h*73.5,v*21,18),(h,0,0)) for v in(-1,1)],V,.9)
        for v in(-1,1):o+=spot((h*out(83.5),v*83.5,1.4),2.7,h,V,60,WG)
    for i,v in((5,-1),(6,1)):          # sloping end with its studs, also seen from above and below
        if V.v[2]>.01 or V.v[1]*v>.5:o+=on(F,[i],lambda x,y:top(y),V)
    return o
n=len(F.kids)
parts=[body(circle(60),[(-3,0),(0,1.5),(0,5)],GL_,bottom=GL_,bias=-20),bridge(90.6,out,top,bot,G,GL_,side),
 solid([([(x*.97,y*.97) for x,y in A],17.5),([(x*.97,y*.97) for x,y in A],20)],'#26282c',None,1.2,layer=1,at=(0,0,0)),
 solid([(A,20),(A,24.5),(B,29.6)],GW,GL_,1.7,layer=1,at=(0,0,10),extra=edge),
 flat(F,[8]+list(range(10,n)),29.7),
 body(circle(54.8),[(0,29.4),(-.4,30.5)],GL,s=1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(70,7),(75,7),(75,9.1),(83,9.1),(85.6,6)],10.8,GL_,GL_,n=6,phase=pi/6,bias=8,ring=.75)]
curve=smooth([(90,4.2),(96,.4),(104,-6),(112,-13.4),(121,-23),(130,-34),(140,-48)])
parts+=Bracelet(curve,plin([(80,48),(90.6,48),(114.3,44.3),(146,40.5)]),9.5,G,GL_,None,F,[0,1],joints=(114.3,)).parts()
if __name__=='__main__':
    GO,GOD='#e3ae80','#a8744a'
    oct_='M128.78 70.52Q151.25 88.75 169.48 111.22Q172.48 140 169.48 168.78Q151.25 191.25 128.78 209.48Q100 212.48 71.22 209.48Q48.75 191.25 30.52 168.78Q27.52 140 30.52 111.22Q48.75 88.75 71.22 70.52Q100 67.52 128.78 70.52Z'
    a=''
    for v in(1,-1):   # sloping case ends and the underside of the studs at the first joint
        a+=P(f'M46.4 {140+v*76}H153.6','none',1.1)
        for x in(-24,24):a+=f'<rect x="{100+x-7}" y="{f(140+(v*77 if v>0 else -101.5))}" width="14" height="24.5" rx="2.4" fill="{GD}" stroke="{INK}" stroke-width="1.3"/>'
    a+=P(oct_,GL_,1.8)+P('M127.5 73.5Q149 91 166.5 112.5M166.5 167.5Q149 189 127.5 206.5M72.5 206.5Q51 189 33.5 167.5M33.5 112.5Q51 91 72.5 73.5','none',1.4,GW)
    for x,y,t in((-23.5,-59.5,-45),(23.5,-59.5,20),(59.5,-23.5,-50),(59.5,23.5,-10),(23.5,59.5,-15),(-23.5,59.5,85),(-59.5,23.5,-55),(-59.5,-23.5,0)):a+=screw(100+x,140+y,4.7,t,'#d9dcdf',1.1)
    a+=P('M88 78H112','none',2.6,GD,'stroke-linecap="round"')+P('M90 202.5H110','none',2.6,GD,'stroke-linecap="round"')
    a+=C(55.5,GW,1.2)+C(53.5,'#b7bcc0',.9)
    a+=C(44,'#6d6a63',.9)+C(39.5,'#cdd1d4',.9)
    a+=P('M72 113L88 101M112 101L134 122M118 178L136 160','none',.7,'#9da3a9')
    a+=C(16.2,'#aab0b4',1.1,x=89.3,y=118.4,more='')+C(15,'none',1.4,'#6f757b',x=89.3,y=118.4,more='stroke-dasharray="1 .9"')+C(2.4,'#4a4e53',.7,x=89.3,y=118.4)
    a+=C(9,'#c9b27a',1,x=75.2,y=138.3)+C(6,'#aab0b4',.8,x=75.2,y=138.3)+C(6.2,'#aab0b4',1,x=111.3,y=134.1)+C(7.2,'#aab0b4',1,x=123.5,y=135.2)+C(1.6,'#4a4e53',.5,x=123.5,y=135.2)
    a+=C(9.5,'none',2.6,'#c79a45',x=90,y=159)+P('M90 150V168M81 159H99','none',1.2,'#c79a45')
    for x,y in((114,117.3),(125.6,112),(132,119.4),(135.5,131.4),(122,153),(107,162)):a+=C(1.9,'#a8386b',.6,x=x,y=y)
    for x,y in((108,103.5),(79,148),(76,162),(134,155)):a+=C(2.2,'#8f959a',.7,x=x,y=y)
    a+=P('M46.5 139.5H63Q65 147 76 146.4L78 144.4H89Q91 131 100 131Q109 131 111 144.4H122L124 146.4Q135 147 137 139.5H153.5A53.5 53.5 0 0 1 46.5 139.5Z M63.5 145.5Q65 163 76 173L79.5 167H120.5L124 173Q135 163 136.5 145.5L133 150H121L119 148H110Q106 151 100 151Q94 151 90 148H81L79 150H67Z',GO,1.3,INK,'fill-rule="evenodd"')
    a+=P('M83 177Q100 173.5 117 177Q100 184.5 83 177Z','#6d6a63',.9)+arcbar(50.6,97,263,1.2,GOD)+P('M85 171H115','none',2.2,GOD,'stroke-linecap="round"')
    a+=C(5.6,GL_,1,y=140.5)+C(1.7,'#a8386b',.6,y=140.5)
    back(107,'0-4',a);sheet(107,parts)
