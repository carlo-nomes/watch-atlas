# Big Pilot. Case 146 units = 46 mm, so 1 mm = 3.17 units. Thickness 16 mm = 51 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'031'))
from extra import *
M,ML,MD,DK='#c3c6ca','#e3e5e7','#92969c','#5c6067'
L,LD,LI='#4a2c22','#341d16','#6a5148'
F=Front('035/front.svg');R=73
side=table([(0,73.5),(18,72.5),(31,66.5),(48,59),(62,54.5),(80,51),(84,49),(87.5,44)])
top=[(0,26),(40,26)]+smooth([(44,25.8),(56,23.5),(68,18.5),(78,11),(85,2),(87.5,-3.5)])
low=[(0,2),(48,2)]+smooth([(52,1.6),(60,0),(67,-4),(72,-9),(75,-11.6)])+[(80,-11.4),(80.6,-8),(85,-7),(87.4,-5)]
parts=[body(circle(69),[(-4,-7),(0,-4),(0,2)],ML,bottom=ML),body(circle(R),[(0,2),(0,26)],M,s=1.7,bias=-1),
 body(circle(R),[(-2,26),(-1,28),(-1,36),(-2.5,40),(-5,41.5)],ML,cap=ML,layer=1,s=1.6),
 body(circle(65.5),[(0,41.5),(-1,43),(-6,44)],'#cfe3ee',s=1.1,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,[7],41.5),dial(F,(7,62),39),
 turned_part([(68,5),(76,5),(77,6),(87.5,17),(90,17),(92.5,14)],15,side=M,cap=ML,ridges=30,cap_r=.55,line=DK)]
parts+=rails(top,low,36.4,side,ML,M,MD)
curve=[(74.6,-6),(75,-2.4),(76.6,0),(80,1)]+[(80+d,1-.2*d-.0066*d*d) for d in range(4,64,4)]
half=table([(76,34),(143,31)])
b=Band(curve,half,11,L,LD,LI,F,[0,1],s_=1.7)
b.sh=[q for q in b.sh if q[2] not in(M.lower(),)]
parts+=b.parts()
if __name__=='__main__':
    o=C_(R,M,2)+C_(69.5,ML,1.4)+C_(51.5,M,1.2)
    o+=''.join(C_(3.7,DK,1,44.5*sin(D(7+45*i)),-44.5*cos(D(7+45*i))) for i in range(8))
    o+=C_(38,'none',1)+C_(27.5,MD,1.2)+C_(25.4,'none',.7,c=ML)+bar(0,0,24,3.4,ML)
    o+=arcbar(32.8,-116,16,3,DK)+arcbar(32.8,36,74,3,DK)+arcbar(32.8,88,164,3,DK)+arcbar(32.8,184,228,3,DK)
    write_back(35,[0,1,2,3,4],strap_back(75.4,half,LI,L,20,'#d8bd98',inset=5)+o+'',F)
    # the lugs come back on top of the strap ends
    sheet(35,parts)
