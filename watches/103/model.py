# Rolex Yacht-Master ref. 16622. Case 40 mm = 144 units, so 1 mm = 3.6 units. Thickness 12 mm = 43 units.
# The front comes from draw.py. Back and sides after dealer photos (European Watch Company no. 69621): fluted screw-down back
# with a flat brushed centre, a ring that turns with coarse teeth, a flat glass with a magnifier, shoulders beside the crown.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'031'))
from extra import *
M,ML,MD,DK='#b4b7ba','#d6d8da','#84888d','#5c6066';PT='#c8cbcc'
F=Front('103/front.svg');N=len(F.kids)-1
side=table([(0,70.6),(15,70),(27,67),(44,60),(64,50.4),(78,47.4),(83,46.7),(84.6,44.8),(85,42)])
top=[(0,19),(46,19)]+smooth([(50,18.8),(62,17),(73,13.6),(80.5,9),(84,6),(85,2.5)])
low=[(0,0),(58,0),(70,-1),(82.5,-2.6),(85,-.8)]
parts=[body(circle(58),[(-9,-7.5),(-7,-7),(-2,-5),(0,0)],ML,bottom=ML),                          # screw-down back
 body(circle(70.6),[(0,0),(0,19)],M,s=1.7,bias=-1),                                                # case middle
 body(circle(72.4),[(-1.8,19),(0,20.6),(0,26),(-1.4,27.4),(-2.8,28)],ML,layer=1,knurl=60,line=DK,s=1.5),  # turning ring with coarse teeth
 body(circle(68.1),[(0,27.6),(-12.1,31)],PT,cap=PT,layer=1,s=1.2),                                   # its sloping platinum face
 body(circle(56),[(0,31),(0,35.4),(-1.2,36.4)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5), # flat glass
 body([(20.6,-10.2),(45.6,-10.2),(45.6,10.2),(20.6,10.2)],[(0,36.4),(-.8,39)],'#cfe3ee',s=1,layer=1,views=('left','right','top','bottom'),bias=6), # magnifier
 flat(F,(7,14),29.6),flat(F,(15,N),31),
 turned_part([(68,7),(72.8,7),(73.2,12.2),(85,12.2),(86.4,10.8)],9.6,side=ML,cap=ML,ridges=24,cap_r=.72,line=DK)]
G0=[(56,-47),(65,-35.5),(74.5,-25.4),(78.6,-20.4),(79.8,-13.8),(74,-12),(60,-12)]
for v in(-1,1):parts.append(solid(clockwise([(x,v*y) for x,y in G0]),1.5,17.5,M,ML,at=(66,v*-24,9)))
parts+=rails(top,low,36.7,side,ML,M,MD)+[pin_holes(79,3,side(79)+.4,1.5)]
half=table([(55,36.7),(85,36.7),(146,33.6)])
b=Band([(55,17.6),(64,16.6),(74,13.6),(82,9),(86,6.2)]+[(86+d,6.2-.62*d-.006*d*d) for d in range(4,64,4)],half,9,M,M,None,F,[0,1],s_=1.6)
b.sh=[q for q in b.sh if not(q[1] and max(abs(x) for x,y in q[0])>38.5)]
parts+=band_parts(b,(85,115))
if __name__=='__main__':
    # back: flat case rim, fluted edge of the screw-down back, polished slope, flat brushed centre with no lettering
    o=C_(70.6,M,2)+C_(61,M,1.5)+C_(57.4,ML,1)+ticks(52.2,57,96,.9,DK)+C_(52,ML,1)+C_(41.5,'#c3c6c8',1)
    o+='<path d="'+''.join(f'M{f(-(41.5**2-q*q)**.5+2)} {q}H{f((41.5**2-q*q)**.5-2)}' for q in range(-33,34,6))+f'" fill="none" stroke="{MD}" stroke-width=".5" stroke-linecap="butt"/>'
    write_back(103,[0,1,2,3,4],o,F)
    sheet(103,parts)
