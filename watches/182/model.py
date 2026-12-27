# All numbers are in spec.yaml, except three things the builder has no part for: the dial that lies deep inside the ring,
# the sloping top of the case, from the straight wall up to the collar under the ring, and the groups of fine teeth on the side of the ring.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H_,'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi,hypot,atan2,radians
parts=make(__file__)
import yaml,zlib;HERE_=os.path.dirname(os.path.abspath(__file__))
c_=yaml.safe_load(open(HERE_+'/spec.yaml'))['case'];side_=plin([tuple(p) for p in c_['sides']]);wall_=plin([tuple(p) for p in c_['top']])
c_h=yaml.safe_load(open(HERE_+'/spec.yaml'))['heights']
COLLAR=60.5
def rim(d):return (side_(abs(d)),d,wall_(abs(d)))                       # upper edge of the wall
def collar(d):                                                          # the point of the collar straight above it (photo 4: 40 in the middle, 36 near the ends)
    x,y,_=rim(d);k=COLLAR/hypot(x,y);return (x*k,y*k,40-4*(abs(d)/77)**2)
D_=[-77+154*i/44 for i in range(45)]
for h in(1,-1):
    F_=[]
    for a,b in zip(D_,D_[1:]):
        q=[rim(a),rim(b),collar(b),collar(a)];q=[(h*x,y,z) for x,y,z in q];F_.append(q if normal(q)[2]>0 else q[::-1])
    parts.append(Part([(F_,'#a9a8a5',1.4)],(h*40,0,33),TURN+('top','bottom'),bias=2))
    parts.append(Part([(F_,'#a9a8a5',1.4)],(h*40,0,33),('left','right'),bias=400))
def teeth_(V):
    o=''
    for i in range(30):
        for t,w in [(i*12+s,.7) for s in(3.4,5.1,6.9,8.6)]+[(i*12+s,1) for s in(1.6,10.4)]:
            a=radians(t);n=(sin(a),-cos(a),0)
            if dot(n,V.v)>.3:o+=path(pd([V.pr(65.6*n[0],65.6*n[1],48.4),V.pr(65.6*n[0],65.6*n[1],51.2)],False),s=w)
    return o
parts.append(free(teeth_,(0,0,300),('left','right','top','bottom'),bias=40))
t_=free(teeth_,(0,0,51),TURN,bias=200);t_.layer=1;parts.append(t_)      # turned views: over the wall of the ring, under its flat top
# Turned views: the dial lies 15 units below the top of the ring, so the opening of the ring cuts it off and the inner wall shows at the far side.
OPEN_=49.7
dial_=next(p for p in parts if p.views==('turned30','turned50') and p.at[2]==c_h['dial'] and p.layer==2)
def sunk(V,draw=dial_.extra):
    hole=pd([V.pr(OPEN_*sin(2*pi*i/90),-OPEN_*cos(2*pi*i/90),c_h['ring']['face']) for i in range(90)]);k='o182'+format(zlib.crc32(hole.encode()),'x')
    return f'<clipPath id="{k}"><path d="{hole}"/></clipPath>'+path(hole,'#b4532f',0)+f'<g clip-path="url(#{k})">{draw(V)}</g>'+path(hole,s=1)
dial_.extra=sunk
if __name__=='__main__':finish(__file__,parts)
