# IWC Ingenieur SL ref. 1832 "Jumbo", 1976, steel, black dial. Writes front.svg.
# Case 40 mm = 144 units, so 1 mm = 3.6 units. Measured on the straight dealer photos of European Watch Company no. 67435.
# Element order matters for model.py: 0-5 bracelet, 6-8 crown, 9 case, 10.. ring, recesses, dial, markers, hands.
import os
from math import sin,cos,radians as D
INK='#15171c';ST,SL,SD,SW,LIN='#bdc2c6','#d3d6d9','#9da3a9','#eceef0','#6f757b'
BK,B2='#17181b','#2d2f34';LU,FR='#f6f6f1','#d7dadd';TX='#a5a6a6'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w):
    dx,dy=cos(D(a))*w/2,sin(D(a))*w/2;a0,a1=P(r0,a),P(r1,a)
    return [(a0[0]-dx,a0[1]-dy),(a0[0]+dx,a0[1]+dy),(a1[0]+dx,a1[1]+dy),(a1[0]-dx,a1[1]-dy)]
o=[]
# bracelet: wide H-shaped links across the full width, with a small rounded link in the middle of every joint
hw=lambda d:50.5-(d-68)*.05          # half width, narrowing slowly away from the case
for v in(-1,1):
    Y=lambda d:140+v*d
    o.append(pg([(100-hw(64),Y(64)),(100+hw(64),Y(64)),(100+hw(144),Y(144)),(100-hw(144),Y(144))],ST,f' stroke="{INK}" stroke-width="2"'))
    d=''.join(f'M{f(100-hw(j))} {f(Y(j))}H{f(100+hw(j))}' for j in(102.3,133.3))
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.3"/>')
    d=''
    for j in(71.3,102.3,133.3):
        a,b=Y(j-9.5),Y(j+9.5);y0,y1=min(a,b),max(a,b)
        d+=f'M77 {f(y0+2.5)}Q77 {f(y0)} 79.5 {f(y0)}H120.5Q123 {f(y0)} 123 {f(y0+2.5)}V{f(y1-2.5)}Q123 {f(y1)} 120.5 {f(y1)}H79.5Q77 {f(y1)} 77 {f(y1-2.5)}Z'
    o.append(f'<path d="{d}" fill="{SL}" stroke="{INK}" stroke-width="1.3"/>')
# crown: large and ridged, no guards
o.append(f'<rect x="170" y="134.5" width="4.5" height="11" fill="{SD}" stroke="{INK}" stroke-width="1.3"/>')
o.append(f'<rect x="173.6" y="129.7" width="10.9" height="20.6" rx="2.4" fill="{SL}" stroke="{INK}" stroke-width="1.8"/>')
o.append('<path d="'+''.join(f'M174.6 {f(y)}H183.5' for y in [132.5+2.5*i for i in range(7)])+f'" fill="none" stroke="{LIN}" stroke-width=".9"/>')
# case: barrel shape with a flat top and bottom, straight slanted flanks that round over at the sides
o.append(f'<path d="M48 72.2 H152 L161.5 98 L166.5 112 Q170.5 123.5 172 140 Q170.5 156.5 166.5 168 L161.5 182 L152 207.8 H48 L38.5 182 L33.5 168 Q29.5 156.5 28 140 Q29.5 123.5 33.5 112 L38.5 98 Z" fill="{ST}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
# ring: round, screwed on, polished outer slope and brushed flat top
o.append(f'<circle cx="100" cy="140" r="67.4" fill="{SW}" stroke="{INK}" stroke-width="1.8"/>')
o.append(f'<circle cx="100" cy="140" r="64.2" fill="{SL}" stroke="{LIN}" stroke-width=".8"/>')
# five small round recesses for the tool, evenly spaced, not lined up with the hours
for k in range(5):
    x,y=P(60,25+72*k)
    o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.3" fill="#62676d" stroke="{INK}" stroke-width=".9"/>')
# dial: black, covered with a fine pattern of small squares like graph paper
o.append(f'<circle cx="100" cy="140" r="51.5" fill="{BK}" stroke="none"/>')
q=3.6;d=''
for i in range(-15,15):
    for j in range(-15,15):
        if (i+j)%2:continue
        x,y=i*q,j*q
        if (x+q/2)**2+(y+q/2)**2<50.6**2:d+=f'M{f(100+x)} {f(140+y)}h{q}v{q}h-{q}z'
o.append(f'<path d="{d}" fill="{B2}" stroke="none"/>')
o.append(f'<circle cx="100" cy="140" r="51.6" fill="none" stroke="#8b9096" stroke-width="2.2"/>')
o.append(f'<circle cx="100" cy="140" r="52.8" fill="none" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="50.4" fill="none" stroke="{INK}" stroke-width=".8"/>')
# minute track: short white lines at the edge
d=''
for i in range(60):
    (x0,y0),(x1,y1)=P(46.4 if i%5 else 45.6,i*6),P(49.3,i*6);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
o.append(f'<path d="{d}" fill="none" stroke="#e9eaea" stroke-width=".7"/>')
# hour markers: slim steel bars with a white filling; a plain steel block at 12 where the emblem sits; a stub beside the date
for h in range(1,12):
    a=h*30
    if h==3:
        o.append(pg(quad(41.4,44.8,a,2.4),FR,' stroke="#8b9096" stroke-width=".4"'));continue
    q4=quad(34.2,44.8,a,2.4);tip=P(31.9,a)
    o.append(pg([q4[0],tip,q4[1],q4[2],q4[3]],FR,' stroke="#8b9096" stroke-width=".4"'))
    o.append(pg(quad(35,43.8,a,1.1),LU))
o.append(f'<rect x="94.6" y="97.2" width="10.8" height="6.2" rx=".6" fill="{FR}" stroke="#8b9096" stroke-width=".4"/>')
# date window at 3
o.append('<rect x="129.4" y="135.8" width="9.6" height="8.4" fill="#111214" stroke="#c9cdd0" stroke-width=".7"/>')
o.append(f'<text x="134.2" y="142.8" font-size="7.6" font-weight="bold" fill="#f4f4f1">3</text>')
# lettering as plain bars: two lines under 12, two lines above 6
for x,y,w,h in((82.5,117.9,35,2.2),(91.5,122.6,17,1.2),(89,157.5,22,2.2),(96,162.6,8,1.6)):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{TX}"/>')
# hands: plain steel bars with a white strip, thin steel seconds needle
def hand(a,pts,fill,st='#5d6267',sw=.6):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
HA,MA,SA=304,48,222
for a,L,w in((HA,30.5,1.8),(MA,42.6,1.6)):
    o.append(hand(a,[(-w,-5),(-w,L-4.5),(0,L),(w,L-4.5),(w,-5)],FR))
    o.append(hand(a,[(-w+.9,7),(-w+.9,L-5.2),(0,L-2.6),(w-.9,L-5.2),(w-.9,7)],LU,'none',0))
o.append(hand(SA,[(-1.2,-14),(-1.2,-2),(-.4,0),(-.4,47.5),(.4,47.5),(.4,0),(1.2,-2),(1.2,-14)],'#e3e5e6','#5d6267',.3))
o.append(f'<circle cx="100" cy="140" r="3" fill="#e3e5e6" stroke="{INK}" stroke-width=".8"/>')
o.append('<circle cx="100" cy="140" r="1" fill="#7d8286"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements; ring starts at 10')
