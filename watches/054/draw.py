# First Grand Seiko (calibre 3180, case J14070), gold-filled, dial with carved name and star. Writes front.svg.
# Case 35 mm = 138 units, so 1 mm = 3.94 units. Measured on a straight dealer photo (Time Anagram 23895) and the Phillips photos.
# Element order matters for model.py: 0-5 strap, 6-8 crown, 9 case outline with lugs, 10 lug facets, 11 case circle, 12.. ring, glass edge, dial, hands.
import os,random
from math import sin,cos,pi,radians as D
INK='#15171c';G,GL,GD,GE='#d7b15c','#edd391','#b08a3c','#8f6d2a'
S,SE,SG,ST='#6f4a33','#553726','#5d3d2a','#8a5f46'
DIAL,DK='#ebe7db','#3d3a35'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w,off=0):
    dx,dy=cos(D(a)),sin(D(a));a0,a1=P(r0,a),P(r1,a);l,r=off-w/2,off+w/2
    return [(a0[0]+dx*l,a0[1]+dy*l),(a0[0]+dx*r,a0[1]+dy*r),(a1[0]+dx*r,a1[1]+dy*r),(a1[0]+dx*l,a1[1]+dy*l)]
o=[];random.seed(54)
# strap: brown grained leather, 18 mm between the lugs, one short stitch across each corner near the case
for v,y0,y1 in((-1,-3,74),(1,206,283)):
    o.append(f'<rect x="64.5" y="{y0}" width="71" height="{y1-y0}" fill="{S}" stroke="{INK}" stroke-width="2"/>')
    d=''
    for i in range(150):
        x,y=random.uniform(67.5,132.5),random.uniform(y0+2,y1-2);d+=f'M{f(x)} {f(y)}h1.1'
    o.append(f'<path d="{d}" fill="none" stroke="{SG}" stroke-width=".7"/>')
    ye=y1-13 if v<0 else y0+13
    o.append(f'<path d="M69.5 {f(ye-3*v)}V{f(ye+4*v)}M130.5 {f(ye-3*v)}V{f(ye+4*v)}" fill="none" stroke="{ST}" stroke-width="1.1" stroke-linecap="butt"/>')
# crown: small, round and ridged, no guards
o.append(f'<rect x="168" y="136" width="3" height="8" fill="{GD}" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<path d="M170.5 132.2H174.5Q178.6 133.2 178.6 140Q178.6 146.8 174.5 147.8H170.5Z" fill="{GL}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')
o.append('<path d="'+''.join(f'M171.3 {f(y)}H{f(176.2 if abs(y-140)>5 else 177.6)}' for y in [133.9+2.05*i for i in range(7)])+f'" fill="none" stroke="{GE}" stroke-width=".8"/>')
# case with four short, thick lugs
lug='M53.5 57.6 Q53.3 55.5 55.3 55.5 H62.6 Q64.5 55.5 64.5 57.5 V84 C78 73 122 73 135.5 84 V57.5 Q135.5 55.5 137.4 55.5 H144.7 Q146.7 55.5 146.5 57.6 C146.8 70 147.5 82 149 92'
low='V188 C147.5 198 146.8 210 146.5 222.4 Q146.7 224.5 144.7 224.5 H137.4 Q135.5 224.5 135.5 222.5 V196 C122 207 78 207 64.5 196 V222.5 Q64.5 224.5 62.6 224.5 H55.3 Q53.3 224.5 53.5 222.4 C53.2 210 52.5 198 51 188 V92 C52.5 82 53.2 70 53.5 57.6Z'
o.append(f'<path d="{lug} {low}" fill="{G}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
# the polished facet along the inner edge of each lug
o.append(f'<path d="M61.2 58V80M138.8 58V80M61.2 222V200M138.8 222V200" fill="none" stroke="{GL}" stroke-width="1.6" stroke-linecap="butt"/>')
o.append(f'<circle cx="100" cy="140" r="69" fill="{G}" stroke="{INK}" stroke-width="2"/>')
# slim sloping gold ring, pale edge of the domed plastic glass, silver-white dial
o.append(f'<circle cx="100" cy="140" r="67" fill="{GL}" stroke="{GE}" stroke-width=".7"/>')
o.append(f'<circle cx="100" cy="140" r="64.4" fill="#d9dad6" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="62.6" fill="{DIAL}" stroke="#8d8a82" stroke-width=".7"/>')
# minute track: very fine short lines at the edge
d=''
for i in range(60):
    if i%5==0:continue
    (x0,y0),(x1,y1)=P(59.9,i*6),P(61.3,i*6);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
o.append(f'<path d="{d}" fill="none" stroke="{DK}" stroke-width=".6"/>')
# raised gold bars with grooves along their length: a double-width bar at 12, single bars elsewhere
for h in range(12):
    a=h*30;w=7.2 if h==0 else 3.6;n=3 if h==0 else 2
    o.append(pg(quad(42,58.6,a,w),G,f' stroke="{GE}" stroke-width=".6" stroke-linejoin="round"'))
    for k in range(n):
        if k%2==0:o.append(pg(quad(42.5,58.1,a,w/n-.5,(k-(n-1)/2)*w/n-.1),GL))
# lettering: a bar for the name, CHRONOMETER, a thin bar for the line about the movement, and the small eight-pointed star
o.append('<rect x="84" y="113.2" width="32" height="3" rx="1.5" fill="#8f8b82"/>')
o.append(f'<text x="100" y="122.3" font-size="4.2" font-style="italic" fill="{DK}">Chronometer</text>')
o.append('<rect x="82" y="157.4" width="36" height="1.5" rx=".75" fill="#8f8b82"/>')
o.append(pg([(100+(2.7 if i%2==0 else .9)*sin(i*pi/8),164.6-(2.7 if i%2==0 else .9)*cos(i*pi/8)) for i in range(16)],DK))
# hands: gold dauphine hands with a light and a dark half, thin gold seconds needle
def hand(a,pts,fill,st='#4f3c14',sw=.6):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
HA,MA,SA=305,52,129
for a,L,w in((HA,41,2.9),(MA,57.5,2.5)):
    o.append(hand(a,[(0,-7),(-w,0),(0,L),(w,0)],G))
    o.append(hand(a,[(0,-6),(-w+.5,0),(0,L-1.5)],GL,'none',0))
    o.append(hand(a,[(0,-7),(0,L)],'none',GE,.4))
o.append(hand(SA,[(-.4,-13),(-.4,55),(.4,55),(.4,-13)],G,GE,.35))
o.append(f'<circle cx="100" cy="140" r="2.9" fill="{GL}" stroke="{INK}" stroke-width=".8"/>')
o.append(f'<circle cx="100" cy="140" r=".9" fill="{GE}"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
