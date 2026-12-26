# Grand Seiko 44GS (4420-9000). Case 37.9 mm = 138 units, so 1 mm = 3.64 units. About 9 mm thick = 34 units with the glass.
# The front comes from draw.py. Sides after low angled dealer photos (no straight side photo), back after a dealer photo:
# screwed back with six notches, lettering around the edge and a round gold medallion in the middle.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD,MK='#b7bbbe','#d3d6d8','#8e9396','#6a6f74';S,SE,LI='#4a2f25','#33201a','#9c8f80';GO,GOL='#d2b469','#e6cf93'
F=Front('116/front.svg');w=contour(pts(F,9));N=len(F.kids)-1
# the middle of the case without the lugs: flanks, curve and the straight slab at both ends
hull=[(33.6,-69.6),(45.5,-69.6),(64.3,-25.5),(68,-12),(69,0),(68,12),(64.3,25.5),(45.5,69.6),(33.6,69.6)]
hull=resample(hull+[(-x,y) for x,y in hull[::-1]],96)
top=[(0,20.5),(48,20.5)]+smooth([(56,19.2),(64,15.8),(72,11.6),(78,8.2)])
low=[(0,3),(52,3)]+smooth([(60,2.8),(70,2.2),(78,1.6)])
parts=[body(circle(55),[(-1.5,0),(0,1.2),(0,3.2)],ML,bottom=ML,bias=-6),                         # screwed back
 body(hull,[(-8.5,3),(-1.2,19.2),(0,20.5)],M,cap=ML,s=1.5,bias=-3),                               # case side slanting sharply inwards, flat top
 body(circle(65.5),[(0,20.5),(0,23.6),(-.8,24.6),(-5.2,25.2)],ML,cap=ML,layer=1),               # wide flat polished ring
 flat(F,(12,N),25.2),
 body(circle(60.3),[(0,25.2),(0,31),(-1.2,33),(-5,34),(-14,34.4)],GL,s=1.1,layer=1,views=SIDES,bias=5), # box-shaped plastic glass
 turned_part(90,[(64,4),(67.6,4),(67.9,9.2),(68.8,10.4),(77.8,10.4),(78.8,9.2)],12.4,M,ML,ridges=22,rr=(68.8,77.8,10.4),ring=.6),
 holes(71.5,6.6,w(71.5)+.4,r=1.4,c='#55595e')]+plank2(top,low,33.9,w,w,ML,M,MD)
# the flat brushed face between the lugs ends in a straight edge; the polished lug facets lie outside it
def brushed(v):
    t=table(top);ys=[50+4*i for i in range(8)]
    return lambda h:Part([],(h*40,v*66,17),TURN,lambda V:path(pd([V.pr(h*33.9,v*y,t(y)) for y in ys]+[V.pr(h*37.9,v*y,t(y)) for y in ys[::-1]]),M,.9),bias=20)
parts+=[brushed(v)(h) for v in(-1,1) for h in(-1,1)]
curve=smooth([(69.6,3),(70.4,8),(74,9.8),(81,8),(90,2),(100,-7),(112,-18.5),(126,-33.5),(142,-55)])
parts+=Band(curve,33.2,4.4,S,SE,LI,F,(0,5)).parts()
if __name__=='__main__':
    T=lambda x,y,t,r=0,sz=4.6:f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{sz}" font-weight="bold" letter-spacing=".5" text-anchor="middle" fill="#6f7478"'+(f' transform="rotate({r} {x} {y})"' if r else '')+f'>{t}</text>'
    a=strap_back(69.6,lambda d:33.2,LI,S,9)
    for v in(-1,1):a+=f'<path d="M-29.6 {v*82}V{v*146}M29.6 {v*82}V{v*146}" fill="none" stroke="#7d7164" stroke-width="1" stroke-dasharray="3.2 2" stroke-linecap="butt"/>'
    # screwed back: sloping polished edge with six square notches, flat brushed centre with lettering on four sides of the medallion
    b=C_(58.5,M,1.4)+C_(55,ML,1.7)
    for i in range(6):b+=f'<g transform="rotate({10+60*i})"><rect x="-2.6" y="-54.2" width="5.2" height="6.4" fill="{MD}" stroke="{INK}" stroke-width="1"/></g>'
    b+=C_(45.5,'#c6c9cb',1.2)
    b+=T(0,-32.5,'4420-9000')+T(34,1.6,'WATER PROOF',90,4.2)+T(-34,1.6,'STAINLESS STEEL',-90,4.2)+bar(0,35.5,30,3,MD)
    # round gold medallion: plain, with two bars where the names stand
    b+=C_(25.5,GO,1.4)+C_(23.2,GOL,.7,c='#9c8140')+bar(0,-6.5,25,4,'#b3954e')+bar(0,6.5,13,6.4,'#b3954e')
    write_back(116,[6,7,8,9],b,F,before=a);sheet(116,parts)
