# TAG Heuer Formula 1, first plastic and fibreglass series, ref. 383.513: black case and ring, black dial with a red ring. Writes front.svg.
# Measured on straight photos of two early watches (one dated April 1987 by its seller): case 34 mm = 132 units.
import os
from math import sin,cos,radians as D,pi
INK='#15171c';K,KL,KD,KE='#2b2d31','#3d4046','#1d1e21','#565a61';S,SE='#232427','#3a3c41'
ST,STL='#b9bdc0','#dcdfe1';RED='#c9242c';LU='#e9e6b4';W='#f1f1ec'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w):
    dx,dy=cos(D(a))*w/2,sin(D(a))*w/2;a0,a1=P(r0,a),P(r1,a)
    return [(a0[0]-dx,a0[1]-dy),(a0[0]+dx,a0[1]+dy),(a1[0]+dx,a1[1]+dy),(a1[0]-dx,a1[1]-dy)]
def txt(s,r,a,size,fill,rot,w='bold'):
    x,y=P(r,a);return f'<text x="{f(x)}" y="{f(y+size*.36)}" font-size="{size}" font-weight="{w}" fill="{fill}" transform="rotate({f(rot)} {f(x)} {f(y)})">{s}</text>'
o=[];IDX={}
# ---- black rubber strap: a plain neck beside the case, then a wider raised panel with a cross groove; it runs under the hooded case ends
for v in(-1,1):
    Y=lambda d:140+v*d
    o.append(pg([(66,Y(66)),(66,Y(79)),(63,Y(80)),(63,Y(144)),(137,Y(144)),(137,Y(80)),(134,Y(79)),(134,Y(66))],S,f' stroke="{INK}" stroke-width="2" stroke-linejoin="round"'))
    o.append(f'<path d="M66 {f(Y(79))}H134M64 {f(Y(98))}H136M64 {f(Y(102))}H136" fill="none" stroke="{SE}" stroke-width="1.3"/>')
IDX['crown']=len(o)
# ---- steel crown at 3 between two plastic guards
o.append(f'<rect x="164" y="136" width="5" height="8" fill="#8f9498" stroke="{INK}" stroke-width="1.1"/>')
o.append(f'<rect x="166.8" y="131.6" width="10.9" height="16.8" rx="2.2" fill="{STL}" stroke="{INK}" stroke-width="1.7"/>')
o.append('<path d="'+''.join(f'M167.8 {f(y)}H176.7' for y in [133.8+2.07*i for i in range(7)])+'" fill="none" stroke="#5e6266" stroke-width=".8"/>')
IDX['case']=len(o)
# ---- case: black, taller than wide, flat hooded ends that cover the strap, a bulge on the right that guards the crown
up=[(0,-75.5),(33.5,-75.5),(39,-71),(45.4,-62),(47.4,-58.5),(47.2,-54),(48.4,-51),(51.3,-45),(55.6,-37),(60,-29),(63.4,-20),(65.5,-10)]
half=up+[(66.1,0)]+[(x,-y) for x,y in up[::-1]]
right=up[:-2]+[(62.4,-22.6),(66.4,-20),(69.8,-18),(71.6,-14),(72.4,-10.4),(66.4,-9.4),(66.4,9.4),(72.4,10.4),(71.6,14),(69.8,18),(66.4,20),(62.4,22.6)]+[(x,-y) for x,y in up[:-2][::-1]]
out=right+[(-x,y) for x,y in half[::-1]]
o.append(pg([(100+x,140+y) for x,y in out],K,f' stroke="{INK}" stroke-width="2" stroke-linejoin="round"'))
o.append(f'<path d="M66 69.5H134" fill="none" stroke="{KE}" stroke-width=".8"/>')     # soft edge where the flat ends begin
o.append('<rect x="76" y="205.6" width="48" height="4" rx="2" fill="#44474d"/>')                   # raised model name on the lower end, as a plain bar
IDX['ring']=len(o)
# ---- turning ring: black, with twelve raised blocks and a dip between each pair
N=240;pts=[]
for i in range(N):
    a=360*i/N;k=((a+15)%30)-15            # distance in degrees from the nearest block centre
    r=62.4 if abs(k)<11 else 62.4-3.4*min(1,(abs(k)-11)/2.2)
    pts.append(P(r,a))
o.append(pg(pts,KL,f' stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"'))
o.append(f'<circle cx="100" cy="140" r="52.8" fill="{K}" stroke="{KD}" stroke-width=".8"/>')
o.append('<path d="'+''.join(f'M{f(P(53.4,a)[0])} {f(P(53.4,a)[1])}L{f(P(57.6,a)[0])} {f(P(57.6,a)[1])}' for a in [15+30*i for i in range(12)])+f'" fill="none" stroke="{KD}" stroke-width="2.6"/>')
for i in range(1,12):o.append(txt(5*i,57.1,30*i,9.2,W,30*i))
o.append(pg([P(61.2,-6.4),P(61.2,6.4),P(52.8,0)],'#c5c8ca',f' stroke="{INK}" stroke-width=".7" stroke-linejoin="round"'))
o.append(f'<circle cx="100" cy="82" r="2.3" fill="{LU}" stroke="#7a7d80" stroke-width=".4"/>')
d=''.join(f'<circle cx="{f(P(50,6*i)[0])}" cy="{f(P(50,6*i)[1])}" r=".85"/>' for i in range(60) if i%5)
o.append(f'<g fill="{W}">{d}</g>')
for i in range(12):o.append(pg(quad(48.8,51.2,30*i,3.8),W))
IDX['dial']=len(o)
# ---- steel inner edge, flat glass, black dial with a red ring
o.append(f'<circle cx="100" cy="140" r="46.6" fill="#a9adb0" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="43.4" fill="#1b1b1d" stroke="{INK}" stroke-width=".8"/>')
o.append(f'<circle cx="100" cy="140" r="38.2" fill="none" stroke="{RED}" stroke-width="3.8"/>')
d=''.join(f'<circle cx="{f(P(38.2,6*i)[0])}" cy="{f(P(38.2,6*i)[1])}" r=".5"/>' for i in range(60) if i%5)
o.append(f'<g fill="{W}">{d}</g>')
o.append('<path d="'+''.join(f'M{f(P(36.3,30*i)[0])} {f(P(36.3,30*i)[1])}L{f(P(40.1,30*i)[0])} {f(P(40.1,30*i)[1])}' for i in range(12))+f'" fill="none" stroke="{W}" stroke-width=".8"/>')
# markers: round glowing dots; at 12, 6 and 9 a short bar and a block behind it (together emblem-shaped on the watch), which cut into the red ring; date at 3
IDX['markers']=len(o)
for h in(1,2,4,5,7,8,10,11):
    x,y=P(31.2,30*h);o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="3.5" fill="{LU}" stroke="#8d8f7a" stroke-width=".5"/>')
for a in(0,180,270):
    o.append('<g>'+pg(quad(26,38.2,a,9.8),'#1b1b1d')+pg(quad(26.8,33.4,a,8.2),LU,' stroke="#8d8f7a" stroke-width=".5"')+pg(quad(34.6,37.4,a,8.2),LU,' stroke="#8d8f7a" stroke-width=".5"')+'</g>')
o.append(f'<rect x="128" y="134.4" width="14.2" height="11.2" fill="#1b1b1d" stroke="{W}" stroke-width=".7"/>')
o.append(f'<rect x="130.5" y="136.8" width="9.2" height="6.4" fill="#fafaf6" stroke="#8d8f7a" stroke-width=".3"/>')
o.append(f'<text x="135.1" y="142.3" font-size="6.2" fill="{INK}">1</text>')
# lettering: two bars for the emblem under 12, three lines of words above 6
IDX['text']=len(o)
o.append('<rect x="92.8" y="118.4" width="14.4" height="2.6" rx="1.3" fill="#d9d9d4"/>')
o.append('<rect x="93.6" y="122.6" width="12.8" height="2.6" rx="1.3" fill="#d9d9d4"/>')
for s,y in(('PROFESSIONAL',154.4),('200 METERS',158),('QUARTZ',161.6)):o.append(f'<text x="100" y="{y}" font-size="3.1" font-weight="bold" fill="{W}">{s}</text>')
IDX['hands']=len(o)
def hand(a,pts,fill,st='#8d8f7a',sw=.6):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
HA,MA,SA=305,52,252
# hour hand: short, with a circle split in three near the tip
o.append(hand(HA,[(-1.2,2),(-1.2,11.6),(1.2,11.6),(1.2,2)],LU))
hx,hy=P(14.8,HA);o.append(f'<circle cx="{f(hx)}" cy="{f(hy)}" r="4.4" fill="{LU}" stroke="#8d8f7a" stroke-width=".6"/>')
o.append('<path d="'+''.join(f'M{f(hx)} {f(hy)}L{f(hx+4.4*sin(D(HA+k)))} {f(hy-4.4*cos(D(HA+k)))}' for k in(180,60,300))+'" fill="none" stroke="#6f715f" stroke-width=".7"/>')
o.append(hand(HA,[(-1.6,18.8),(0,22.8),(1.6,18.8)],LU))
# minute hand: long, widening slightly, with a point
o.append(hand(MA,[(-1.1,2),(-1.45,32.6),(0,35.5),(1.45,32.6),(1.1,2)],LU))
# seconds hand: thin, with a glowing dot near the tip
o.append(hand(SA,[(-.85,-17.6),(-.8,0),(-.3,3),(-.3,39.6),(.3,39.6),(.3,3),(.8,0),(.85,-17.6)],'#e3e1c4','#8d8f7a',.3))
sx,sy=P(29.9,SA);o.append(f'<circle cx="{f(sx)}" cy="{f(sy)}" r="2.8" fill="{LU}" stroke="#8d8f7a" stroke-width=".5"/>')
o.append(f'<circle cx="100" cy="140" r="3.3" fill="#d9d7b8" stroke="#77796a" stroke-width=".7"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements',IDX)
