# Citizen Parawater, 1959. Case taken as about 34 mm = 138 units. Thickness is not published: about 10 mm = 40 units with the domed glass, an estimate.
# The front comes from draw.py. Sides after the cutaway drawing in the 1959 dealer announcement: slim case, wide sloping glass rim, domed glass,
# lugs that bend down sharply. No photo of the back was found: a plain steel back is drawn as an estimate.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD,MK='#b9bdc0','#d6d9db','#8f9497','#666b70'
F=Front('117/front.svg');w=contour(pts(F,9));N=len(F.kids)-1
top=[(0,17),(46,17)]+smooth([(54,16.6),(63,14),(72,9.2),(80,3.6),(87.6,-2.6)])
low=[(0,3.5),(50,3.5)]+smooth([(58,2.8),(68,-.4),(78,-4.6),(87.4,-8.6)])
parts=[body(circle(61),[(-2,0),(0,1.6),(0,4)],ML,bottom=ML,bias=-6),                              # plain back
 body(circle(66.5),[(0,3.5),(0,17)],M,s=1.5,bias=-3),                                             # slim upright case side
 body(circle(69),[(-1.5,16),(0,17.5),(0,19.5),(-6.5,24.6),(-12.4,27.2)],ML,cap=ML,layer=1),      # wide sloping glass rim
 flat(F,(11,N),27.2),
 body(circle(56.6),[(0,27.2),(-.8,32),(-4.5,36.4),(-13,39),(-30,40)],GL,s=1.1,layer=1,views=SIDES,bias=5), # domed plastic glass
 turned_part(90,[(65,3.4),(70,3.4),(70.3,9),(71.2,10),(78,10),(81,8.4),(82.6,4.6)],11,M,ML,ridges=22,rr=(71.2,78,10),ring=.45),
 holes(81.5,-1.2,w(81.5)+.4,r=1.4,c='#55595e')]+plank2(top,low,36.5,w,w,ML,M,MD)
curve=smooth([(73.6,10.8),(76.4,9.2),(79,7.6),(86.5,2.6),(98,-6.4),(110,-17),(120,-27),(128,-36),(142,-55)])
parts+=Bracelet(curve,35.2,8.4,M,M,None,F,(0,5),joints=(82.4,98,113.6)).parts()
if __name__=='__main__':
    a=''
    for v in(-1,1):
        a+=poly([(-35.2,v*73.6),(35.2,v*73.6),(35.2,v*146),(-35.2,v*146)],MD,2)
        a+=f'<path d="'+''.join(f'M-35.2 {v*y:g}H35.2' for y in (82.4,98,113.6,129.2))+f'M-16.2 {v*82.4}V{v*146}M16.2 {v*82.4}V{v*146}" fill="none" stroke="{INK}" stroke-width="1.1"/>'
    # plain steel back with a thin seam: an estimate, no photo of the back was found
    b=C_(66.5,M,1.4)+C_(61,ML,1.7)+C_(57.5,'none',.8,c=MD)
    write_back(117,[6,7,8,9],b,F,before=a);sheet(117,parts)
