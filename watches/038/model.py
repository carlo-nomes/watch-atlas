# Sea-Dweller 16600. Case 148 units = 40 mm, so 1 mm = 3.7 units. Thickness 14.5 mm = 54 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'031'))
from extra import *
M,ML,MD,DK='#b4b7ba','#d6d8da','#84888d','#5c6066'
F=Front('038/front.svg')
side=table([(0,74),(15,73.4),(28,70),(47,62),(64,55.5),(80,51.5),(87,50),(90,48.5),(91,46)])
top=[(0,22),(48,22)]+smooth([(52,21.8),(64,20),(76,16.5),(86,11.5),(89.6,8.5),(91,4)])
low=[(0,0),(60,0),(72,-1),(88,-3),(90.6,-1)]
parts=[body(circle(63),[(-6,-11),(-4,-10.4),(-1,-7),(0,0)],ML,bottom=ML),body(circle(73.4),[(0,0),(0,22)],M,s=1.7,bias=-1),
 body(circle(72),[(-2,22),(0,24),(0,31.5),(-3,33.5),(-5,34.5)],ML,cap=ML,layer=1,knurl=60,line=DK,s=1.5),
 body(circle(54.7),[(0,34.5),(0,41),(-1.5,42.4)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,[8],33.6),flat(F,(9,18),34.6),flat(F,(19,48),34.6),
 turned_part([(70,8),(75,8),(75.5,11.4),(90.5,11.4),(92,10)],11,side=ML,cap=ML,ridges=24,cap_r=.74,line=DK),
 rod(270,68,75.4,4.6,10.5,MD,MD,cap_ring=.72)]
G0=[(60,-39),(76,-23),(80.5,-18),(82,-15),(76,-13),(66,-13)]
for v in(-1,1):parts.append(solid(clockwise([(x,v*y) for x,y in G0]),1.5,20,M,ML,at=(66,v*-20,10)))
parts+=rails(top,low,37,side,ML,M,MD)+[pin_holes(84,3.4,50.6,1.6)]
half=table([(56,37),(91,37),(143,33.4)])
b=Band([(58,20.5),(66,19.5),(76,16.8),(86,12),(91,8.6)]+[(91+d,8.6-.62*d-.006*d*d) for d in range(4,56,4)],half,10,M,M,None,F,[0,1],s_=1.6)
b.sh=[q for q in b.sh if not(q[1] and max(abs(x) for x,y in q[0])>38.5)]
parts+=band_parts(b,(91,106,130))
if __name__=='__main__':
    o=C_(74,M,2) if 0 else ''
    o+=C_(66.5,M,1.7)+C_(62,ML,1.1)+C_(49,'#c9ccce',1.4)+ticks(45.6,48.6,120,.8,DK)+C_(45,ML,1)+C_(32.5,'#6fd08f',1.2)
    o+='<clipPath id="c38"><circle r="32"/></clipPath><g clip-path="url(#c38)">'+el('path','#a9e8c1',0,d='M-34 -34H34V-14Q18 -2 4 -12Q-10 -20 -34 -6Z')+el('path','#a9e8c1',0,d='M-2 40Q6 16 34 20V40Z')+'</g>'+C_(32.5,'none',1.2)
    o+=bar(0,-10,14,3,'#b38c3a')+bar(0,10,34,9,'#dfe2e4')
    o+=arcbar(39,-16,28,5.2,'#33363b')+arcbar(39,52,104,5.2,'#33363b')+arcbar(39,-66,-104,3.2,'#33363b')+arcbar(39,-112,-206,3.2,'#33363b')+''.join(arcbar(39,a,a+5,3.4,DK) for a in(-44,124))
    K=''
    write_back(38,[0,1,2,3,4,5,6,7],C_(72.5,M,2)+o,F)
    sheet(38,parts)
