# IWC Portugieser Chronograph 3714 (IW371446). Case 40.9 mm = 138 units, so 1 mm = 3.37 units. 12.5 mm thick = 42 units.
# The front comes from draw.py. Side after two angled dealer photos, back after a straight dealer photo of the same watch: solid steel back held by four slotted screws, lettering round a flat centre.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#c3c6c9','#e3e5e6','#8e9396';S,SE,LI='#1f2a45','#141c30','#232a3a'
F=Front('106/front.svg');w=contour(pts(F,17));N=len(F.kids)-1
top=[(0,30),(46,30)]+smooth([(52,29.2),(60,25.5),(68,18.5),(75,9.5),(79.7,2)])
low=[(0,6),(48,6)]+smooth([(55,5.2),(63,2.2),(72,-2.4),(79.4,-6)])
parts=[body(circle(62),[(-14,0),(-4,1.2),(-1,3),(0,6.5)],ML,bottom=ML,bias=-6),              # solid back, slightly domed
 body(circle(69),[(0,6),(0,30)],M,s=1.5,bias=-3),                                            # upright brushed case side
 body(circle(69),[(0,29.5),(0,32.5),(-1.4,35.4),(-3.7,36.6)],ML,cap=ML,layer=1),             # very thin polished rim
 flat(F,(19,N),36.6),
 body(circle(65.3),[(0,36.6),(-1.2,38.6),(-6,40.4),(-16,41.5),(-32,42)],GL,s=1.1,layer=1,views=SIDES,bias=5), # low arched glass
 turned_part(90,[(67,3.4),(70,3.4),(70.2,8.2),(71,9.4),(78,9.4),(79,8.4)],18,M,ML,ridges=26,rr=(71,78,9.4),ring=.7)]
for a in(60,120):parts+=[rod(a,68,72.6,3.2,18,MD,MD),rod(a,72.3,78.5,7.5,18,ML,ML)]              # round mushroom pushers
parts+=plank2(top,low,34,w,w,ML,M,MD)
curve=smooth([(66.5,1),(68,5.4),(72,6.8),(79,5),(88,-1),(98,-9.5),(110,-20.5),(124,-35),(142,-57)])
parts+=Band(curve,33.5,5.4,S,SE,LI,F,(0,9)).parts()
if __name__=='__main__':
    # underside of the strap: dark lining, the leather folded round the pin, stitching along both edges
    a=strap_back(66.5,lambda d:33.5,LI,S,9,stitch='#5b6f9c')
    # solid steel back: a ring of lettering (drawn as bars) round a plain flat centre
    b=C_(69,M,2)+C_(64.5,ML,1)+C_(57.6,'#4a4e53',.6)
    for a_ in(45,135,225,315):                       # four slotted screws, each in a notch that cuts into the groove
        b+=f'<g transform="rotate({a_})"><rect x="-4.8" y="-67.5" width="9.6" height="12.5" fill="{M}" stroke="{INK}" stroke-width=".9"/><circle cx="0" cy="-62" r="3.7" fill="{ML}" stroke="{INK}" stroke-width="1"/><path d="M-2.6 -64.6L2.6 -59.4" fill="none" stroke="{INK}" stroke-width="1.2"/></g>'
    b+=C_(55.6,ML,1)+C_(44.2,'#d3d6d8',1)
    for a0,a1 in((-112,13),(28,57),(73,110),(162,198)):b+=arcbar(50,a0,a1,4,MD)
    write_back(106,list(range(10,18)),b,F,before=a);sheet(106,parts)
