# Accutron Spaceview 770T, cushion case. Case 148 units = 38 mm, so 1 mm = 3.9 units. Thickness about 13 mm = 50 units (estimate).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'031'))
from extra import *
M,ML,MD,DK='#a9abb0','#c9cbcf','#7d8087','#585b62'
F=Front('032/front.svg');O=F.outline(2,140)
half=table([(76,34.5),(93,35),(140,32.5)])
b=Band([(76,19.4),(80,19.4),(84,19.2)]+[(84+d,19.2-.2*d-.0088*d*d) for d in range(4,64,4)],half,10,M,M,None,F,[0,1],s_=1.6)
b.sh=[(p,c,fl,st,w) for p,c,fl,st,w in b.sh]
def endbar(V): # polished bar where the bracelet enters the case
    # the cut in the case end where the first link sits, then the bar at its inner edge
    return ''.join(poly([V.pr(-35.5,v*76,33.5),V.pr(35.5,v*76,33.5),V.pr(35.5,v*85.4,31),V.pr(-35.5,v*85.4,31)],MD,1.1)+poly([V.pr(-34,v*73.5,33.5),V.pr(34,v*73.5,33.5),V.pr(34,v*78.5,33.5),V.pr(-34,v*78.5,33.5)],ML,1.1) for v in(-1,1)) if V.v[2]>.01 else ''
parts=[body(circle(60),[(-9,-7),(-5,-6),(0,-1),(0,2)],MD,bottom=M),
 body(O,[(-3,0),(0,3),(0,26)],M,s=1.7),
 body(O,[(0,26),(-1.5,29),(-3,31.5),(-5.5,33.5)],ML,cap=M,s=1.4,at=(0,0,27)),
 body(circle(64.5),[(0,33.5),(-1,37)],ML,cap=ML,layer=1,s=1.3),
 body(circle(61),[(0,37),(-1.5,41),(-6,43),(-16,44)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,(7,20),36.6),free(endbar,(0,0,28),('turned30','turned50'),bias=2)]
parts+=band_parts(b,(93,117))
if __name__=='__main__':
    o=C_(61,MD,1.6)+C_(57.5,M,1.2)+C_(52,ML,1.1)
    # battery hatch with its wide slot, and the folding ring that sets the time (seen from behind)
    o+=C_(19.5,M,1.5,15,16)+C_(17,ML,1,15,16)+poly([(1.5,27.4),(4.6,30.5),(29,5.5),(25.9,2.4)],DK,1.1)
    o+=C_(17,MD,1.4,-20,-13)+C_(12.6,ML,1.3,-20,-13)+path('M-36.8 -11H-31.6M-3.2 -15H-8.4',s=1.6)+C_(9,'none',.8,-20,-13,DK)
    o+=arcbar(46,-24,24,3.6,DK)+arcbar(46,204,156,3.2,DK)
    w=''.join(f'<g transform="scale(1 {v})">'+poly([(-34.5,75),(34.5,75),(35,93),(-35,93)],MD,1.4)+path('M-28 82H28',s=4.6)+path('M-28 82H28',s=2.4,c=ML)+'</g>' for v in(1,-1))
    write_back(32,[0,1,2],w+o,F)
    sheet(32,parts)
