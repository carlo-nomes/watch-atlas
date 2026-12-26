# Zenith El Primero A386. Case 38 mm = 138 units, so 1 mm = 3.63 units. 12.8 mm thick with the domed glass = 46.5 units.
# The front comes from draw.py. Side and back after straight dealer photos: plain screwed back with a many-sided raised centre.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#b9bdc0','#dcdfe1','#8f9498'
F=Front('121/front.svg');w=contour(pts(F,25));N=len(F.kids)-1
top=[(0,32),(40,32)]+smooth([(50,31),(62,27.6),(72,24.2),(82,20.5)])
low=[(0,9.5),(55,9.5)]+smooth([(66,9.3),(82,8.8)])
parts=[body(circle(64),[(-10,0),(-8.5,1.4),(-1,3.4),(0,9.5)],ML,bottom=ML,bias=-6),            # screwed back
 body(circle(69),[(0,9.5),(0,32)],ML,s=1.5,bias=-3),                                          # polished case side
 body(circle(69),[(0,31.5),(0,33),(-1.8,34.2),(-5.4,34.6)],ML,cap=ML,layer=1),                # narrow polished ring
 flat(F,(28,N),34.6),
 body(circle(63.6),[(0,34.6),(-.3,41),(-1.6,44.4),(-5.5,46.2),(-20,46.5)],GL,s=1.1,layer=1,views=SIDES,bias=5), # tall plastic glass with a nearly flat top
 turned_part(90,[(68,4.4),(72,4.4),(72.2,10.4),(73,11.4),(81.4,11.4),(82.4,10.2)],20.5,M,ML,ridges=28,rr=(73,81.4,11.4),ring=.7)]
for a in(67,113):parts+=[rod(a,67,74.5,3.5,20.5,MD,MD),rod(a,74,85.6,6.7,20.5,ML,ML,cap_ring=.8)]   # pump pushers at 2 and 4
parts+=plank2(top,low,35.3,w,w,M,ML,MD)
curve=[(68,27.5),(82,21),(90,18),(100,13.5),(112,6),(124,-3.5),(140,-19)]
B=lambda p:Band(curve,lambda y:34.7 if y<82.5 else 32.8,9,'#ffffff',M,None,F,p,close=False)
parts+=[B((0,8)).parts()[0],B((9,17)).parts()[1]]
if __name__=='__main__':
    from math import sin,cos,pi
    ngon=lambda r,n=12:[(r*sin(2*pi*(i+.5)/n),-r*cos(2*pi*(i+.5)/n)) for i in range(n)]
    b=C_(66.5,M,1.5)+C_(63.5,ML,1.2)+C_(58.5,'#cfd2d4',.8,c='#7d8286')
    b+=poly(ngon(55.5),'#e7e9ea',1.2)+poly(ngon(47.5),'#c3c6c8',.9,c='#7d8286')
    for v in(-1,1):                                                                     # cut-outs for the spring bar at the corners of the end link
        for h in(-1,1):b+=f'<rect x="{f(h*31.2-2.2)}" y="{f(v*76.5-1.6)}" width="4.4" height="3.2" rx=".8" fill="#4a4d51" stroke="{INK}" stroke-width=".8"/>'
    write_back(121,list(range(0,26)),b,F);sheet(121,parts)
