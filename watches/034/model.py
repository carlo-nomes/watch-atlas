# Constellation 2852. Case 148 units = 35 mm, so 1 mm = 4.23 units. Thickness 11 mm = 46 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'031'))
from extra import *
G,GL,GD,LN='#d99c62','#f0c391','#b57842','#8f5a2d'
L,LD,LI='#1f2723','#171d1a','#8a6f5a'
F=Front('034/front.svg');R=74
parts=[body(circle(68),[(-24,-3),(-22,-2),(-4,7),(-1,9),(0,11),(0,15)],G,bottom=G,lines=()),
 body(circle(R),[(-3,15),(0,16.5),(0,29),(-2.5,30.5)],G,cap=G,s=1.7),
 body(circle(71.5),[(0,30.5),(0,32.5),(-1.5,35),(-5,36)],GL,cap=GL,layer=1,s=1.4),
 body(circle(66),[(0,36),(-1,38.5),(-6,41.5),(-18,43.6),(-34,44.4)],'#d9e6ea',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,(8,9),36),dial(F,(10,49),34.4),
 turned_part([(70,6),(76,6),(76.5,10),(85,10),(88,7.4)],22,side=G,cap=GL,ridges=10,line=LN)]
top=[(43,29),(55,29)]+smooth([(57,28.8),(66,27),(76,22),(84,15),(89,8.5),(91.8,2.5)])[0:]
low=smooth([(91.6,-2),(89,-5),(85,-5.5),(81,-3),(75,4),(68,10),(60,14),(50,16)])+[(43,16)]
parts+=lugs(top+low,40.6,lambda d:table([(43,61),(58,55.5),(75,52),(86,51),(92,47)])(d),GL,G,GD,crease=(0,len(top)-1))
curve=[(80.6,-4),(81,-.5),(82.6,2),(85.5,3)]+[(85.5+d,3-.16*d-.0068*d*d) for d in range(4,60,4)]
b=Band(curve,37.8,8,L,LD,LI,F,[0,1],s_=1.6)
b.sh=[q for q in b.sh if q[2] in(None,) or q[2]==L]
parts+=b.parts()
if __name__=='__main__':
    o=''.join(f'<g transform="scale({h} {v})">'+poly([(40.6,86),(41.5,90),(45,92),(49.6,90),(51,86),(53,74),(57,58),(61,45),(54,50),(41,58)],G,1.7)+poly([(42.6,85),(48.8,85),(50.3,76),(42.6,76)],GD,.9)+'</g>' for h in(1,-1) for v in(1,-1))
    o+=C_(R,GL,2)+C_(70,G,1.2)+C_(66,GL,1.1)+C_(47,G,1.4)+C_(28,GL,1.5)+C_(25.4,G,1)+C_(23.6,GD,.8)
    o+=ticks(19,21.8,40,.7,GL)+bar(0,0,24,3.4,GL)
    # frames of the two curved lettering fields
    a=lambda r,q:(r*sin(D(q)),-r*cos(D(q)))
    P=[a(60.5,q) for q in range(-27,28,3)]+[a(53.5,q) for q in range(27,-28,-3)]
    o+=poly(P,'none',1,LN)+arcbar(57,-21,21,2.6,LN)+arcbar(57,206,154,3,LN)
    write_back(34,[2,3,4],strap_back(80.6,lambda d:37.8,LI,L,9,'#4a3a30')+o,F)
    sheet(34,parts)
