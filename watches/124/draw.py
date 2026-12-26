# Blancpain Fifty Fathoms Bathyscaphe, early 34 mm hand-wound version without date: black dial, black turning ring. Writes front.svg.
# Measured on a straight dealer photo: the ring is the widest part, 34 mm = 132 units.
import os
from math import sin,cos,radians as D
INK='#15171c';M,ML,MD='#b9bdc0','#dcdfe1','#8f9498';S,SE,SH='#222326','#34363a','#0e0f10'
CR='#dccf9c';GO='#b39a52';W='#e9e7df'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w):
    dx,dy=cos(D(a))*w/2,sin(D(a))*w/2;a0,a1=P(r0,a),P(r1,a)
    return [(a0[0]-dx,a0[1]-dy),(a0[0]+dx,a0[1]+dy),(a1[0]+dx,a1[1]+dy),(a1[0]-dx,a1[1]-dy)]
o=[];IDX={}
# ---- black rubber strap with a woven pattern and diamond-shaped holes, 18 mm wide
for v in(-1,1):
    y0=-4 if v<0 else 194
    o.append(f'<rect x="65" y="{y0}" width="70" height="90" fill="{S}" stroke="{INK}" stroke-width="2"/>')
    o.append('<path d="'+''.join(f'M{x} {y0+1}V{y0+89}' for x in range(71,135,6))+''.join(f'M66 {y}H134' for y in range(y0+5,y0+90,6))+f'" fill="none" stroke="{SE}" stroke-width=".6"/>')
    ys=(30,14) if v<0 else (250,266)
    d=''.join(f'M{x} {y-3}l3 3-3 3-3-3z' for y,xs in((ys[0],(100,)),(ys[1],(88,112))) for x in xs)
    o.append(f'<path d="{d}" fill="{SH}" stroke="{INK}" stroke-width=".6"/>')
IDX['crown']=len(o)
# ---- crown: wide, flat and ridged, no guards
o.append(f'<rect x="164" y="134.5" width="4" height="11" fill="{MD}" stroke="{INK}" stroke-width="1.1"/>')
o.append(f'<rect x="166.6" y="130.6" width="6.4" height="18.8" rx="1.6" fill="{ML}" stroke="{INK}" stroke-width="1.7"/>')
o.append('<path d="'+''.join(f'M167.4 {f(y)}H172.2' for y in [132.8+2.06*i for i in range(8)])+'" fill="none" stroke="#5e6266" stroke-width=".8"/>')
IDX['case']=len(o)
# ---- case: narrower than the ring, with four straight lugs that spread towards the case; a long bevel on each outer edge
def lug(sx,sy):return [(sx*36.3,sy*40),(sx*36.3,sy*79),(sx*37.3,sy*80),(sx*42.4,sy*80),(sx*43.6,sy*78.8),(sx*56.5,sy*38),(sx*60,sy*20),(sx*40,sy*10)]
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
U=unary_union([Point(0,0).buffer(62,64)]+[Polygon(lug(sx,sy)) for sx in(-1,1) for sy in(-1,1)])
o.append(pg([(100+x,140+y) for x,y in list(U.simplify(.05).exterior.coords)[:-1]],M,f' stroke="{INK}" stroke-width="2" stroke-linejoin="round"'))
d=''.join(f'M{f(100+sx*40.6)} {f(140+sy*79.4)}L{f(100+sx*52.6)} {f(140+sy*41)}' for sx in(-1,1) for sy in(-1,1))
o.append(f'<path d="{d}" fill="none" stroke="{ML}" stroke-width="2.2"/>')
o.append(f'<path d="{d}" fill="none" stroke="#7d8286" stroke-width=".5" transform="translate(0 0)"/>')
IDX['ring']=len(o)
# ---- turning ring: finely milled steel edge, black insert with a triangle at 12, the numbers 15, 30, 45 and a line at the other steps
o.append(f'<circle cx="100" cy="140" r="66" fill="{ML}" stroke="{INK}" stroke-width="1.8"/>')
o.append('<path d="'+''.join(f'M{f(P(64.3,2.5*i)[0])} {f(P(64.3,2.5*i)[1])}L{f(P(65.6,2.5*i)[0])} {f(P(65.6,2.5*i)[1])}' for i in range(144))+'" fill="none" stroke="#6f7478" stroke-width=".5"/>')
o.append(f'<circle cx="100" cy="140" r="64" fill="#1c1c1e" stroke="{INK}" stroke-width="1"/>')
o.append(pg([P(62.4,-4.6),P(62.4,4.6),P(54.6,0)],CR))
for a in(30,60,120,150,210,240,300,330):o.append(pg(quad(55.4,61.6,a,1.3),W))
o.append(f'<text x="{f(P(58.4,90)[0])}" y="143.2" font-size="9" font-weight="bold" fill="{W}">15</text>')
o.append(f'<text x="{f(P(58.4,270)[0])}" y="143.2" font-size="9" font-weight="bold" fill="{W}">45</text>')
o.append(f'<text x="100" y="{f(140+58.4+3.2)}" font-size="9" font-weight="bold" fill="{W}" transform="rotate(180 100 {f(140+58.4)})">30</text>')
IDX['dial']=len(o)
# ---- domed plastic glass (dark edge), glossy black dial, fine minute track at the edge
o.append(f'<circle cx="100" cy="140" r="52.4" fill="#4b4d4f" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="48.6" fill="#161617" stroke="{INK}" stroke-width=".8"/>')
o.append('<path d="'+''.join(f'M{f(P(44.8 if i%5 else 43.8,6*i)[0])} {f(P(44.8 if i%5 else 43.8,6*i)[1])}L{f(P(47.2,6*i)[0])} {f(P(47.2,6*i)[1])}' for i in range(60))+f'" fill="none" stroke="{W}" stroke-width=".45"/>')
IDX['markers']=len(o)
# markers: a large 12, triangles at 3, 6 and 9 that point to the centre, round dots with a gold rim at the other hours
o.append(f'<text x="100" y="109.4" font-size="15.4" font-weight="bold" fill="{CR}" stroke="{GO}" stroke-width=".5">12</text>')
for a in(90,180,270):o.append(pg([P(29.4,a)]+[(P(43.2,a)[0]+k*cos(D(a)),P(43.2,a)[1]+k*sin(D(a))) for k in(-5.4,5.4)],CR,f' stroke="{GO}" stroke-width=".6" stroke-linejoin="round"'))
for h in(1,2,4,5,7,8,10,11):
    x,y=P(37,30*h);o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.7" fill="{CR}" stroke="{GO}" stroke-width=".8"/>')
IDX['text']=len(o)
# lettering: model name above the centre and maker name below as bars; the small word BREVET (patent) stays
o.append('<rect x="85" y="118.4" width="30" height="2.2" rx="1.1" fill="#b9b7b0"/>')
o.append(f'<text x="100" y="158.2" font-size="2.9" letter-spacing=".5" fill="#cfcdc6">BREVET</text>')
o.append('<rect x="87" y="160.2" width="26" height="2.6" rx="1.3" fill="#b9b7b0"/>')
IDX['hands']=len(o)
def hand(a,pts,fill,st=INK,sw=.6):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
HA,MA,SA=303,53,216
# broad lance hands: thin stem, wide glowing blade, sharp point
o.append(hand(HA,[(-.7,2),(-.7,10),(-2.3,13.5),(-2.1,24),(0,30.8),(2.1,24),(2.3,13.5),(.7,10),(.7,2)],'#2a2b2d','#c9c6ba',.7))
o.append(hand(HA,[(-1.4,14.2),(-1.3,23.6),(0,28),(1.3,23.6),(1.4,14.2)],CR,'none',0))
o.append(hand(MA,[(-.7,2),(-.7,13),(-1.9,17),(-1.7,35),(0,42.6),(1.7,35),(1.9,17),(.7,13),(.7,2)],'#2a2b2d','#c9c6ba',.7))
o.append(hand(MA,[(-1.1,17.6),(-1,34.6),(0,39.6),(1,34.6),(1.1,17.6)],CR,'none',0))
# seconds hand: thin, with a small glowing arrowhead at the tip
o.append(hand(SA,[(-.3,-7),(-.3,38),(.3,38),(.3,-7)],'#cfcdc6','#77796f',.3))
o.append(hand(SA,[(-1.5,37.6),(0,42.8),(1.5,37.6)],CR,GO,.4))
o.append(f'<circle cx="100" cy="140" r="3" fill="#c9cbcc" stroke="{INK}" stroke-width=".8"/>')
o.append('<circle cx="100" cy="140" r="1.1" fill="#5c5f63"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements',IDX)
