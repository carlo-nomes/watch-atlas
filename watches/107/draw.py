# Audemars Piguet Royal Oak "Jumbo" ref. 15202BA.OO.1240BA.01: yellow gold, blue dial with small squares, gold bracelet. Writes front.svg.
# Case 39 mm = 147 units, so 1 mm = 3.77 units. Measured on a straight dealer photo (European Watch 67616).
# Element order matters for model.py: 0 and 1 bracelet, 2-3 crown, 4 case, 5 and 6 sloping ends of the case with their studs, 7 ring outline, 8 ring top, 9 corner lines, 10.. screws, dial, hands.
import os
from math import sin,cos,pi,radians as D
INK='#15171c';G2='#cfa957';G,GL,GD,GE,GW='#dcb968','#efd896','#b9933f','#8f6d2a','#f6e7b8'
WG,WGD='#e6e8ea','#70757b';BL,BLD,BLL='#27467f','#1b3360','#315590';LU='#f6f3e8'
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
HW=[(91.3,48),(115,44.2),(146,40.4)]
stud=lambda x,y,dx=0:f'<rect x="{f(100+x-6.8)}" y="{f(y-8.8)}" width="13.6" height="17.6" rx="2.6" fill="{GW}" stroke="{INK}" stroke-width="1.2"/>'
def hw(d):
    for (a,p),(b,q) in zip(HW,HW[1:]):
        if d<=b:return p+(q-p)*(d-a)/(b-a)
    return HW[-1][1]
for v in(-1,1):
    Y=lambda d:140+v*d
    s=pg([(100-hw(80),Y(80)),(100+hw(80),Y(80))]+[(100+w,Y(d)) for d,w in HW]+[(100-w,Y(d)) for d,w in HW[::-1]],G,f' stroke="{INK}" stroke-width="2" stroke-linejoin="round"')
    s+='<path d="'+''.join(f'M{f(100-hw(d))} {f(Y(d))}H{f(100+hw(d))}' for d in(115,138.7))+f'" fill="none" stroke="{INK}" stroke-width="1.2"/>'
    for d in(115,138.7):
        for x in(-22.8,22.8):s+=stud(x,Y(d))
    o.append(f'<g>{s}</g>')
# six-sided crown
o.append(f'<path d="M171 133.2L175.6 130.9H183L185.6 135V145L183 149.1H175.6L171 146.8Z" fill="{GL}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
o.append(f'<path d="M175 136.6H185.4M175 143.4H185.4" fill="none" stroke="{GE}" stroke-width=".9"/>')
# case: gently bowed sides with a corner beside each ring corner, then sloping shoulders; beyond a straight edge just outside the ring each end slopes down to the bracelet
o.append(f'<path d="M51.1 48.7H148.9L153.7 65.5L161 87.1L170.7 110.5Q176.3 140 170.7 169.5L161 192.9L153.7 214.5L148.9 231.3H51.1L46.3 214.5L39 192.9L29.3 169.5Q23.7 140 29.3 110.5L39 87.1L46.3 65.5Z" fill="{G}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
for v in(-1,1):   # sloping end: brushed, with a polished edge along the shoulder and down each side, and the studs that reach over the first joint
    Y=lambda d:140+v*d;s=pg([(46.3,Y(74.5)),(153.7,Y(74.5)),(148.9,Y(91.3)),(51.1,Y(91.3))],G2,f' stroke="{INK}" stroke-width="1.1" stroke-linejoin="round"')
    for h in(-1,1):
        s+=pg([(100+h*53.7,Y(74.5)),(100+h*48.9,Y(91.3)),(100+h*46,Y(91.3)),(100+h*51.3,Y(74.5))],GW)
        s+=pg([(100+h*53.2,Y(74)),(100+h*60.5,Y(52.7)),(100+h*65.6,Y(40)),(100+h*51.3,Y(74))],GW)
    for x in(-23.3,23.3):s+=stud(x,Y(90.8))
    o.append(f'<g>{s}</g>')
# eight-sided ring with gently curved sides: polished sloping edge, brushed flat top
C8=[(28.9,-69.9),(69.9,-28.9),(69.9,28.9),(28.9,69.9),(-28.9,69.9),(-69.9,28.9),(-69.9,-28.9),(-28.9,-69.9)]
D8=[(27.2,-65.1),(65.1,-27.2),(65.1,27.2),(27.2,65.1),(-27.2,65.1),(-65.1,27.2),(-65.1,-27.2),(-27.2,-65.1)]
def octa(Q,k):
    d=f'M{f(100+Q[0][0])} {f(140+Q[0][1])}'
    for i in range(8):
        a,b=Q[i],Q[(i+1)%8];m=((a[0]+b[0])/2,(a[1]+b[1])/2);l=(m[0]**2+m[1]**2)**.5;d+=f'Q{f(100+m[0]*k/l)} {f(140+m[1]*k/l)} {f(100+b[0])} {f(140+b[1])}'
    return d+'Z'
o.append(f'<path d="{octa(C8,75.4)}" fill="{GW}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
o.append(f'<path d="{octa(D8,70.1)}" fill="{GL}" stroke="{INK}" stroke-width="1" stroke-linejoin="round"/>')
o.append('<path d="'+''.join(f'M{f(100+a)} {f(140+b)}L{f(100+c)} {f(140+e)}' for (a,b),(c,e) in zip(D8,C8))+f'" fill="none" stroke="{INK}" stroke-width=".9"/>')
# eight six-sided white gold screws, each slot lying along the circle
for i in range(8):
    a=22.5+45*i;x,y=P(64.1,a)
    o.append(pg([(x+3.9*sin(D(a+60*k)),y-3.9*cos(D(a+60*k))) for k in range(6)],WG,f' stroke="{INK}" stroke-width="1" stroke-linejoin="round"'))
    o.append(f'<path d="M{f(x-3.1*cos(D(a)))} {f(y-3.1*sin(D(a)))}L{f(x+3.1*cos(D(a)))} {f(y+3.1*sin(D(a)))}" fill="none" stroke="{WGD}" stroke-width="1.2"/>')
# thin gold edge and blue dial with a pattern of small raised squares
o.append(f'<circle cx="100" cy="140" r="55.5" fill="{GW}" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="52.8" fill="{BL}" stroke="{GE}" stroke-width=".7"/>')
o.append('<defs><clipPath id="w107-c"><circle cx="100" cy="140" r="52.6"/></clipPath></defs>')
g=''.join(f'M48 {f(140+k*3.4+1.7)}H152M{f(100+k*3.4+1.7)} 88V192' for k in range(-15,15))
o.append(f'<path d="{g}" fill="none" stroke="{BLD}" stroke-width=".9" clip-path="url(#w107-c)"/>')
# minute lines at the edge
o.append('<path d="'+''.join('M%s %sL%s %s'%(*map(f,P(46.2,i*6)),*map(f,P(48.6,i*6))) for i in range(60) if i%5)+'" fill="none" stroke="#e9edf3" stroke-width=".5" stroke-linecap="butt"/>')
# raised gold bars with a glowing strip; two bars at 12, none at 3 where the date is
for h in range(12):
    if h==3:continue
    for off in((-1.55,1.55) if h==0 else (0,)):
        w=2.6 if h==0 else 2.8
        o.append(pg(pill(31.6,48.9,h*30,w,off),GL,f' stroke="{INK}" stroke-width=".5" stroke-linejoin="round"'))
        o.append(pg(pill(32.3,48.2,h*30,w-1.3,off),LU))
# date at 3: white figures on dark blue, sunk behind a sloping blue frame
o.append(f'<rect x="135.6" y="134.9" width="12.6" height="10.2" fill="#3f63a3" stroke="{BLD}" stroke-width=".5"/>')
o.append('<rect x="136.9" y="136" width="10" height="8" fill="#101d3a"/>')
o.append('<text x="141.9" y="142.6" font-size="7.2" fill="#f4f4f4">25</text>')
# lettering: a bar for the maker name, AUTOMATIC, a small gold block for the raised emblem above 6, SWISS MADE
o.append('<rect x="82.2" y="119.6" width="35.6" height="2.6" rx="1.3" fill="#c3cde0"/>')
o.append('<text x="100" y="126.8" font-size="2.7" letter-spacing=".3" fill="#e3e8f1">AUTOMATIC</text>')
o.append(f'<rect x="95.6" y="156.8" width="8.8" height="4.2" rx="1.2" fill="{GL}" stroke="{INK}" stroke-width=".4"/>')
o.append('<text x="93.2" y="184.6" font-size="2.2" fill="#e3e8f1">SWISS</text>')
o.append('<text x="106.8" y="184.6" font-size="2.2" fill="#e3e8f1">MADE</text>')
# hands: straight gold bars with round tips and a glowing strip, on a thin neck, no tails; no seconds hand
def hand(a,L,w):
    return pg(quad(0,6,a,1.1),GL,f' stroke="{INK}" stroke-width=".5"')+pg(pill(5,L,a,w),GL,f' stroke="{INK}" stroke-width=".6" stroke-linejoin="round"')+pg(pill(5.8,L-.8,a,w-1.4),LU)
o.append(hand(304.5,29.7,3.1));o.append(hand(50,46.8,2.8))
o.append(f'<circle cx="100" cy="140" r="3.2" fill="{GL}" stroke="{INK}" stroke-width=".7"/>')
o.append(f'<circle cx="100" cy="140" r="1.1" fill="{GE}"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
