# Longines Weems Second-Setting Watch L2.713.4.13.0. Case 148 units = 47.5 mm, so 1 mm = 3.12 units. 16.15 mm thick = 50 units.
# The front comes from draw.py. Same case family as watch 081, whose helper file is used here.
# Back after dealer photos: plain polished hinged cover, domed, with a small round emblem in the middle; hinge at 9, latch at 4.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/081")
from h import *
I=json.load(open(V+'/114/idx.json'));F=Front('114/front.svg')
M,ML,MD='#c3c8cd','#dfe2e5','#a9afb5'
top=[(45,30),(55,30)]+smooth([(57,30),(64,28.5),(72,24),(80,17),(86,12),(89,10.5)]);low=smooth([(89,3.5),(86,3),(80,5),(72,9),(64,13),(56,14.5)])+[(45,14.5)]
parts=[
 body(circle(72),[(-24,0),(-13,1.4),(-5,4.6),(-1.4,9),(0,13)],ML,bottom=ML,bias=-22),             # hinged cover, domed
 body(circle(73),[(-1,13),(.6,17),(1,22),(.6,27),(-.6,31)],M,bias=-20),                            # rounded polished middle
 body(circle(73.4),[(0,31),(0,35.5),(-1.2,40.5),(-4,44.8),(-7.4,47.2)],ML,cap=ML,layer=1),           # wide rounded ring
 fl(F,I['open']+I['dial']+I['disc']+I['hands'],47.4),
 body(circle(66),[(0,47),(-1.4,48.4),(-7,49.5),(-20,50)],GL,s=1.1,layer=1,views=SIDES,bias=5),   # slightly domed glass
 turned_part(90,[(70,5.4),(76.5,5.4),(77,9),(80,12.4),(84.5,13.8),(89.5,13),(93,9.5),(94.6,4)],22,M,ML,ridges=22,rr=(77.4,93.4,13),bias=-3),
 rod(108.5,71,78.2,5.6,21,M,ML,bias=-4),rod(108.5,78,80.6,2.2,21,MD,ML,bias=-3),                 # latch of the cover
 block(270,69,74.6,22,10.5,15.5,ML,M,bias=-4)]                                                      # hinge
parts+=lugs(top+low,40,lin([(46,56.6),(57,53.4),(65,51.5),(75,50.2),(84.3,48.3),(89,45.5)]),ML,M,MD,crease=(0,len(top)-1,len(top)))
parts+=strap(76,8.5,39.5,10,'#5a3521','#3d2315','#c08a4a',F,I['band'])
if __name__=='__main__':
    a=C(74,M,1.6)+C(72,ML,1.3)+C(58,'none',.8,'#b9bec3')
    a+=P('M171.6 129H175.4V151H171.6Z',ML,1.2)+P('M171.6 136H175.4M171.6 144H175.4','none',1)          # hinge, on the right when seen from behind
    a+=C(11.5,'none',1,LIN)+C(8.6,'none',.7,LIN)+bar(100,140,9,2,SD)                                   # round emblem, drawn as a ring with a bar
    back(114,' '.join(map(str,I['band'][:1]+I['band'][3:4])),lining(39.5,76,10,'#c08a4a','#efe2c4'));s=open(HERE+'/114/back.svg').read()
    back(114,' '.join(map(str,I['lugs']+I['latch']+I['crown'])),a);t=open(HERE+'/114/back.svg').read()
    open(HERE+'/114/back.svg','w').write(s.replace('</svg>','')+re.sub(r'^<svg[^>]*>','',t));sheet(114,parts)
