# Breitling Navitimer, first series (1954 to 1955). 149 units = about 40 mm, so 1 mm = 3.7 units. About 12 mm thick with the glass = 43 units (estimate).
# The front comes from draw.py. Side after two angled side photos, back after a straight photo of the bare case, all of one 1955 watch.
import sys,os;H_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path[:0]=[os.path.join(H_,'091'),os.path.join(H_,'016')]
from common import *
import extra as X
M,ML,MD='#c1c5c8','#e3e5e7','#92979c';L1,LE,LIN_='#8a4a32','#5b2e1f','#b08d6c'
F=Front('112/front.svg');N=len(F.kids)-1
def beads(V):
    o=''
    for i in range(125):
        a=2*pi*i/125;x,y=sin(a),-cos(a);e=x*V.v[0]+y*V.v[1]
        if V.v[2]>.1 or e>.02:p=V.pr(72.6*x,72.6*y,32);o+=f'<circle cx="{f1(p[0])}" cy="{f1(p[1])}" r="1.72"/>'
    return f'<g fill="{ML}" stroke="{INK}" stroke-width=".5">{o}</g>'
b=free(beads,(0,0,33.5),None,1);b.layer=1
parts=[body(circle(71),[(-16,0),(-14.5,1),(-1.6,7.5),(-1,9)],ML,bottom=M),                                  # snap-on back with a wide polished slope
 body(circle(73),[(0,9),(0,23)],M),                                                                       # brushed case side
 body(circle(74.3),[(-.6,23),(0,23.6),(0,30),(-1.8,32.5),(-3.8,34)],M,cap=MD,layer=1),b,                   # turning ring: flat brushed side, beads on the front edge
 body(circle(70.4),[(0,33),(-.8,36.5),(-4,39.6),(-14,42),(-34,43)],GL,s=1.1,layer=1,views=SIDES,bias=5),
 X.art(F,[23],34),X.art(F,(24,N),34.1,1),
 turned_part(90,[(72,5),(75.6,5),(75.8,11.4),(77.4,12.6),(84.6,12.6),(86.2,11)],16.5,M,ML,ridges=34,rr=(75.8,84.6,12.6),ring=.8)]
for a in(63,118):parts+=[turned_part(a,[(69,4.4),(80,4.4)],16.5,MD,MD),turned_part(a,[(79,6.5),(86.4,6.5),(87.8,5.2)],16.5,M,ML)]
w=lambda d:max(72.6**2-d*d,0)**.5 if d<43 else table([(43,58.5),(46,57.6),(66,53.2),(81.5,50),(86,45)])(d)
top=[(0,23),(46,23)]+smooth([(54,22),(62,19.5),(70,15),(78,8.5),(86,.5)])
low=[(0,9),(46,9)]+smooth([(56,7.6),(66,3),(76,-3),(86,-7.5)])
parts+=plank2(top,low,40.6,w,w,ML,M,MD)
curve=smooth([(76.5,-1),(77,1.8),(79,4),(83,4.6),(89,3),(99,-3),(111,-12.5),(124,-25)])
half=table([(76,39.6),(100,39.6),(146,37.5)])
parts+=Band(curve,half,9,L1,LE,LIN_,F,(0,5)).parts()
if __name__=='__main__':
    a=strap_back(76.5,half,LIN_,L1,7)
    c=''
    for v in(-1,1):
        for h in(-1,1):c+=poly([(h*x,v*y) for x,y in((40.6,40),(40.6,86),(43,86),(50,81.5),(53.2,66),(57.6,46),(62,34))],M,2)
        c+=f'<path d="M-40 {v*80.5}H40" stroke="none"/>'
    c+=C_(74.4,MD,1.8)+C_(73,M,1)+C_(70.5,ML,1.5)+C_(53,'#cdd0d2',1.2)
    T='#777c81'
    c+=f'<g transform="translate(0 -25.5)"><text y="2.6" font-family="Arial, Helvetica, sans-serif" font-size="7.2" font-weight="700" letter-spacing=".7" text-anchor="middle" fill="{T}">STAINLESS STEEL</text></g>'
    c+=bar(0,-6.3,9,3.6,T)+bar(0,0,38,3.4,T)
    write_back(112,(14,20),c,F,before=a);sheet(112,parts)
