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
o.append(f'<rect x="168" y="134" width="4" height="12" fill="{MD}" stroke="{INK}" stroke-width="1.4"/>')
o.append(f'<rect x="171.5" y="129.5" width="12.5" height="21" rx="2.2" fill="{ML}" stroke="{INK}" stroke-width="2"/>')
o.append('<path d="'+''.join(f'M172.5 {f(y)}H183' for y in [132.4+2.6*i for i in range(7)])+'" fill="none" stroke="#5e6266" stroke-width=".9"/>')
# case with long lugs
o.append(f'<path d="M50 54.5 Q49.5 52 52 52 H64 Q65.5 52 65.5 54 V80 C78 70 122 70 134.5 80 V54 Q134.5 52 136 52 H148 Q150.5 52 150 54.5 C153 78 169 108 169 140 C169 172 153 202 150 225.5 Q150.5 228 148 228 H136 Q134.5 228 134.5 226 V200 C122 210 78 210 65.5 200 V226 Q65.5 228 64 228 H52 Q49.5 228 50 225.5 C47 202 31 172 31 140 C31 108 47 78 50 54.5Z" fill="{M}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
o.append(f'<circle cx="100" cy="140" r="69" fill="{M}" stroke="{INK}" stroke-width="2"/>')
# flat polished ring, dark glass edge, matt black dial
o.append(f'<circle cx="100" cy="140" r="66.5" fill="{ML}" stroke="{INK}" stroke-width="1.3"/>')
o.append(f'<circle cx="100" cy="140" r="59.5" fill="#5f6366" stroke="{INK}" stroke-width="1.3"/>')
o.append(f'<circle cx="100" cy="140" r="54" fill="#1c1c1e" stroke="{INK}" stroke-width=".9"/>')
# minute track: short lines, longer lines at the hours, glowing blocks at 12, 3, 6 and 9
d=''
for i in range(60):
    if i%15==0 or i in(29,31):continue
    a=i*6;r0=44.5 if i%5==0 else 49.2;(x0,y0),(x1,y1)=P(r0,a),P(52.2,a);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
o.append(f'<path d="{d}" fill="none" stroke="{W}" stroke-width=".9"/>')
for a in(0,90,180,270):o.append(pg(quad(43.6,50.6,a,4),LU))
# triangle in place of the 12
o.append(pg([(100,96.8),(104.3,104.2),(95.7,104.2)],LU))
# numerals 1 to 11, upright
for n in range(1,12):
    x,y=P(35.6 if n in(10,11,1,2) else 36,n*30)
    if n==10:x-=1.2
    o.append(f'<text x="{f(x)}" y="{f(y+3.9)}" font-size="10.8" font-weight="bold" fill="{W}">{n}</text>')
# maker name as a plain bar, the broad arrow of government property, the circled T for tritium, SWISS
o.append('<rect x="78.5" y="116.3" width="43" height="2" rx="1" fill="#a8a59f"/>')
o.append(f'<path d="M100 121.6V129.6M100 121.6L96.6 129.2M100 121.6L103.4 129.2" fill="none" stroke="{W}" stroke-width="1.1" stroke-linecap="butt"/>')
o.append(f'<circle cx="100" cy="159.6" r="3.9" fill="none" stroke="{W}" stroke-width=".9"/>')
o.append(f'<path d="M97.8 157.8H102.2M100 157.8V162.1" fill="none" stroke="{W}" stroke-width="1"/>')
o.append(f'<text x="100" y="193" font-size="2.7" font-weight="bold" letter-spacing=".4" fill="#d5d2ca">SWISS</text>')
# hands: short blunt hour hand, long pointed minute hand, thin white seconds needle
def hand(a,pts,fill,st=INK,sw=.7):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
HA,MA,SA=304,48,222
o.append(hand(HA,[(-1.5,2),(-3.4,8),(-3.4,22.6),(-1.6,24.4),(1.6,24.4),(3.4,22.6),(3.4,8),(1.5,2)],'#c9c6bd'))
o.append(hand(HA,[(-2.2,9.2),(-2.2,22),(-1.2,23.1),(1.2,23.1),(2.2,22),(2.2,9.2)],CR,'none',0))
o.append(hand(MA,[(-1.5,2),(-2.9,8),(-1.6,40),(0,47.5),(1.6,40),(2.9,8),(1.5,2)],'#c9c6bd'))
o.append(hand(MA,[(-1.8,9.2),(-.9,39),(0,43),(.9,39),(1.8,9.2)],CR,'none',0))
o.append(hand(SA,[(-.45,-12),(-.45,50.5),(.45,50.5),(.45,-12)],W,INK,.3))
o.append(f'<circle cx="100" cy="140" r="3.2" fill="#e3e5e6" stroke="{INK}" stroke-width=".8"/>')
o.append('<circle cx="100" cy="140" r="1" fill="#7d8286"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
