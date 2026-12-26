# Hamilton Khaki Navy Frogman Auto 42 mm (H77605135). Ring 42 mm = 137.5 units, so 1 mm = 3.27 units. 12.5 mm thick = 41 units.
# The front comes from draw.py. Back after the maker's press photo of the steel back; heights of the side after two angled press photos.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,os.path.join(os.path.dirname(H),'091')]
from common import *
import draw as dr
M,ML,MD,MK='#b7bbbe','#d6d9db','#8e9396','#666b70';BK='#1d1e21'
F=Front('118/front.svg');w=contour(dr.plain());N=len(F.kids)-1
top=[(0,27),(52,27)]+smooth([(60,25.4),(68,21.5),(76,15.5),(83.5,8.5)])
low=[(0,5),(50,5)]+smooth([(60,4),(70,1.5),(83.5,-2.5)])
blk=[(50,-57),(53,-56.2),(64.5,-55.4),(80,-31),(80,-25.2),(71.5,-22.5),(62,-20)]          # block at 2 that carries the arm
wing=[(62,2),(70.6,5),(75,19),(78.2,20.6),(61.6,44),(52,44)]                              # pointed guard under the crown
plate=[(58.6,-52),(70.9,-51.6),(86.2,-28.3),(85.9,-26.7),(76.5,-26.6),(66.9,-41.1),(61.8,-41.1)]
arm=[(70.2,-22.4),(71.4,-24.6),(86,-24.6),(87.3,-23),(87.3,-15.8),(71.4,-15.8),(70.2,-18)]
ring=resample([(x-100,y-140) for x,y in [dr.P(70.2 if abs((a/2)%60-30)<13.5 else 68.9,a/2) for a in range(720)]],240)
parts=[body(circle(59),[(-3,0),(0,1.6),(0,6)],ML,bottom=ML,bias=-6),                      # screwed steel back
 body(circle(dr.RC),[(0,5),(0,27)],M,s=1.5,bias=-3),                                      # round middle of the case
 solid([(blk,8),(blk,27)],M,ML,bias=-2),solid([(wing,6),(wing,25)],M,ML,bias=-2),
 solid([(plate,22),(plate,30)],M,ML,bias=2),solid([(arm,21),(arm,29)],M,ML,bias=3),
 body(ring,[(0,26.5),(0,34)],ML,cap=BK,layer=1),                                          # steel edge of the turning ring with its six grips
 body(circle(67.8),[(0,34),(-.8,35.6),(-13.8,37.6)],BK,cap=BK,s=1.1,layer=1),             # sloping black insert
 flat(F,(11,N),37.6),
 body(circle(53),[(0,37.6),(-.4,40),(-2.4,41)],GL,s=1.1,layer=1,views=SIDES,bias=5),       # flat sapphire glass, a little proud
 turned_part(90,[(69,10.3),(72.3,10.3),(72.3,16.1),(82.4,16.1),(82.4,17.2),(87.2,17.2),(87.2,15.6),(90.4,15.6),(93.9,11.4)],17.2,M,ML,at_xy=(0,2.2),n=16,bias=4,ring=.5)]
parts+=plank2(top,low,32.8,w,w,ML,M,MD)
curve=smooth([(60,24),(70,20.5),(80,14),(90,6.5),(100,-2),(110,-12),(124,-28)])
parts+=Bracelet(curve,32.6,10,M,MD,None,F,(0,5),joints=(84.5,101.5,118.5)).parts()
if __name__=='__main__':
    G='#70757a'
    b=''
    for v in(-1,1):b+=poly([(-32.6,v*58),(32.6,v*58),(32.6,v*83.5),(-32.6,v*83.5)],MD,1.4)   # underside of the end links
    b+=C_(64,M,1.3)+C_(59,ML,1.7)
    for i in range(6):b+=f'<g transform="rotate({60*i})"><rect x="-2.6" y="-59" width="5.2" height="6.4" fill="{MD}" stroke="{INK}" stroke-width="1.1"/></g>'
    # lettering round the edge: reference, WATER RESISTANT and the pressure, a serial number, SWISS MADE
    b+=arcbar(49,-52,-22,2.2,G)+arcbar(49,12,62,2.2,G)+arcbar(49,72,112,2.2,G)+arcbar(49,150,205,2.2,G)+arcbar(49,238,272,2.2,G)
    b+=C_(42,'#c6c9cb',1.3)+C_(31.5,ML,1)
    for i in range(3):
        a=60+120*i;b+=arcbar(36.8,a-44,a+44,3.4,G)+f'<path d="M{f(31.5*sin(D(a+60)))} {f(-31.5*cos(D(a+60)))}L{f(42*sin(D(a+60)))} {f(-42*cos(D(a+60)))}" stroke="{INK}" stroke-width="1" fill="none"/>'
    # middle: a polished oval like the window of a diving mask; the small diver figure around it is left out
    b+=f'<ellipse cx="2" cy="-1" rx="19" ry="10.5" transform="rotate(-32 2 -1)" fill="#e6e8ea" stroke="{INK}" stroke-width="1.1"/><path d="M-12 6L14 -9" stroke="{G}" stroke-width=".8" fill="none" transform="translate(1 1)"/>'
    write_back(118,[0,1,2,3,4,5,9,8,6,7],b,F);sheet(118,parts)
