# Vostok Amphibia, barrel case. 144 units = 41 mm, so 1 mm = 3.51 units. Thickness 15 mm = 52.5 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#c4cad0','#dbe0e4','#99a1a9';S,SE='#b3b9be','#7a8188'
F=Front('097/front.svg');O=resample(pts(F,9),120);R_=pts(F,11)
R_=clockwise([p for i,p in enumerate(R_) if i==0 or hypot(p[0]-R_[i-1][0],p[1]-R_[i-1][1])>.3]);
if hypot(R_[0][0]-R_[-1][0],R_[0][1]-R_[-1][1])<.3:R_=R_[:-1]
def notch(V): # corners of the grip cut-outs in the edge of the ring
    o='';m=len(R_);P=Polygon(R_)
    for i,(x,y) in enumerate(R_):
        a,b=R_[i-1],R_[(i+1)%m];d1=(x-a[0],y-a[1]);d2=(b[0]-x,b[1]-y);t=d1[0]*d2[1]-d1[1]*d2[0]
        if abs(t)>.45*hypot(*d1)*hypot(*d2) and (x*V.v[0]+y*V.v[1])>.18*hypot(x,y):o+=path(pd([V.pr(x,y,32.6),V.pr(x,y,39.4)],False),s=1)
    return o
c97=turned_part(90,[(68,7),(73,7),(73.2,12),(74.4,13),(86,13),(87,12)],15,M,ML,ridges=24,rr=(74.4,86,13),ring=.8,bias=10)
parts=[body(circle(61),[(-3,0),(0,1.4),(0,8)],ML,bottom=ML,bias=-30),
 body(O,[(-13,5),(-6,6),(-1.4,8.5),(0,12),(0,27),(-1.6,29.6),(-7,32)],M,cap=M,bias=-4),
 solid([(R_,32),(R_,39.5),([(x*.985,y*.985) for x,y in R_],40.5)],MD,ML,1.7,layer=1,at=(0,0,10),extra=notch),
 flat(F,(12,23),40.5),
 body(circle(51.5),[(0,40.3),(0,42),(-1.5,43)],MD,cap=ML,s=1.3,layer=1,bias=2),lift(flat(F,[24]+list(range(25,len(F.kids))),42.5),5),
 body(circle(49),[(0,43),(-1,47),(-5,50),(-16,52),(-30,52.5)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(48.8,[(0,43),(-1,46.6),(-3,48.4)]),
 c97]
curve=smooth([(70,14.5),(78,13.6),(84,11.4),(92,6.8),(102,-1),(112,-10.4),(119,-17.8),(126,-26),(142,-47)])
bb=Band(curve,36,7,S,SE,None,F,(0,5)).parts()
for p in bb:p.bias=-24
parts+=bb
if __name__=='__main__':
    a=''
    b=C_(0,'none',0)
    for v in(-1,1):
        a+=poly([(-36,v*64),(36,v*64),(36,v*146),(-36,v*146)],S,2)+'<path d="'+''.join(f'M{x} {v*y+1.4:.1f}l2.4 -2.8' for i,y in enumerate(range(68,146,6)) for x in (range(-34,34,8) if i%2 else range(-30,34,8)))+f'" stroke="{SE}" stroke-width="1.4" fill="none"/>'
        # notch for the strap in the lower side of the case
        b+=poly([(-37.5,v*64),(37.5,v*64),(37.5,v*77),(-37.5,v*77)],MD,0)+poly([(-36,v*66),(36,v*66),(36,v*90),(-36,v*90)],S,0)+'<path d="'+''.join(f'M{x} {v*y+1.4:.1f}l2.4 -2.8' for i,y in enumerate(range(68,90,6)) for x in (range(-34,34,8) if i%2 else range(-30,34,8)))+f'" stroke="{SE}" stroke-width="1.4" fill="none"/>'
        b+=f'<path d="M-37.5 {v*76.4}V{v*62}M37.5 {v*76.4}V{v*62}" stroke="{INK}" stroke-width="2" fill="none"/>'
    b+=''.join(f'<path d="M{x} {v*62}V{v*146}" stroke="{INK}" stroke-width="2"/>' for x in(-36.4,36.4) for v in(-1,1))+C_(67.5,M,1.8)+C_(61,ML,1.6)
    for v in(-1,1):b+=f'<rect x="-3" y="{v*64.2-3.6:.1f}" width="6" height="7.2" fill="{MD}" stroke="{INK}" stroke-width="1.1"/>'
    for i in range(6):b+=f'<g transform="rotate({-20+60*i})"><rect x="-3.4" y="-61" width="6.8" height="6" fill="{MD}" stroke="{INK}" stroke-width="1.2"/></g>'
    b+=C_(55,ML,1.2)+C_(43.5,'#b3bac1',1.3)+''.join(f'<path d="M{x} {-f_}V{f_}" stroke="#a3abb2" stroke-width=".8"/>' for x,f_ in((-32,28),(-24,35),(-16,39),(-8,42),(0,43),(8,42),(16,39),(24,35),(32,28)))
    b+=f'<rect x="-43.2" y="-9" width="86.4" height="18" fill="{MD}" stroke="{INK}" stroke-width="1.1"/>'+bar(0,0,68,6.4,ML)+bar(0,-17,54,3.6,ML)+arcbar(36.5,-66,66,4,ML)+arcbar(36,216,144,4,ML)
    write_back(97,[6,7,8,9],b,F,before=a);sheet(97,parts)
