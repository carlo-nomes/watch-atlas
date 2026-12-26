# Audemars Piguet Royal Oak 15202BA. Case 147 units = 39 mm, so 1 mm = 3.77 units. 8.1 mm = 30.5 units thick.
# The front comes from draw.py. Back after a straight dealer photo of the same watch, side after two angled photos.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'001'))
from parts import *
G,GL_,GD,GE,GW='#dcb968','#efd896','#b9933f','#8f6d2a','#f6e7b8';WG='#e6e8ea'
F=Front('107/front.svg')
out=plin([(0,73.5),(8,73.3),(15,72.8),(22,72),(29.5,70.7),(52.9,61),(74.5,53.7),(91.3,48.9)])
top=plin([(0,18),(45,18),(74.5,14.5),(91.3,4.5)]);bot=plin([(0,3),(40,3),(70,1),(80,-4),(91.3,-6)])
E8=[22.5+45*i for i in range(8)];A,B=rays(pts(F,7),E8),rays(pts(F,8),E8)
C8=[(28.9,-69.9),(69.9,-28.9),(69.9,28.9),(28.9,69.9),(-28.9,69.9),(-69.9,28.9),(-69.9,-28.9),(-28.9,-69.9)]
D8=[(27.2,-65.1),(65.1,-27.2),(65.1,27.2),(27.2,65.1),(-27.2,65.1),(-65.1,27.2),(-65.1,-27.2),(-27.2,-65.1)]
def edge(V):
    o=''
    for (x,y),(u,v) in zip(C8,D8):
        d=(x/75.2,y/75.2,.9 if V.v[2]>.01 else 0)
        o+=lines([((x,y,20),(x,y,24.5),(x/75.2,y/75.2,0)),((x,y,24.5),(u,v,29.6),d)],V,1)
    return o
def side(V):  # corner lines in the side, level with the ring corners, and the white gold screw that holds the bracelet
    o=''
    for h in(-1,1):
        o+=lines([((h*out(29.5),v*29.5,3),(h*out(29.5),v*29.5,18),(h,0,0)) for v in(-1,1)],V,.9)
        for v in(-1,1):o+=spot((h*out(84),v*84,1.4),2.7,h,V,60,WG)
    for i,v in((5,-1),(6,1)):          # sloping end with its studs, also seen from above and below
        if V.v[2]>.01 or V.v[1]*v>.5:o+=on(F,[i],lambda x,y:top(y),V)
    return o
n=len(F.kids)
parts=[body(circle(60),[(-3,0),(0,1.5),(0,5)],GL_,bottom=GL_,bias=-20),bridge(91.3,out,top,bot,G,GL_,side),
 solid([([(x*.97,y*.97) for x,y in A],17.5),([(x*.97,y*.97) for x,y in A],20)],'#26282c',None,1.2,layer=1,at=(0,0,0)),
 solid([(A,20),(A,24.5),(B,29.6)],GW,GL_,1.7,layer=1,at=(0,0,10),extra=edge),
 flat(F,[8]+list(range(10,n)),29.7),
 body(circle(55.5),[(0,29.4),(-.4,30.5)],GL,s=1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(70,7),(75,7),(75,9.1),(83,9.1),(85.6,6)],10.8,GL_,GL_,n=6,phase=pi/6,bias=8,ring=.75)]
curve=smooth([(90.7,4.2),(96.7,.4),(104.7,-6),(112.7,-13.4),(121.7,-23),(130.7,-34),(140.7,-48)])
parts+=Bracelet(curve,plin([(80,48),(91.3,48),(115,44.2),(146,40.4)]),9.5,G,GL_,None,F,[0,1],joints=(115,)).parts()
if __name__=='__main__':
    GO,GOD='#e3ae80','#a8744a'
    oct_='M128.9 70.1Q152 88 169.9 111.1Q176.1 140 169.9 168.9Q152 192 128.9 209.9Q100 212.1 71.1 209.9Q48 192 30.1 168.9Q23.900 140 30.1 111.1Q48 88 71.1 70.1Q100 67.9 128.9 70.1Z'
    a=''
    for v in(1,-1):   # sloping case ends and the underside of the studs at the first joint
        a+=P(f'M46.4 {140+v*76}H153.6','none',1.1)
        for x in(-24,24):a+=f'<rect x="{100+x-7}" y="{f(140+(v*76 if v>0 else -99.5))}" width="14" height="23.5" rx="2.4" fill="{GD}" stroke="{INK}" stroke-width="1.3"/>'
    a+=P(oct_,GL_,1.8)+P('M127.5 73.5Q149 91 166.5 112.5M166.5 167.5Q149 189 127.5 206.5M72.5 206.5Q51 189 33.5 167.5M33.5 112.5Q51 91 72.5 73.5','none',1.4,GW)
    for x,y,t in((-24.7,-59.5,-45),(24.7,-59.5,20),(59.5,-24.7,-50),(59.5,24.7,-10),(24.7,59.5,-15),(-24.7,59.5,85),(-59.5,24.7,-55),(-59.5,-24.7,0)):a+=screw(100+x,140+y,4.7,t,'#d9dcdf',1.1)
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
