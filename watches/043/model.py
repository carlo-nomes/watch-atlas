# IWC Mark XV on bracelet. Case radius 72 units = 19 mm, so 1 mm = 3.79 units. Thickness 10.5 mm = 40 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'041'))
from more import *
M,ML,MD='#b9bbba','#dcdedd','#92969a'
F=Front('043/front.svg');R=72
out=lerp([(26,66.4),(35,62.6),(45,57.6),(55,53),(65,49),(75,45.2),(84,42.4),(88,41.2)])
parts=[
 body(circle(R),[(-17,0),(-9,1.2),(-5,4.6)],ML,bottom=M),            # polished, sloped caseback
 body(circle(R),[(-1.5,4.6),(0,6),(0,24)],M),                        # brushed case side
 body(circle(R),[(-1.2,24),(-1.2,26),(-.2,28),(-.6,31),(-2.6,34),(-7.2,36.2)],ML,cap=ML,lines=(26,),layer=1), # polished rounded ring
 body(circle(64),[(0,36.2),(-1.5,38.3),(-7,39.4),(-20,40)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 art(F,(67,105),34.2,circle(64.8),36.2,'#8a8d8d'),
 rod(90,70,85.5,10.5,14.5,M,ML,ridges=24,cap_ring=.72),
]
top=[(26,24)]+smooth([(45,24),(56,22.6),(66,19),(76,12.5),(84,5.5),(88,0)]);low=smooth([(87.6,-6),(84,-7),(77,-4),(68,.5),(58,3.8),(48,5.4)])+[(26,6)]
parts+=lugs(top+low,33.5,out,M,M,MD,crease=(0,len(top)-1,len(top)))
for h in(-1,1):
    for v in(-1,1):parts.append(hide([(h*66.6,v*26,6.9),(h*66.6,v*26,23.1)],M,2.4,(h*50,v*60,8),(h,0,0)))
curve=smooth([(58,21),(72,20.6),(80,17.6),(88,12.6),(100,3.4),(112,-7.5),(124,-20),(136,-34)])
B=Band(curve,lerp([(50,33),(124,30.5)]),9.5,M,M,None,F,(0,53))
parts=B.parts()+joints(B,[87.5,101,114.5])+parts
if __name__=='__main__':sheet(43,parts)
