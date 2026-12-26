# Longines 13ZN. Case 146 units = 36.5 mm, so 1 mm = 4 units. 11.7 mm = 47 units thick with the glass.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"081"))
from h import *
F=Front('082/front.svg')
M,ML,MD='#c5cacf','#dfe2e5','#a4aab0'
top=[(42,22.5),(54,22.5)]+smooth([(55,22.5),(62,20.5),(70,13.5),(78,5),(86,-1)]);low=smooth([(85,-7.6),(79,-7.6),(72,-3),(65,1.4),(58,3.6)])+[(42,3.6)]
parts=[
 body(circle(68),[(-7,0),(-2,.8),(0,3),(0,5)],ML,bottom=ML,bias=-22),
 body(circle(71.5),[(-1,4),(0,5),(0,24)],M,bias=-20),
 body(circle(73),[(-1.2,24),(0,25),(0,29),(-1.4,30.5)],ML,cap=M,layer=1),
 body(circle(69),[(0,30.5),(-.6,34.6),(-1.5,35.6)],ML,cap=ML,layer=1),
 fl(F,(20,20),35.6),fl(F,(21,52),34.6,1),
 body(circle(64.5),[(0,35.6),(-.4,38.6),(-2.6,41.6),(-9,44.8),(-20,46.6),(-32,47)],GL,s=1.2,layer=1,views=SIDES,bias=5),glass_(64,[(0,35.6),(-.4,38.6),(-2.6,41.6),(-9,44.8)]),
 turned_part(90,[(70,7),(72.5,7),(72.5,9),(83,9),(84,8.2)],14.5,M,ML,ridges=22,rr=(72.5,83,9),bias=-3)]
for a in(60,120):parts+=[rod(a,69,79.5,3.6,14.5,MD,MD,bias=-4),block(a,79,85.5,15,9.6,19.4,ML,ML,bias=-3)]
parts+=lugs(top+low,38,lin([(42,60),(60,55),(72,52.3),(80,49),(86,44)]),ML,M,MD,crease=(0,len(top)-1,len(top)))
for s in(-1,1):parts.append(pinhole(79.5,-2.6,49.4,s,1.9))
parts+=strap(74,-1.6,36.5,9,'#6d4229','#5c3620','#d8cbb0',F,[0,1,2,3,4])
if __name__=='__main__':
    back(82,'0-1',lining(36.5,74,14,'#d8cbb0','#a08a66'));s=open(HERE+'/082/back.svg').read()
    back(82,'5 7 9 11 13-17',C(73,M,1.8)+C(71.3,ML,.9)+C(68,ML,1.2)+C(62,SW,.8,LIN));t=open(HERE+'/082/back.svg').read()
    open(HERE+'/082/back.svg','w').write(s.replace('</svg>','')+re.sub(r'^<svg[^>]*>','',t));sheet(82,parts)
