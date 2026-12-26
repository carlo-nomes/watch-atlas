# IWC Mark 11 (6B/346), RAF issue, dial with triangle and circled T. Writes front.svg.
# Element order matters for model.py: 0-5 strap, 6-8 crown, 9 case outline, 10 case circle, 11.. ring, glass edge, dial, hands.
import os
from math import sin,cos,radians as D
INK='#15171c';M,ML,MD='#b7bbbe','#d3d6d8','#8e9396';S,SE,SL='#7d8388','#5d6267','#959ba0'
W,CR,LU='#f1efe8','#e6d7ac','#e6d7ac'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w):
    dx,dy=cos(D(a))*w/2,sin(D(a))*w/2;a0,a1=P(r0,a),P(r1,a)
    return [(a0[0]-dx,a0[1]-dy),(a0[0]+dx,a0[1]+dy),(a1[0]+dx,a1[1]+dy),(a1[0]-dx,a1[1]-dy)]
o=[]
# strap: grey woven one-piece strap, 18 mm between the lugs
for y0 in(-3,197):
    ys=range(y0+5,y0+86,6)
    o.append(f'<rect x="65.5" y="{y0}" width="69" height="86" fill="{S}" stroke="{INK}" stroke-width="2"/>')
    o.append('<path d="'+''.join(f'M66.5 {y}H133.5' for y in ys)+f'" fill="none" stroke="{SE}" stroke-width=".8"/>')
    o.append('<path d="'+''.join(f'M66.5 {y+3}H133.5' for y in list(ys)[::2])+f'" fill="none" stroke="{SL}" stroke-width="1"/>')
# crown: large, ridged, no guards
o.append(f'<rect x="168" y="133" width="2.5" height="14" fill="{MD}" stroke="{INK}" stroke-width="1.4"/>')
o.append(f'<rect x="169.8" y="127" width="12.8" height="26" rx="2.4" fill="{ML}" stroke="{INK}" stroke-width="2"/>')
o.append('<path d="'+''.join(f'M170.8 {f(y)}H181.6' for y in [130.2+2.8*i for i in range(8)])+'" fill="none" stroke="#5e6266" stroke-width=".9"/>')
# case with long lugs
o.append(f'<path d="M57 54.5 Q56.6 52 59 52 H64 Q65.5 52 65.5 54 V80 C78 70 122 70 134.5 80 V54 Q134.5 52 136 52 H141 Q143.4 52 143 54.5 C144.5 72 148 86 152.9 95.6 A69 69 0 0 1 152.9 184.4 C148 194 144.5 208 143 225.5 Q143.4 228 141 228 H136 Q134.5 228 134.5 226 V200 C122 210 78 210 65.5 200 V226 Q65.5 228 64 228 H59 Q56.6 228 57 225.5 C55.5 208 52 194 47.1 184.4 A69 69 0 0 1 47.1 95.6 C52 86 55.5 72 57 54.5Z" fill="{M}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
o.append(f'<circle cx="100" cy="140" r="69" fill="{ML}" stroke="{INK}" stroke-width="2"/>')
# flat polished ring, dark glass edge, matt black dial
o.append(f'<circle cx="100" cy="140" r="67.6" fill="none" stroke="{MD}" stroke-width=".7"/>')
o.append(f'<circle cx="100" cy="140" r="62.5" fill="#5f6366" stroke="{INK}" stroke-width="1.3"/>')
o.append(f'<circle cx="100" cy="140" r="56" fill="#1c1c1e" stroke="{INK}" stroke-width=".9"/>')
# minute track: short lines, longer lines at the hours, glowing blocks at 12, 3, 6 and 9
d=''
for i in range(60):
    if i%15==0:continue
    a=i*6;r0=41 if i%5==0 else 45.2;(x0,y0),(x1,y1)=P(r0,a),P(50 if i%5==0 else 49,a);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
o.append(f'<path d="{d}" fill="none" stroke="{W}" stroke-width=".9"/>')
for a in(0,90,180,270):o.append(pg(quad(41.5,49,a,4),LU))
# triangle in place of the 12
o.append(pg([(100,103.2),(104.4,110.8),(95.6,110.8)],LU))
# numerals 1 to 11, upright
def one(x,y):return f'<rect x="{f(x-.75)}" y="{f(y-3.9)}" width="1.5" height="7.8" fill="{W}"/>'
for n in range(1,12):
    x,y=P(36,n*30)
    if n==1:o.append(one(x,y))
    elif n==11:o.append(f'<path d="M{f(x-2.2)} {f(y-3.9)}V{f(y+3.9)}M{f(x+2.2)} {f(y-3.9)}V{f(y+3.9)}" fill="none" stroke="{W}" stroke-width="1.5" stroke-linecap="butt"/>')
    elif n==10:o.append(f'<g><rect x="{f(x-5.1)}" y="{f(y-3.9)}" width="1.5" height="7.8" fill="{W}"/><text x="{f(x+1.6)}" y="{f(y+3.9)}" font-size="10.9" fill="{W}" stroke="{W}" stroke-width=".3">0</text></g>')
    else:o.append(f'<text x="{f(x)}" y="{f(y+3.9)}" font-size="10.9" fill="{W}" stroke="{W}" stroke-width=".3">{n}</text>')
# maker name as a plain bar, the broad arrow of government property, the circled T for tritium, SWISS
o.append('<rect x="78.5" y="116.3" width="43" height="2" rx="1" fill="#a8a59f"/>')
o.append(f'<path d="M100 121.6V129.6M100 121.6L96.6 129.2M100 121.6L103.4 129.2" fill="none" stroke="{W}" stroke-width="1.1" stroke-linecap="butt"/>')
o.append(f'<circle cx="100" cy="159.6" r="3.9" fill="none" stroke="{W}" stroke-width=".9"/>')
o.append(f'<path d="M97.8 157.8H102.2M100 157.8V162.1" fill="none" stroke="{W}" stroke-width="1"/>')
o.append(f'<text x="100" y="194.2" font-size="2.8" font-weight="bold" letter-spacing=".5" fill="#d5d2ca">SWISS</text>')
# hands: short blunt hour hand, long pointed minute hand, thin white seconds needle
def hand(a,pts,fill,st=INK,sw=.7):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
HA,MA,SA=304,48,222
o.append(hand(HA,[(-1.3,2),(-2.6,8),(-2.6,22.8),(-1.3,24.2),(1.3,24.2),(2.6,22.8),(2.6,8),(1.3,2)],'#c9c6bd'))
o.append(hand(HA,[(-1.6,9.2),(-1.6,22.2),(-.8,23.1),(.8,23.1),(1.6,22.2),(1.6,9.2)],CR,'none',0))
o.append(hand(MA,[(-1.2,2),(-1.85,7),(-1.85,36.5),(0,47),(1.85,36.5),(1.85,7),(1.2,2)],'#c9c6bd'))
o.append(hand(MA,[(-1,8.5),(-1,36),(0,42.5),(1,36),(1,8.5)],CR,'none',0))
o.append(hand(SA,[(-.45,-12),(-.45,50.5),(.45,50.5),(.45,-12)],W,INK,.3))
o.append(f'<circle cx="100" cy="140" r="3.2" fill="#e3e5e6" stroke="{INK}" stroke-width=".8"/>')
o.append('<circle cx="100" cy="140" r="1" fill="#7d8286"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
