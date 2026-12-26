# Audemars Piguet Royal Oak "Jumbo" ref. 15202ST.OO.1240ST.01: steel, dark blue dial with small squares, steel bracelet. Writes front.svg.
# Case 39 mm = 147 units, so 1 mm = 3.77 units. Measured on straight dealer photos of the steel watch (European Watch 70938 and 56802).
# Element order matters for model.py: 0 and 1 bracelet, 2-3 crown, 4 case, 5 and 6 sloping ends of the case with their studs, 7 ring outline, 8 ring top, 9 corner lines, 10.. screws, dial, hands.
import os
from math import sin,cos,pi,radians as D
INK='#15171c';ST,ST2,SL,SR,SW,LN='#bdc2c6','#a9afb4','#d3d6d9','#b3b8bc','#eceef0','#6f757b'
BL,BLD,BLF='#1c3149','#0f1d2e','#36506f';MK='#d5dadd'
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w,off=0):
    dx,dy=cos(D(a)),sin(D(a));a0,a1=P(r0,a),P(r1,a);l,r=off-w/2,off+w/2
    return [(a0[0]+dx*l,a0[1]+dy*l),(a0[0]+dx*r,a0[1]+dy*r),(a1[0]+dx*r,a1[1]+dy*r),(a1[0]+dx*l,a1[1]+dy*l)]
def pill(r0,r1,a,w,off=0):
    """bar along a ray with round ends"""
    dx,dy=cos(D(a)),sin(D(a));h=w/2;L=[(-h*cos(D(t)),r1-h+h*sin(D(t))) for t in range(0,181,30)]+[(h*cos(D(t)),r0+h-h*sin(D(t))) for t in range(0,181,30)]
    return [(100+(x+off)*dx+r*dy,140+(x+off)*dy-r*dx) for x,r in L]
o=[]
# bracelet: wide brushed links that narrow quickly, joined by pairs of small studs. The case ends at the first joint, 91.3 from the centre
HW=[(91.3,48.2),(115.3,44.2),(146,40.2)]
stud=lambda x,y,dx=0:f'<rect x="{f(100+x-7)}" y="{f(y-8.8)}" width="14" height="17.6" rx="2.6" fill="{SW}" stroke="{INK}" stroke-width="1.2"/>'
def hw(d):
    for (a,p),(b,q) in zip(HW,HW[1:]):
        if d<=b:return p+(q-p)*(d-a)/(b-a)
    return HW[-1][1]
for v in(-1,1):
    Y=lambda d:140+v*d
    s=pg([(100-hw(80),Y(80)),(100+hw(80),Y(80))]+[(100+w,Y(d)) for d,w in HW]+[(100-w,Y(d)) for d,w in HW[::-1]],ST,f' stroke="{INK}" stroke-width="2" stroke-linejoin="round"')
    s+='<path d="'+''.join(f'M{f(100-hw(d))} {f(Y(d))}H{f(100+hw(d))}' for d in(115.3,139.3))+f'" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    for d in(115.3,139.3):
        for x in(-22.8,22.8):s+=stud(x,Y(d))
    o.append(f'<g>{s}</g>')
# six-sided crown
o.append(f'<path d="M171 133L175.4 130.8H183.4L186.2 135V145L183.4 149.2H175.4L171 147Z" fill="{SL}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
o.append(f'<path d="M175 136.8H186M175 143.2H186" fill="none" stroke="{LN}" stroke-width=".9"/>')
# case: gently bowed sides with a corner beside each ring corner, then sloping shoulders; beyond a straight edge just outside the ring each end slopes down to the bracelet
o.append(f'<path d="M51.1 48.7H148.9L153.6 65.5L161.4 87.1L170.9 110.5Q176.1 140 170.9 169.5L161.4 192.9L153.6 214.5L148.9 231.3H51.1L46.4 214.5L38.6 192.9L29.1 169.5Q23.9 140 29.1 110.5L38.6 87.1L46.4 65.5Z" fill="{ST}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
for v in(-1,1):   # sloping end: brushed, with a polished edge along the shoulder and down each side, and the studs that reach over the first joint
    Y=lambda d:140+v*d;s=pg([(46.4,Y(74.5)),(153.6,Y(74.5)),(148.9,Y(91.3)),(51.1,Y(91.3))],ST2,f' stroke="{INK}" stroke-width="1.1" stroke-linejoin="round"')
    for h in(-1,1):
        s+=pg([(100+h*53.6,Y(74.5)),(100+h*48.9,Y(91.3)),(100+h*46.2,Y(91.3)),(100+h*51.2,Y(74.5))],SW)
        s+=pg([(100+h*53.1,Y(74)),(100+h*60.9,Y(52.7)),(100+h*66,Y(40)),(100+h*51.2,Y(74))],SW)
    for x in(-23.6,23.6):s+=stud(x,Y(91))
    o.append(f'<g>{s}</g>')
# eight-sided ring with gently curved sides: polished sloping edge, brushed flat top
C8=[(28.9,-69.9),(69.9,-28.9),(69.9,28.9),(28.9,69.9),(-28.9,69.9),(-69.9,28.9),(-69.9,-28.9),(-28.9,-69.9)]
D8=[(27.2,-65.1),(65.1,-27.2),(65.1,27.2),(27.2,65.1),(-27.2,65.1),(-65.1,27.2),(-65.1,-27.2),(-27.2,-65.1)]
def octa(Q,k):
    d=f'M{f(100+Q[0][0])} {f(140+Q[0][1])}'
    for i in range(8):
        a,b=Q[i],Q[(i+1)%8];m=((a[0]+b[0])/2,(a[1]+b[1])/2);l=(m[0]**2+m[1]**2)**.5;d+=f'Q{f(100+m[0]*k/l)} {f(140+m[1]*k/l)} {f(100+b[0])} {f(140+b[1])}'
    return d+'Z'
o.append(f'<path d="{octa(C8,75.4)}" fill="{SW}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
o.append(f'<path d="{octa(D8,70.1)}" fill="{SR}" stroke="{INK}" stroke-width="1" stroke-linejoin="round"/>')
o.append('<path d="'+''.join(f'M{f(100+a)} {f(140+b)}L{f(100+c)} {f(140+e)}' for (a,b),(c,e) in zip(D8,C8))+f'" fill="none" stroke="{INK}" stroke-width=".9"/>')
# eight six-sided screws, each slot lying along the circle
for i in range(8):
    a=22.5+45*i;x,y=P(64.1,a)
    o.append(pg([(x+3.9*sin(D(a+60*k)),y-3.9*cos(D(a+60*k))) for k in range(6)],SW,f' stroke="{INK}" stroke-width="1" stroke-linejoin="round"'))
    o.append(f'<path d="M{f(x-3.1*cos(D(a)))} {f(y-3.1*sin(D(a)))}L{f(x+3.1*cos(D(a)))} {f(y+3.1*sin(D(a)))}" fill="none" stroke="{INK}" stroke-width="1.3"/>')
# thin bright edge and dark blue dial with a pattern of small raised squares
o.append(f'<circle cx="100" cy="140" r="55.5" fill="{SW}" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="52.8" fill="{BL}" stroke="{INK}" stroke-width="1"/>')
o.append('<defs><clipPath id="w4-c"><circle cx="100" cy="140" r="52.3"/></clipPath></defs>')
g=''.join(f'M47 {f(140+k*3.5+1.75)}H153M{f(100+k*3.5+1.75)} 87V193' for k in range(-15,15))
o.append(f'<path d="{g}" fill="none" stroke="{BLD}" stroke-width=".9" clip-path="url(#w4-c)"/>')
# minute lines at the edge
o.append('<path d="'+''.join('M%s %sL%s %s'%(*map(f,P(46.4,i*6)),*map(f,P(48.8,i*6))) for i in range(60) if i%5 and i not in(14,16))+'" fill="none" stroke="#dfe4e8" stroke-width=".7" stroke-linecap="butt"/>')
# raised steel-coloured bars with a white glowing strip; two bars at 12, none at 3 where the date is
for h in range(12):
    if h==3:continue
    for off in((-1.6,1.6) if h==0 else (0,)):
        w=2.6 if h==0 else 2.8
        o.append(pg(pill(31.4,48.9,h*30,w,off),MK,f' stroke="{INK}" stroke-width=".5" stroke-linejoin="round"'))
        o.append(pg(pill(32,48.3,h*30,w-1.2,off),'#fff'))
# date at 3: white figures on a dark disc, sunk behind a sloping blue frame
o.append(f'<rect x="135.8" y="134.9" width="12.2" height="10.2" fill="{BLF}" stroke="{BLD}" stroke-width=".5"/>')
o.append('<rect x="137" y="136" width="9.8" height="8" fill="#0c1520"/>')
o.append('<text x="141.9" y="142.8" font-size="7.9" fill="#f4f4f4">25</text>')
# lettering: a bar for the maker name, AUTOMATIC, a small block for the raised emblem above 6, SWISS MADE
o.append('<rect x="82" y="119.3" width="36" height="2.8" rx="1.4" fill="#a6aeb8"/>')
o.append('<text x="100" y="126.7" font-size="3.1" letter-spacing=".1" fill="#dfe4e8">AUTOMATIC</text>')
o.append(f'<rect x="95.2" y="156.6" width="9" height="5" rx="1.3" fill="{MK}" stroke="{INK}" stroke-width=".4"/>')
o.append('<text x="93" y="184.5" font-size="2.4" fill="#dfe4e8">SWISS</text>')
o.append('<text x="107" y="184.5" font-size="2.4" fill="#dfe4e8">MADE</text>')
# hands: straight steel-coloured bars with round tips and a white strip, on a thin neck, no tails; no seconds hand
def hand(a,L,w):
    return pg(quad(0,6,a,1.1),MK,f' stroke="{INK}" stroke-width=".5"')+pg(pill(4.9,L,a,w),MK,f' stroke="{INK}" stroke-width=".6" stroke-linejoin="round"')+pg(pill(5.7,L-.8,a,w-1.4),'#fff')
o.append(hand(303.5,29.7,3.1));o.append(hand(50,46.8,2.8))
o.append(f'<circle cx="100" cy="140" r="3.2" fill="{MK}" stroke="{INK}" stroke-width=".7"/>')
o.append(f'<circle cx="100" cy="140" r="1.1" fill="{LN}"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
