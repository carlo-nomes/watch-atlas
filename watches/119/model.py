# Tudor Black Bay Fifty-Eight (M79030N-0001). Ring 39 mm = 146 units, so 1 mm = 3.74 units. 11.9 mm thick = 44.5 units.
# The front comes from draw.py. Side heights after two dealer photos from the side and two angled press photos; back after a dealer photo.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,os.path.join(os.path.dirname(H),'091')]
from common import *
import draw as dr
M,ML,MD,MK='#b7bbbe','#d6d9db','#8e9396','#666b70';BK='#1c1d20'
def fl(F,ids,z,o=0):
    p=flat(F,ids,z);p.bias=300+100*o;return p
def glass_(R,prof,fill='#d9e6ec'):
    def fn(V):
        P_=[Polygon([V.pr(x,y,z) for x,y in circle(R+d,72)]) for d,z in prof];U=P_[0]
        for a,b in zip(P_,P_[1:]):U=unary_union([U,a.union(b).convex_hull])
        return geom(U,fill,1.1)
    p=free(fn,(0,0,prof[-1][1]),TURN,120);p.layer=1;return p
F=Front('119/front.svg');N=len(F.kids)-1
out=table([(0,73.9)]+[(y,x) for x,y in dr.FLANK[:0:-1]])
top=lin([(0,25.5),(35,25.5),(56,23.6),(74,17.6),(89.2,8.4)]);bot=lin([(0,6),(30,6),(50,4.4),(70,.6),(89.2,-4)])
half=lambda y:37.5 if abs(y)<86.5 else 35.6 if abs(y)<112.5 else 33.3
parts=[body(circle(62),[(-9,0),(-3,1.2),(0,3.4),(0,7)],ML,bottom=ML,bias=-22),                 # closed steel back
 body(circle(71),[(0,6),(0,25.5)],MD,bias=-20),
 flank(1,89.2,37.5,out,top,bot,ML,M,MD,None),flank(-1,89.2,37.5,out,top,bot,ML,M,MD,None),
 body(circle(73.6),[(-1.4,25),(0,26.4),(0,33),(-1.8,35)],ML,cap=BK,knurl=120,layer=1),          # turning ring with a finely toothed edge
 fl(F,(13,27),35),fl(F,(28,N),34.6,1),
 body(circle(59.4),[(0,35),(-.3,39),(-2,42),(-8,44),(-20,44.5)],GL,s=1.2,layer=1,views=SIDES,bias=5),glass_(59.2,[(0,35),(-.3,39),(-2,42),(-7,43.8)]),
 turned_part(90,[(70,6.3),(74.4,6.3),(74.4,12.7),(85.9,12.7),(86.9,11.7)],16,M,ML,ridges=26,rr=(74.4,85.9,12.7),bias=-3,ring=.74)]
curve=smooth([(57,21.5),(66,19),(76,15),(86,10),(96,4),(106,-3.5),(116,-13),(128,-27)])
B=Bracelet(curve,half,9.5,M,MD,None,F,(0,7),joints=(86.5,112.5))
parts+=B.parts()
def rivets(V):
    """the round rivet heads on the edge of the outer links"""
    h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
    if not h:return ''
    o=''
    for v in(-1,1):
        for y in(91.8,107.2,117.8):
            dz=(B.z(y+1)-B.z(y-1))/2;c=(h*half(y),v*y-4.2*dz/(1+dz*dz)**.5*0,B.z(y)-4.6)
            o+=path(pd([V.pr(c[0],c[1]+1.9*cos(i*pi/8),c[2]+1.9*sin(i*pi/8)) for i in range(16)]),ML,.9)
    return o
parts.append(free(rivets,(0,0,300),('left','right')+TURN,bias=300))
if __name__=='__main__':
    b=''
    for v in(-1,1):b+=poly([(-37.5,v*56),(37.5,v*56),(37.5,v*86.5),(-37.5,v*86.5)],MD,1.4)   # underside of the end links
    b+=C_(71,M,1.4)+C_(64.5,ML,1.3)+C_(57.4,MD,1.1)+ticks(52.4,57.4,96,.9,INK)+C_(52.2,M,1.1)+C_(44.6,'#c3c7ca',.8)
    # engraved ring between the teeth and the middle, twice round: a bar for the maker name, then GENEVE, then CALIBRE MANUFACTURE, tops outwards
    G='#565b60'
    def word(t,a0,a1):
        n=len(t);return ''.join(f'<text x="0" y="-46.6" font-family="Georgia,\'Times New Roman\',serif" font-size="5" font-weight="bold" text-anchor="middle" fill="{G}" transform="rotate({f(a0+(a1-a0)*(i+.5)/n)})">{c}</text>' for i,c in enumerate(t))
    for q in(0,180):b+=arcbar(48.3,48+q,73+q,2.6,G)+word('GENEVE',78+q,107+q)+word('CALIBRE',119+q,156+q)+word('MANUFACTURE',163+q,222+q)
    write_back(119,[0,1,2,3,4,5,6,7,8,10],b,F);sheet(119,parts)
