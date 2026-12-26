# IWC Portugieser Chronograph ref. 3714, version IW371446: steel, silver dial, blue numerals and hands, dark blue alligator strap. Writes front.svg.
# Case 40.9 mm = 138 units, so 1 mm = 3.37 units. Measured on a straight dealer photo (European Watch 71829).
# Element order matters for model.py: 0-9 strap, 10-12 crown, 13-16 pushers, 17 case outline with lugs, 18 case circle, 19.. ring, flange, dial, hands.
import os,random
from math import sin,cos,pi,radians as D
INK='#15171c';M,ML,MD='#c3c6c9','#e3e5e6','#8e9396'
S,SE,SG,ST='#1f2a45','#141c30','#111829','#5b6f9c'
DIAL,FL,BL,BLD='#eeede8','#e2e1db','#1f3f86','#12275a';DK='#2a2c33'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
o=[];random.seed(106)
# strap: dark blue alligator, 20 mm between the lugs: large uneven scales in the middle, small ones along the sides, blue stitching
for v,y0,y1 in((-1,-3,73.5),(1,206.5,283)):
    o.append(f'<rect x="66.5" y="{y0}" width="67" height="{f(y1-y0)}" fill="{S}" stroke="{INK}" stroke-width="2"/>')
    a,b=(y0+2,y1-11) if v<0 else (y0+11,y1-2)
    d=f'M79 {f(a)}V{f(b)}M121 {f(a)}V{f(b)}';y=a+random.uniform(4,9)
    while y<b-3:                                     # large scales across the middle, with a bend
        k=random.uniform(-2.2,2.2);m=random.uniform(94,106);d+=f'M79 {f(y)}Q{f((79+m)/2)} {f(y+k)} {f(m)} {f(y+k*.4)}T121 {f(y-k*.6)}'
        if random.random()<.55:
            x=random.uniform(90,110);d+=f'M{f(x)} {f(y)}V{f(min(b,y+random.uniform(9,13)))}'
        y+=random.uniform(9,13.5)
    for x0,x1 in((70.5,79),(121,129.5)):             # small scales along the sides
        y=a+random.uniform(2,5)
        while y<b-2:d+=f'M{x0} {f(y)}H{x1}';y+=random.uniform(4.5,6.5)
    o.append(f'<path d="{d}" fill="none" stroke="{SG}" stroke-width=".9"/>')
    o.append(f'<path d="M70.5 {f(a)}V{f(b)}M129.5 {f(a)}V{f(b)}" fill="none" stroke="{ST}" stroke-width="1" stroke-dasharray="2.6 1.9" stroke-linecap="butt"/>')
    ye=y1-10 if v<0 else y0+10
    o.append(f'<path d="M67.5 {f(ye)}H132.5" fill="none" stroke="{SE}" stroke-width="1"/>')
    o.append(f'<path d="M66.5 {f(y0)}V{f(y1)}M133.5 {f(y0)}V{f(y1)}" fill="none" stroke="{INK}" stroke-width="2"/>')
# crown: round and ridged, sitting close to the case, no guards
o.append(f'<rect x="167.5" y="135" width="3" height="10" fill="{MD}" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<rect x="169.6" y="130.6" width="9.4" height="18.8" rx="2.2" fill="{ML}" stroke="{INK}" stroke-width="1.8"/>')
o.append('<path d="'+''.join(f'M170.5 {f(y)}H178' for y in [133+2*i for i in range(8)])+f'" fill="none" stroke="#5e6266" stroke-width=".8"/>')
# two pushers at 2 and 4: a short neck and a wide flat round head, pointing away from the centre
for a in(60,120):
    o.append(f'<rect x="96.8" y="{140-73.4}" width="6.4" height="6" fill="{MD}" stroke="{INK}" stroke-width="1.2" transform="rotate({a} 100 140)"/>')
    o.append(f'<rect x="92.5" y="{140-78.5}" width="15" height="6.2" rx=".9" fill="{ML}" stroke="{INK}" stroke-width="1.8" transform="rotate({a} 100 140)"/>')
# case with four slim curved lugs
o.append(f'<path d="M57.4 62.5 Q57.2 60.3 59.3 60.3 H64 Q66 60.3 66 62.3 V84 C78 73.6 122 73.6 134 84 V62.3 Q134 60.3 136 60.3 H140.7 Q142.8 60.3 142.6 62.5 C143.2 76 146.5 88 153 95.8 A69 69 0 0 1 153 184.2 C146.5 192 143.2 204 142.6 217.5 Q142.8 219.7 140.7 219.7 H136 Q134 219.7 134 217.7 V196 C122 206.4 78 206.4 66 196 V217.7 Q66 219.7 64 219.7 H59.3 Q57.2 219.7 57.4 217.5 C56.8 204 53.5 192 47 184.2 A69 69 0 0 1 47 95.8 C53.5 88 56.8 76 57.4 62.5Z" fill="{M}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
o.append(f'<circle cx="100" cy="140" r="69" fill="{ML}" stroke="{INK}" stroke-width="2"/>')
# very thin polished rim, then the sloping ring under the glass with a fine seconds scale, then the flat dial
o.append(f'<circle cx="100" cy="140" r="65.3" fill="{FL}" stroke="{INK}" stroke-width="1.2"/>')
d=''
for i in range(240):
    r1=60.2 if i%20==0 else 61.4 if i%4==0 else 60.5;(x0,y0),(x1,y1)=P(59.3,i*1.5),P(r1,i*1.5);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
o.append(f'<path d="{d}" fill="none" stroke="{DK}" stroke-width=".32" stroke-linecap="butt"/>')
for n in range(5,65,5):                              # scale numbers outside the lines; 20 to 40 stand with their feet outwards
    x,y=P(62.1,n*6);t=n*6%360+(180 if 20<=n<=40 else 0);o.append(f'<text x="{f(x)}" y="{f(y+1.15)}" font-size="3.2" fill="{DK}" transform="rotate({t} {f(x)} {f(y)})">{n}</text>')
o.append(f'<circle cx="100" cy="140" r="58.6" fill="{DIAL}" stroke="#8d8f92" stroke-width=".6"/>')
# minute dots, with a larger dot at each hour
for i in range(60):
    x,y=P(55.3,i*6);o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{1.05 if i%5==0 else .5}" fill="{DK}"/>')
# raised blue upright numerals; the two small dials cut into the 12 and the 6
for n in range(1,13):
    x,y=P(48.4,n*30)
    x+={10:1.5,11:.8,4:-1.4,8:1.4}.get(n,0)
    o.append(f'<text x="{f(x)}" y="{f(y+4.5)}" font-size="12.6" fill="{BL}" stroke="{BLD}" stroke-width=".25">{n}</text>')
# two sunk small dials with fine rings: minutes of the stopwatch at 12, running seconds at 6
for cy,kind in((113,'m'),(167.4,'s')):
    o.append(f'<circle cx="100" cy="{cy}" r="18.3" fill="#e6e5df" stroke="#8d8f92" stroke-width=".7"/>')
    o.append(''.join(f'<circle cx="100" cy="{cy}" r="{r}" fill="none" stroke="#d3d2cb" stroke-width=".45"/>' for r in(4,7,10)).replace('/><circle','/>\n<circle',0))
    d='';n=30 if kind=='m' else 12
    for i in range(n):
        a=i*360/n;big=(i%5==0) if kind=='m' else (i%3==0);r0=15.2 if big else 16.2
        d+=f'M{f(100+r0*sin(D(a)))} {f(cy-r0*cos(D(a)))}L{f(100+17.4*sin(D(a)))} {f(cy-17.4*cos(D(a)))}'
    o.append(f'<path d="{d}" fill="none" stroke="{DK}" stroke-width=".45" stroke-linecap="butt"/>')
    for k,t in enumerate((5,10,15,20,25,30) if kind=='m' else (15,30,45,60)):
        a=(k+1)*(60 if kind=='m' else 90);r=11.6
        x,y=100+r*sin(D(a)),cy-r*cos(D(a));o.append(f'<text x="{f(x)}" y="{f(y+1.25)}" font-size="3.6" fill="{DK}" transform="rotate({a%360} {f(x)} {f(y)})">{t}</text>')
# lettering: CHRONOGRAPH AUTOMATIC on the left, two plain bars for the maker name on the right
o.append(f'<text x="72.6" y="139" font-size="3.3" letter-spacing=".25" fill="{DK}">CHRONOGRAPH</text>')
o.append(f'<text x="72.6" y="143.6" font-size="3.3" letter-spacing=".7" fill="{DK}">AUTOMATIC</text>')
o.append('<rect x="122" y="134.3" width="13" height="2.8" rx="1.4" fill="#8f9196"/>')
o.append('<rect x="114.4" y="140.6" width="28.4" height="1.4" rx=".7" fill="#8f9196"/>')
o.append(f'<text x="91" y="191.3" font-size="1.9" letter-spacing=".3" fill="{DK}">SWISS</text>')
o.append(f'<text x="109" y="191.3" font-size="1.9" letter-spacing=".3" fill="{DK}">MADE</text>')
# hands: slim blue leaf hands, small blue hands in the small dials, thin blue stopwatch needle resting at 12
def hand(a,pts,fill,st=BLD,sw=.5,cx=100,cy=140):
    c,s_=cos(D(a)),sin(D(a));return pg([(cx+x*c+r*s_,cy+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
def leaf(L,W,r0=2):
    T=[0,.08,.2,.34,.48,.62,.76,.88,.96,1];w=[.32,.55,.86,1,.93,.74,.5,.28,.12,0]
    return [(-W*k,r0+(L-r0)*t) for t,k in zip(T,w)]+[(W*k,r0+(L-r0)*t) for t,k in list(zip(T,w))[::-1][1:]]
HA,MA=304,50
o.append(hand(HA,leaf(39.8,1.55),BL))
o.append(hand(MA,leaf(54.8,1.3),BL))
o.append(hand(0,[(-.5,-4),(-.75,0),(-.2,15.6),(.2,15.6),(.75,0),(.5,-4)],BL,BLD,.3,100,113))
o.append(f'<circle cx="100" cy="113" r="1.5" fill="{BL}" stroke="{BLD}" stroke-width=".4"/>')
o.append(hand(112,[(-.5,-4),(-.75,0),(-.2,15.6),(.2,15.6),(.75,0),(.5,-4)],BL,BLD,.3,100,167.4))
o.append(f'<circle cx="100" cy="167.4" r="1.5" fill="{BL}" stroke="{BLD}" stroke-width=".4"/>')
o.append(hand(0,[(-.45,-13),(-.45,40),(-.2,61),(.2,61),(.45,40),(.45,-13)],BL,BLD,.3))
o.append(f'<circle cx="100" cy="140" r="3.7" fill="{BL}" stroke="{INK}" stroke-width=".8"/>')
o.append('<circle cx="100" cy="140" r="1.1" fill="#c9ccd0"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
