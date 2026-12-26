# Blancpain Bathyscaphe, 34 mm hand-wound version. Ring 34 mm = 132 units, so 1 mm = 3.88 units. Thickness about 11 mm = 43 units (estimate from the side photo).
# The front comes from draw.py. Side after a straight photo from 6 o'clock, back after an angled photo: screwed steel back with six notches.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#b9bdc0','#dcdfe1','#8f9498';S,SE='#222326','#34363a'
F=Front('124/front.svg');w=contour(pts(F,9));N=len(F.kids)-1
top=[(0,21),(40,21)]+smooth([(50,20),(62,16.5),(72,12),(80,7.5)])
low=[(0,6),(52,6)]+smooth([(64,5),(80,1.5)])
parts=[body(circle(57),[(-5,0),(-3.5,1.4),(0,3),(0,6.5)],ML,bottom=ML,bias=-6),                 # screwed back
 body(circle(62),[(0,6),(0,21)],M,s=1.5,bias=-3),                                              # case, narrower than the ring
 body(circle(66),[(-3,20.5),(0,22.5),(0,26),(-2,28)],ML,cap='#1c1c1e',knurl=90,layer=1),          # turning ring with a milled edge
 flat(F,(14,N),28.2),
 body(circle(52.4),[(0,28),(-.5,33),(-3,38),(-10,41.5),(-24,43)],GL,s=1.1,layer=1,views=SIDES,bias=5), # domed plastic glass
 turned_part(90,[(61,3.6),(66.6,3.6),(66.8,8.6),(67.4,9.4),(72.4,9.4),(73,8.6)],13.5,M,ML,ridges=26,rr=(67.4,72.4,9.4),ring=.7),
 holes(73,6,w(73)+.4,r=1.5,c='#8e9396')]+plank2(top,low,36.3,w,w,ML,M,MD)
curve=smooth([(60,3),(64,6),(70,7.5),(77,6.5),(86,2),(97,-7),(109,-18),(124,-34),(142,-56)])
parts+=Band(curve,35,5.5,S,SE,None,F,(0,5)).parts()
if __name__=='__main__':
    a=''
    for v in(-1,1):a+=poly([(-35,v*48),(35,v*48),(35,v*146),(-35,v*146)],'#1c1d1f',2)
    b=C_(58,M,1.3)+C_(55,ML,1.6)
    for i in range(6):b+=f'<g transform="rotate({30+60*i})"><rect x="-3" y="-54.6" width="6" height="5" fill="{MD}" stroke="{INK}" stroke-width="1"/></g>'
    b+=C_(46,'#c6c9cb',1.2)
    b+='<path id="tr124" d="M-35 0A35 35 0 1 1 35 0A35 35 0 1 1 -35 0" fill="none"/>'
    b+='<text font-family="Arial, Helvetica, sans-serif" font-size="5.6" font-weight="bold" fill="#6f7478" letter-spacing="1.5"><textPath href="#tr124" startOffset="1%">WATERPROOF · ANTIMAGNETIC · SHOCK PROTECTED ·</textPath></text>'
    b+=bar(0,-4,30,3.4,MD)+bar(0,6,20,3,MD)
    write_back(124,[6,7,8,9,10,11],b,F,before=a);sheet(124,parts)
