# Panerai Radiomir ref. 3646, Type D of about 1944: steel cushion case, wire lugs, plain black dial with 12, 3, 6, 9 and bars, no lettering. Writes front.svg.
# Measured on a near-straight auction photo: case 47 mm = 132 units.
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
    y1=140+v*60;y2=140+v*74.5
    o.append(f'<path d="M57.5 {y1}V{f(y2-v*4)}Q57.5 {y2} 61.5 {y2}H138.5Q142.5 {y2} 142.5 {f(y2-v*4)}V{y1}" fill="none" stroke="{INK}" stroke-width="5.4" stroke-linejoin="round"/>')
for v in(-1,1):
    y1=140+v*60;y2=140+v*74.5
    o.append(f'<path d="M57.5 {y1}V{f(y2-v*4)}Q57.5 {y2} 61.5 {y2}H138.5Q142.5 {y2} 142.5 {f(y2-v*4)}V{y1}" fill="none" stroke="{ML}" stroke-width="2.6" stroke-linejoin="round"/>')
IDX['strap']=len(o)
# ---- 4-7 thick dark brown leather strap, matt, with one row of tan stitches across each end; it is folded round the wire loop
for v in(-1,1):
    y0=-4 if v<0 else 208.5
    o.append(f'<rect x="65.5" y="{y0}" width="69" height="75.5" fill="{S}" stroke="{INK}" stroke-width="2"/>')
    ys=62 if v<0 else 218
    o.append(f'<path d="M69 {ys}H131" fill="none" stroke="{ST}" stroke-width="1.1" stroke-dasharray="3.2 2" stroke-linecap="butt"/>')
IDX['crown']=len(o)
# ---- crown: tapering onion shape with ridges, screwed down, no guard
o.append(f'<rect x="164" y="136" width="4.4" height="8" fill="{MD}" stroke="{INK}" stroke-width="1.1"/>')
o.append(pg([(167.4,133.4),(170,131.6),(176,132.4),(178.6,135.4),(178.6,144.6),(176,147.6),(170,148.4),(167.4,146.6)],ML,f' stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"'))
o.append('<path d="'+''.join(f'M168.6 {f(y)}H177.6' for y in [134.4+1.86*i for i in range(7)])+'" fill="none" stroke="#5e6266" stroke-width=".8"/>')
IDX['case']=len(o)
# ---- case: a cushion, almost square with bulging sides and wide round corners, brushed
n=3.1;pts=[]
for i in range(120):
    t=2*pi*i/120;c,s_=cos(t),sin(t);pts.append((100+66*copysign(abs(c)**(2/n),c),140+63.6*copysign(abs(s_)**(2/n),s_)))
o.append(pg(pts,M,f' stroke="{INK}" stroke-width="2" stroke-linejoin="round"'))
IDX['ring']=len(o)
# ---- round polished ring that slopes up to a domed plastic glass
o.append(f'<circle cx="100" cy="140" r="61" fill="{ML}" stroke="{INK}" stroke-width="1.6"/>')
o.append(f'<circle cx="100" cy="140" r="58.4" fill="none" stroke="{MD}" stroke-width=".7"/>')
IDX['dial']=len(o)
o.append(f'<circle cx="100" cy="140" r="55.4" fill="#57595b" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="51" fill="#19191a" stroke="{INK}" stroke-width=".8"/>')
# ---- markers cut through the dial so the glowing layer below shows: large 12, 3, 6, 9 and a bar at the other hours. No lettering at all
for h in(1,2,4,5,7,8,10,11):o.append(pg(quad(31,42.4,30*h,1.7),LU))
for n_,a in((12,0),(3,90),(6,180),(9,270)):
    x,y=P(37.4,a);o.append(f'<text x="{f(x)}" y="{f(y+6.6)}" font-size="19" fill="{LU}">{n_}</text>')
IDX['hands']=len(o)
def hand(a,pts,fill,st=INK,sw=.6):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
HA,MA=305,62
# straight hands in a dark steel frame, the glowing strip split by a small bridge; no seconds hand
for a,L,w in((HA,34,2.3),(MA,47,1.8)):
    o.append(hand(a,[(-w*.5,2),(-w,7),(-w,L-1),(-w*.5,L),(w*.5,L),(w,L-1),(w,7),(w*.5,2)],'#3a3f47','#aeb2b5',.6))
    m=L*.55
    o.append(hand(a,[(-w+.8,8),(-w+.8,m-.5),(w-.8,m-.5),(w-.8,8)],LU,'none',0))
    o.append(hand(a,[(-w+.8,m+.5),(-w+.8,L-1.6),(w-.8,L-1.6),(w-.8,m+.5)],LU,'none',0))
o.append(f'<circle cx="100" cy="140" r="3.2" fill="#8f9498" stroke="{INK}" stroke-width=".8"/>')
o.append('<circle cx="100" cy="140" r="1.1" fill="#3a3c40"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements',IDX)
