# Longines Lindbergh Hour Angle. Case 148 units = 47.5 mm, so 1 mm = 3.12 units. 16.15 mm = 50 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"081"))
from h import *
F=Front('081/front.svg')
M,ML,MD='#c3c8cd','#dfe2e5','#a9afb5'
top=[(45,31),(56,31)]+smooth([(57,31),(64,29.5),(72,25),(80,18),(87,12.5),(92,10.5)]);low=smooth([(92,3),(87,2.6),(80,4.5),(72,9),(64,13),(56,14.5)])+[(45,14.5)]
parts=[
 body(circle(71),[(-22,0),(-12,1.4),(-5,4.6),(-1.4,9),(0,13)],ML,bottom=ML,bias=-22),            # hinged lid, domed
 body(circle(71.5),[(-.8,13),(0,14.5),(0,30)],M,bias=-20),                                        # polished middle
 body(circle(71.8),[(-.6,30),(0,30.6),(0,37.4),(-.6,38)],MD,layer=1,knurl=60),                     # fixed ring with lines
 body(circle(74),[(-1.4,38),(0,39.2),(0,46.6),(-2.2,48.2)],MD,cap=ML,layer=1,knurl=120),           # turning ring, ribbed
 fl(F,(14,16),48.2),fl(F,(17,56),46.8,1),
 body(circle(59.5),[(0,48),(-1,49.4),(-4,50)],GL,s=1.1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(70,5.6),(78,5.6),(78.4,8.8),(81,11),(85.5,11.7),(89.5,10.4),(92,7),(93,3)],21,M,ML,ridges=22,rr=(78.6,91,11.3),bias=-3),
 block(114,69,75.6,10,12.5,20.5,M,ML,bias=-4),rod(114,75,77.2,2.6,16.5,M,ML,bias=-3),               # latch of the lid
 block(270,69,73.8,27,10.2,16.2,ML,M,bias=-4),block(270,70,74.2,12,10.2,16.2,ML,M,bias=-3)]          # hinge
parts+=lugs(top+low,37,lin([(45,57),(60,55.6),(75,53.4),(88,51),(92,48)]),ML,M,MD,crease=(0,len(top)-1,len(top)))
parts+=strap(78,8.5,36,10,'#4a2c1c','#3a2115','#b97a35',F,[0,1,2,3])
if __name__=='__main__':
    a=C(73.6,MD,1.4)+teeth(71.6,73.6,120,s=.7)+C(71.6,M,1.6)
    a+=P('M169.500 126.500H173.500V153.500H169.500Z',ML,1.2)+P('M169.500 134H173.500M169.500 146H173.500','none',1)
    a+=C(70,ML,1.4)+C(60,SW,.9,LIN)+arcbar(65,205,250,2.4,SD)+C(15.5,'none',1.1,LIN)+C(11,'none',.9,LIN)+arcbar(13.2,-60,60,1.6,SD)+arcbar(13.2,120,240,1.6,SD)+bar(100,140,12,2.4,SD)
    back(81,'0-1',lining(36,78,12,'#b97a35','#e6cf9f'));s=open(HERE+'/081/back.svg').read()
    back(81,'4-11',a);t=open(HERE+'/081/back.svg').read()
    open(HERE+'/081/back.svg','w').write(s.replace('</svg>','')+re.sub(r'^<svg[^>]*>','',t));sheet(81,parts)
