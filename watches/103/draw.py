# Rolex Yacht-Master ref. 16622: steel, sandblasted platinum ring with raised polished numerals, platinum dial, red seconds hand. Writes front.svg.
# Case 40 mm = 144 units. Measured on two straight dealer photos (European Watch Company no. 69621, Bob's Watches item 189797).
# Counted on both: 60 scallops on the ring edge, one at every minute; minute lines only at 2-4, 6-8 and 12-14.
# Element order matters for model.py: 0 and 1 bracelet halves (groups), 2 crown guards, 3-4 crown, 5 case, 6 ring teeth, 7.. ring print, glass, dial, hands.
import os
from math import sin,cos,radians as D
INK='#15171c';M,ML,MD,DK='#b4b7ba','#d6d8da','#84888d','#5c6066'
PT,PL,PD='#c8cbcc','#eef0f1','#8d9196';DI='#d3d4d3';LU='#f5f5ef';RED='#cf2a27'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a,cx=100,cy=140:(cx+r*sin(D(a)),cy-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w):
    dx,dy=cos(D(a))*w/2,sin(D(a))*w/2;a0,a1=P(r0,a),P(r1,a)
    return [(a0[0]-dx,a0[1]-dy),(a0[0]+dx,a0[1]+dy),(a1[0]+dx,a1[1]+dy),(a1[0]-dx,a1[1]-dy)]
o=[]
# bracelet: three rows, brushed outer links and polished centre links, a third of a link out of step; solid end link between the lugs
hw=lambda d:36.7-(d-85)*.05
def half(v):
    y=lambda d:f(140+v*d);g=''
    g+=f'<path d="M{f(100-hw(85))} {y(85)}H{f(100+hw(85))}L{f(100+hw(146))} {y(146)}H{f(100-hw(146))}Z" fill="{M}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
    g+=f'<path d="M{f(100-hw(115))} {y(115)}H{f(100+hw(115))}" fill="none" stroke="{INK}" stroke-width="1.2"/>'
    for a,b in((94.5,124.5),(124.5,154.5)):g+=f'<path d="M83.6 {y(a)}H116.4V{y(b)}H83.6Z" fill="{ML}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'
    g+=f'<path d="M63.3 {y(55)}H136.7V{y(85)}H63.3Z" fill="{M}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'       # end link
    g+=f'<path d="M83.6 {y(55)}H116.4V{y(94.5)}H83.6Z" fill="{ML}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'     # its raised centre
    # lugs
    for h in(-1,1):
        x=lambda q:f(100+h*q)
        g+=f'<path d="M{x(36.7)} {y(52)}V{y(83.2)}Q{x(36.7)} {y(85)} {x(39)} {y(85)}H{x(43.4)}Q{x(46.2)} {y(85)} {x(46.7)} {y(82)}C{x(49.6)} {y(63)} {x(58)} {y(44)} {x(67)} {y(27)}L{x(58)} {y(22)}Z" fill="{M}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
        g+=f'<path d="M{x(43.9)} {y(82)}C{x(46.8)} {y(63)} {x(55)} {y(46)} {x(62.4)} {y(31.4)}" fill="none" stroke="{ML if h<0 else MD}" stroke-width="1.3"/>'
    return '<g>'+g+'</g>'
o.append(half(-1));o.append(half(1))
# crown guards and crown
o.append(f'<path d="M156 93L165 104.5L174.5 114.6Q179.4 119.2 179.9 126.2L174 128V152L179.9 153.8Q179.4 160.8 174.5 165.4L165 175.5L156 187Z" fill="{M}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')
o.append(f'<rect x="173" y="127.8" width="13.4" height="24.4" rx="2" fill="{ML}" stroke="{INK}" stroke-width="1.7"/>')
o.append('<path d="'+''.join(f'M174.2 {f(q)}H185.6' for q in [130.3+2.77*i for i in range(8)])+f'" fill="none" stroke="#4c5056" stroke-width="1.1"/>')
# case under the ring
o.append(f'<circle cx="100" cy="140" r="70.6" fill="{M}" stroke="{INK}" stroke-width="1.8"/>')
# turning ring: coarse rounded teeth on the edge
n=60;pts=[]
for i in range(n):
    a=i*360/n
    for da,r in((-1.5,69.8),(0,69.2),(1.5,69.8),(2.2,71.4),(2.5,72.4),(3.5,72.4),(3.8,71.4)):pts.append(P(r,a+da))
o.append(pg(pts,ML,f' stroke="{INK}" stroke-width="1.1" stroke-linejoin="round"'))
# sandblasted platinum face with raised, polished marks: triangle at 12, numerals 10 to 50, broad bars, minute lines at 2-4, 6-8 and 12-14
o.append(f'<circle cx="100" cy="140" r="68.1" fill="{PT}" stroke="{PD}" stroke-width=".6"/>')
o.append(pg([(88.8,73.9),(94.4,73.2),(100,73),(105.6,73.2),(111.2,73.9),(100,83.6)],PL,f' stroke="{PD}" stroke-width=".8" stroke-linejoin="round"'))
d=''
for a in(30,90,150,210,270,330):q=quad(57.6,67,a,4);d+='M'+'L'.join(f'{f(x)} {f(y)}' for x,y in q)+'Z'
for m in(2,3,4,6,7,8,12,13,14):q=quad(57.6,62.6,m*6,2.3);d+='M'+'L'.join(f'{f(x)} {f(y)}' for x,y in q)+'Z'
o.append(f'<path d="{d}" fill="{PL}" stroke="{PD}" stroke-width=".6" stroke-linejoin="round"/>')
# broad, square numerals: every figure turns with the ring on its own
DG={'0':'M-2.4 -3.8H2.4Q4.5 -3.8 4.5 -1.7V1.7Q4.5 3.8 2.4 3.8H-2.4Q-4.5 3.8 -4.5 1.7V-1.7Q-4.5 -3.8 -2.4 -3.8Z','1':'M-2.4 -1.7L1.3 -3.8V4.9',
 '2':'M-4.4 -1.5Q-4.4 -3.8 -2.4 -3.8H2.4Q4.4 -3.8 4.4 -1.9Q4.4 0 2.4 .3L-2.4 1Q-4.4 1.4 -4.4 3.8H5.4','3':'M-4.4 -3.8H2.4Q4.3 -3.8 4.3 -1.9Q4.3 0 2.4 0H-1.6M2.4 0Q4.5 0 4.5 1.9Q4.5 3.8 2.4 3.8H-2.6Q-4.5 3.8 -4.5 1.6',
 '4':'M2.2 4.9V-3.8H.4L-4.6 2.1H5.2','5':'M4.8 -3.8H-3.8V-.7H2.4Q4.5 -.7 4.5 1.5Q4.5 3.8 2.4 3.8H-2.6Q-4.5 3.8 -4.5 2'}
g=''
for k in range(1,6):
    for ch,da in((str(k),-6.2 if k>1 else -5.6),('0',6.2 if k>1 else 4.6)):
        a=k*60+da;x,y=P(62.3,a);t=f'transform="translate({f(x)} {f(y)}) rotate({f(a)})"'
        g+=f'<path d="{DG[ch]}" stroke="{PD}" stroke-width="3" {t}/><path d="{DG[ch]}" stroke="{PL}" stroke-width="2" {t}/>'
o.append(f'<g fill="none" stroke-linejoin="round">{g}</g>')
# glass edge, sloping steel inner wall, platinum dial
o.append(f'<circle cx="100" cy="140" r="56" fill="#e7ecef" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="53" fill="#aeb2b6" stroke="{PD}" stroke-width=".6"/>')
o.append(f'<circle cx="100" cy="140" r="49.6" fill="{DI}" stroke="{INK}" stroke-width=".8"/>')
d1=d5=''
for i in range(60):
    (x0,y0),(x1,y1)=P(45.4 if i%5==0 else 46.3,i*6),P(48.8,i*6)
    if i%5==0:d5+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
    else:d1+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
o.append(f'<path d="{d1}" fill="none" stroke="{INK}" stroke-width=".5"/>')
o.append(f'<path d="{d5}" fill="none" stroke="{INK}" stroke-width=".8"/>')
# hour markers with a thin metal frame: dots, a triangle at 12, bars at 6 and 9, the date at 3
FR='#7f8489'
for a in(30,60,120,150,210,240,300,330):
    x,y=P(41,a);o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="3.9" fill="{LU}" stroke="{FR}" stroke-width="1"/>')
o.append(pg([(93.9,95.6),(106.1,95.6),(100,109.6)],LU,f' stroke="{FR}" stroke-width="1" stroke-linejoin="round"'))
o.append(pg(quad(30,44.6,180,5.4),LU,f' stroke="{FR}" stroke-width="1"'))
o.append(pg(quad(30,44.6,270,5.4),LU,f' stroke="{FR}" stroke-width="1"'))
# date under a raised magnifier: the lens outline and the enlarged date
o.append(f'<rect x="120.6" y="129.8" width="25" height="20.4" rx="6.4" fill="#dfe1e1" stroke="#f6f8f9" stroke-width="1.3"/>')
o.append(f'<rect x="124.2" y="134.7" width="17.8" height="10.6" rx="1" fill="#fafaf7" stroke="{FR}" stroke-width=".7"/>')
o.append(f'<text x="132.8" y="143.8" font-size="10.6" fill="{INK}">2</text>')
# lettering as plain bars: emblem, maker, one fine line; model name in red, two fine lines
o.append('<rect x="97.3" y="113.4" width="5.4" height="1.8" rx=".9" fill="#8e9092"/>')
o.append('<rect x="86.7" y="120.3" width="26.6" height="2.6" rx="1.3" fill="#77797c"/>')
o.append('<rect x="80" y="125.7" width="40" height="1.2" rx=".6" fill="#8e9092"/>')
o.append('<rect x="85.3" y="156" width="29.4" height="1.9" rx=".95" fill="#c4605a"/>')
o.append('<rect x="80.2" y="159.8" width="39.6" height="1.2" rx=".6" fill="#8e9092"/>')
o.append('<rect x="85.3" y="163.2" width="29.4" height="1.2" rx=".6" fill="#8e9092"/>')
# hands: hour hand with the three-part circle, pointed minute hand, red seconds hand with a ring and a red dot on its tail
HA,MA,SA=305,60,222
o.append(f'<g transform="rotate({HA} 100 140)"><rect x="98.4" y="124.6" width="3.2" height="14.4" fill="#e3e5e6" stroke="{INK}" stroke-width=".6"/><path d="M97.6 117.2L102.4 117.2L100 111.6Z" fill="{LU}" stroke="{INK}" stroke-width=".7" stroke-linejoin="round"/><circle cx="100" cy="121.3" r="4.6" fill="{LU}" stroke="{INK}" stroke-width=".8"/><path d="M100 121.3V117M100 121.3L96.2 123.6M100 121.3L103.8 123.6" fill="none" stroke="{INK}" stroke-width=".8"/><rect x="99.2" y="127" width="1.6" height="9" fill="{LU}"/></g>')
def hand(a,pts,fill,st=INK,sw=.6):
    c,s_=cos(D(a-90)),sin(D(a-90));return pg([(100+x*c-r*s_,140+x*s_+r*c) for r,x in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
sym=lambda L:L+[(-r,x) for r,x in L[::-1]]
o.append(hand(MA,sym([(1.8,0),(1.8,36.6),(0,42.7)]),'#e3e5e6'))
o.append(hand(MA,sym([(.85,6),(.85,36.6),(0,39.8)]),LU,'none',0))
(x0,y0),(x1,y1)=P(-17.3,SA),P(47.5,SA);o.append(f'<path d="M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}" fill="none" stroke="{RED}" stroke-width=".9"/>')
x,y=P(26.6,SA);o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.3" fill="{LU}" stroke="{RED}" stroke-width=".9"/>')
x,y=P(-17.3,SA);o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="1.8" fill="{RED}"/>')
o.append(f'<circle cx="100" cy="140" r="3.4" fill="#e3e5e6" stroke="{INK}" stroke-width=".8"/>')
o.append('<circle cx="100" cy="140" r="1" fill="#84888d"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
