# Junghans Max Bill, hand-wound. Case 146 units = 34 mm, so 1 mm = 4.29 units. 9 mm = 38 units thick, much of it glass. Heights measured on a straight side photo.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"081"))
from h import *
F=Front('089/front.svg')
M,ML,MD='#cbd0d4','#e4e7ea','#9ba1a7'
top=[(48,14),(57,12.6),(77.5,7),(78.9,6)];low=[(78.9,-2),(78,-3.2),(70.5,-4),(52.5,5.6),(48,6)]
parts=[
 body(circle(66),[(-40,0),(-24,.5),(-10,2.2),(-2,4.4),(0,6)],ML,bottom=ML,bias=-22),
 body(circle(73),[(-5.5,5.8),(-1,12.6),(0,14.4),(0,19.6),(-1.6,21.2)],M,cap=ML,bias=-20),
 body(circle(73),[(0,14.4),(0,19.6),(-1.6,21.2)],M,cap=ML,layer=1),
 fl(F,(12,33),21.2),
 body(circle(70.4),[(0,21.2),(-.3,24),(-2.6,29),(-8,33.6),(-17,36.6),(-30,37.8),(-44,38.2)],GL,s=1.2,layer=1,views=SIDES,bias=5),glass_(70.2,[(0,21.2),(-.3,24),(-2.6,29),(-8,33.6),(-17,36.6),(-30,37.8)]),
 turned_part(90,[(69,6),(73.5,6),(73.5,9.8),(81.5,9.8),(82.5,9)],12,M,ML,ridges=24,rr=(73.5,81.5,9.8),bias=-3)]
parts+=lugs(top+low,39.5,lin([(48,48.5),(60,47),(74,45.3),(78.9,41.5)]),ML,M,MD,crease=(0,3,4,6))
parts+=strap(66.5,3.4,39.3,10,'#a9755c','#8d5c44','#cfc2ae',F,[0,1,2,3,4])
if __name__=='__main__':
    back(89,'0-1',lining(39.5,65,48,'#cfc2ae','#8f8069')+P('M61 62.500H139M61 217.500H139','none',.9,'#8d5c44'));s=open(HERE+'/089/back.svg').read()
    a=C(73,M,1.8)+C(70.5,'#3f444a',.9)+C(67.5,ML,1.1)+C(66,SW,1.2)
    for r in(68,248):a+=C(2.6,'#4d535a',1,x=100+58*sin(D(r)),y=140-58*cos(D(r)))
    a+=arcbar(41,-78,78,2.8,SD)+arcbar(41,142,218,2.8,SD)+bar(100,129,22,2.6)+bar(100,141,34,3)
    back(89,'5-10',a);t=open(HERE+'/089/back.svg').read()
    open(HERE+'/089/back.svg','w').write(s.replace('</svg>','')+re.sub(r'^<svg[^>]*>','',t));sheet(89,parts)
