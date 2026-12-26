# Seiko 5. Case 150 units = 37 mm, so 1 mm = 4.05 units. Thickness 11.5 mm = 46 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'031'))
from extra import *
M,ML,MD,DK='#a9adb1','#cfd2d5','#7e8388','#5b6066'
L,LD,LI='#2147a6','#183889','#c9b79c'
F=Front('036/front.svg');P=F.shapes([3])[0][0];side=contour(P)
top=[(0,25),(38,25)]+smooth([(42,24.6),(56,20.5),(70,13.5),(78,7.5),(80.8,3)])
low=[(0,3),(56,3)]+smooth([(60,2),(68,-2),(75,-5),(80.4,-5.5)])
mid=[p for p in resample(P,240) if abs(p[1])<56]
parts=[body(mid,[(0,3),(0,25)],M,s=1.7,views=('top','bottom'),bias=-2),body(circle(63),[(-4,-6),(-1,-4.5),(0,-1),(0,3)],ML,bottom=ML),body(circle(66),[(0,3),(0,25)],M,s=1.7,bias=-1,views=('left','right','turned30','turned50')),
 body(circle(67.5),[(-1,24),(0,25),(0,31),(-1.5,33.5),(-3.5,34.5)],ML,cap=ML,layer=1,s=1.5),
 body(circle(62.5),[(0,34.5),(-1,37),(-7,39),(-20,40)],'#cfe3ee',s=1.1,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,[7],34.5),dial(F,(8,59),32.5)]
parts+=rails(top,low,38.5,side,ML,M,MD)
ca=113
cr=turned_part([(69,6),(76,6),(76.6,8.3),(81.5,8.3),(82.3,7.4)],12,side=ML,cap=ML,ridges=26,angle=ca,line=DK);parts.append(cr)
curve=[(67.6,1),(68,5),(69.6,7.2),(73,8)]+[(73+d,8-.2*d-.0066*d*d) for d in range(4,72,4)]
half=table([(68,36),(143,34.8)])
b=Band(curve,half,8,L,LD,LI,F,[0,1],s_=1.6);parts+=b.parts()
if __name__=='__main__':
    o=''.join(f'<g transform="scale({h} {v})">'+poly([(39.6,64),(39.6,79.6),(47.4,79.6),(52,66)],MD,.9)+'</g>' for h in(1,-1) for v in(1,-1))
    o+=C_(65.5,ML,1.7)+C_(61.5,M,1.4)+C_(57,ML,1)
    for i in range(6): # six square notches in the edge of the screwed back
        o+=f'<g transform="rotate({3+60*i})">'+poly([(-4,-62.4),(4,-62.4),(4,-53.6),(-4,-53.6)],DK,1.2)+'</g>'
    o+=bar(0,-38,23,4,DK)+bar(0,29,26,3,DK)+arcbar(39,214,146,2.6,DK)+arcbar(47,238,170,2.6,DK)+arcbar(47,162,122,2.6,DK)+''.join(f'<path d="M{x} -28V20" stroke="#bcc0c4" stroke-width=".7"/>' for x in range(-30,31,10))
    write_back(36,[0,1],strap_back(67.6,half,LI,L,8,'#7d6a4e')+'<g transform="scale(-1 1)">'+F.xml([2,3])+'</g>'+o,F)
    sheet(36,parts)
