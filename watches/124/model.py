# Blancpain Bathyscaphe, 34 mm hand-wound version. Ring 34 mm = 132 units, so 1 mm = 3.88 units. Thickness 12.2 mm = 47 units (two dealer listings of this type).
# The front comes from draw.py. Side after a straight photo from 6 o'clock, back after angled photos of this watch and a straight one of a sister watch: screwed steel back with six notches near its edge.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#b9bdc0','#dcdfe1','#8f9498';S,SE='#222326','#34363a'
F=Front('124/front.svg');w=contour(pts(F,9));N=len(F.kids)-1
top=[(0,21),(40,21)]+smooth([(50,20),(62,16.5),(72,12),(80,7.5)])
low=[(0,6),(52,6)]+smooth([(64,5),(80,1.5)])
parts=[body(circle(60.5),[(-5,0),(-3.5,1.4),(0,3),(0,6.5)],ML,bottom=ML,bias=-6),                 # screwed back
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
    b=C_(61,M,1.3)+C_(55,ML,1.4)
    for i in range(6):b+=f'<g transform="rotate({60*i})"><rect x="-3" y="-60" width="6" height="5.4" fill="{MD}" stroke="{INK}" stroke-width="1"/></g>'
    b+=C_(48.5,'#c6c9cb',1.2)
    GR='#6f7478';q=lambda r,a:(r*sin(D(a)),-r*cos(D(a)))
    # engraved frame: four fields round a plain centre
    b+=C_(46,'none',.6,c=GR)
    x0,y0=q(37.5,142);b+=f'<path d="M{f(x0)} {f(y0)}A37.5 37.5 0 1 0 {f(-x0)} {f(y0)}Z" fill="none" stroke="{GR}" stroke-width=".6"/>'
    for t_ in(-42,38,142,218):
        (x1,y1),(x2,y2)=q(37.5,t_),q(46,t_);b+=f'<path d="M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}" stroke="{GR}" stroke-width=".6"/>'
    def arct(t,mid,step,r,flip=0):
        o=''
        for i,ch in enumerate(t):
            k=(i-(len(t)-1)/2)*step;a=mid-k if flip else mid+k;x,y=q(r,a);o+=f'<text transform="translate({f(x)} {f(y)}) rotate({f(a+(180 if flip else 0))})">{ch}</text>' if ch!=' ' else ''
        return o
    b+=f'<g font-family="Arial, Helvetica, sans-serif" font-size="5.2" text-anchor="middle" fill="{GR}">'+arct('WATERPROOF',-2,7.3,39.8)+arct('SHOCKPROTECTED',90,7,39.8)+arct('ANTIMAGNETIC',-92,7.3,39.8)+arct('SWISS MADE',180,6.4,43.6,1)+f'<text x="0" y="33.2" font-size="3.1">STAINLESS STEEL</text><text x="0" y="37" font-size="3.1">BACK</text></g>'
    b+=bar(0,25.6,20,2.6,MD)
    write_back(124,[6,7,8,12,13,9,10,11],b,F,before=a);sheet(124,parts)
