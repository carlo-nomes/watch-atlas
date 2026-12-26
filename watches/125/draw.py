# Panerai Radiomir ref. 3646, Type D, case number 260642, of 1943 to 1944: steel cushion case, wire lugs, plain black dial with 12, 3, 6, 9 and bars, no lettering. Writes front.svg.
# Measured on a near-straight auction photo and checked on a straight one of a sister watch (260691): case 47 mm = 132 units.
import os
from math import sin,cos,radians as D,pi,copysign
INK='#15171c';M,ML,MD='#b9bdc0','#dcdfe1','#8f9498';S,SE,ST='#4a3126','#38241c','#a9683c'
LU='#c9773d'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w):
    dx,dy=cos(D(a))*w/2,sin(D(a))*w/2;a0,a1=P(r0,a),P(r1,a)
    return [(a0[0]-dx,a0[1]-dy),(a0[0]+dx,a0[1]+dy),(a1[0]+dx,a1[1]+dy),(a1[0]-dx,a1[1]-dy)]
o=[];IDX={}
# ---- 4-5 wire loops soldered to the case at top and bottom
for v in(-1,1):
    y1=140+v*52;y2=140+v*74.5
    o.append(f'<path d="M57.5 {y1}V{f(y2-v*4)}Q57.5 {y2} 61.5 {y2}H138.5Q142.5 {y2} 142.5 {f(y2-v*4)}V{y1}" fill="none" stroke="{INK}" stroke-width="5.4" stroke-linejoin="round"/>')
for v in(-1,1):
    y1=140+v*52;y2=140+v*74.5
    o.append(f'<path d="M57.5 {y1}V{f(y2-v*4)}Q57.5 {y2} 61.5 {y2}H138.5Q142.5 {y2} 142.5 {f(y2-v*4)}V{y1}" fill="none" stroke="{ML}" stroke-width="2.6" stroke-linejoin="round"/>')
IDX['strap']=len(o)
# ---- 4-7 thick dark brown leather strap, matt, with one row of tan stitches across each end; it is folded round the wire loop
for v in(-1,1):
    y0=-4 if v<0 else 208.5
    o.append(f'<rect x="65.5" y="{y0}" width="69" height="75.5" fill="{S}" stroke="{INK}" stroke-width="2"/>')
    ys=62 if v<0 else 218
    o.append(f'<path d="M69 {ys}H131" fill="none" stroke="{ST}" stroke-width="1.1" stroke-dasharray="3.2 2" stroke-linecap="butt"/>')
IDX['crown']=len(o)
# ---- crown: onion shape, widest near the outer end and tapering towards the case, ridged, no guard
o.append(f'<rect x="164" y="136" width="4.4" height="8" fill="{MD}" stroke="{INK}" stroke-width="1.1"/>')
o.append(pg([(167.6,133.6),(170.6,131.8),(174.4,130.3),(176.6,132),(177.8,136),(177.8,144),(176.6,148),(174.4,149.7),(170.6,148.2),(167.6,146.4)],ML,f' stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"'))
o.append('<path d="'+''.join(f'M168.8 {f(140+k*1.75)}L176.4 {f(140+k*2.45)}' for k in range(-3,4))+'" fill="none" stroke="#5e6266" stroke-width=".8"/>')
IDX['case']=len(o)
# ---- case: a cushion of four bulging sides that meet in four clear, only slightly softened corners
from shapely.geometry import Polygon
CX,CY,HW,HH=52.6,53.2,66,64.5
def side(half,sag,n=24):
    """arc over a chord of 2*half that bulges by sag: [(along, bulge)]"""
    R=(half*half+sag*sag)/(2*sag);return [(-half+2*half*i/n,(R*R-(-half+2*half*i/n)**2)**.5-(R-sag)) for i in range(n)]
E_=[(a,-CY-b) for a,b in side(CX,HH-CY)]+[(CX+b,a) for a,b in side(CY,HW-CX)]+[(-a,CY+b) for a,b in side(CX,HH-CY)]+[(-CX-b,-a) for a,b in side(CY,HW-CX)]
E_=Polygon(E_).buffer(-5,quad_segs=8).buffer(5,quad_segs=8);pts=[(100+x,140+y) for x,y in list(E_.exterior.coords)[:-1]]
o.append(pg(pts,M,f' stroke="{INK}" stroke-width="2" stroke-linejoin="round"'))
IDX['ring']=len(o)
# ---- round polished ring that slopes up to a domed plastic glass
o.append(f'<circle cx="100" cy="140" r="61" fill="{ML}" stroke="{INK}" stroke-width="1.6"/>')
o.append(f'<circle cx="100" cy="140" r="58.4" fill="none" stroke="{MD}" stroke-width=".7"/>')
IDX['dial']=len(o)
o.append(f'<circle cx="100" cy="140" r="55.4" fill="#57595b" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="51" fill="#19191a" stroke="{INK}" stroke-width=".8"/>')
# ---- markers cut through the dial so the glowing layer below shows: large 12, 3, 6, 9 and a bar at the other hours. No lettering at all
for h in(1,2,4,5,7,8,10,11):o.append(pg(quad(34.6,47.4,30*h,2),LU))
for n_,a in((12,0),(3,90),(6,180),(9,270)):
    x,y=P(40.7,a);o.append(f'<text x="{f(x)}" y="{f(y+7.2)}" font-size="20.2" fill="{LU}">{n_}</text>')
IDX['hands']=len(o)
def hand(a,pts,fill,st=INK,sw=.6):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
HA,MA=305,62
# straight hands in a blued steel frame with a short point; only the hour hand's glowing strip is split by a small bridge; no seconds hand
for a,L,w in((HA,37.4,2.3),(MA,49.4,1.75)):
    o.append(hand(a,[(-w*.5,2),(-w,6.5),(-w,L-3.2),(0,L),(w,L-3.2),(w,6.5),(w*.5,2)],'#2c3a52','#9aa3ad',.6))
    m=L*.52
    if a==HA:
        o.append(hand(a,[(-w+.8,8),(-w+.8,m-.5),(w-.8,m-.5),(w-.8,8)],LU,'none',0))
        o.append(hand(a,[(-w+.8,m+.5),(-w+.8,L-4.4),(w-.8,L-4.4),(w-.8,m+.5)],LU,'none',0))
    else:o.append(hand(a,[(-w+.7,9),(-w+.7,L-4.4),(w-.7,L-4.4),(w-.7,9)],LU,'none',0))
o.append(f'<circle cx="100" cy="140" r="3.8" fill="#2c3a52" stroke="{INK}" stroke-width=".8"/>')
o.append('<circle cx="100" cy="140" r="1.6" fill="#8f9498"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements',IDX)
