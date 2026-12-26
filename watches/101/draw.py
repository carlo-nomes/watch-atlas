# Seikosha Laurel, 1913: silver case, swinging wire loops, white enamel dial with a red 12. Writes front.svg.
# Case 29.6 mm = 132 units. Dial measured on a straight photo of a silver example, loops, strap and lip on two Seiko Museum photos of the 1913 piece.
# Element order matters for model.py: 0-3 wire loops, 4-6 strap, 7-8 loop tubes, 9-10 hinge tabs, 11 lip, 12-14 crown, 15 case, 16.. ring, glass edge, dial, hands.
import os
from math import sin,cos,radians as D
INK='#15171c';M,ML,MD='#b9babb','#d6d7d6','#8f9193'
LE,LD='#a98a55','#8a6d3e';W='#f4f2ea';K='#1b1b1d';RED='#c53a26';BL='#23396d'
SER='Times New Roman,Liberation Serif,Times,serif'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a,cx=100,cy=140:(cx+r*sin(D(a)),cy-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
o=[]
# wire loops that swing: each hangs in a small tube on the case edge (measured on two Seiko Museum photos)
for v in(-1,1):
    d=f'M81 {f(140+v*70.4)}Q75.6 {f(140+v*70.6)} 75.6 {f(140+v*74.6)}V{f(140+v*85)}Q75.6 {f(140+v*89)} 79.4 {f(140+v*89)}H120.6Q124.4 {f(140+v*89)} 124.4 {f(140+v*85)}V{f(140+v*74.6)}Q124.4 {f(140+v*70.6)} 119 {f(140+v*70.4)}'
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="4.4" stroke-linejoin="round"/>')
    o.append(f'<path d="{d}" fill="none" stroke="{ML}" stroke-width="2.2" stroke-linejoin="round"/>')
# strap: two narrow pieces of tan suede, each folded round the far bar of its loop
for y0,h in((-3,64.5),(218.5,64.5)):o.append(f'<rect x="78.6" y="{y0}" width="42.8" height="{h}" fill="{LE}" stroke="{INK}" stroke-width="2"/>')
d='';import random;random.seed(1)
for y0 in(0,221.5):
    for _ in range(46):x,y=80.6+random.random()*37,y0+random.random()*57;d+=f'M{f(x)} {f(y)}l{f(random.random()*1.6-.4)} {f(random.random()*1.4+.3)}'
o.append(f'<path d="{d}" fill="none" stroke="{LD}" stroke-width=".7"/>')
# tubes that hold the loops
for v in(-1,1):o.append(f'<rect x="80" y="{f(140+v*69-2.7)}" width="40" height="5.4" rx="2" fill="{M}" stroke="{INK}" stroke-width="1.5"/>')
# two small hinge tabs on the left
for a in(288,251):
    x,y=P(66.6,a);o.append(f'<rect x="{f(x-1.9)}" y="{f(y-3.2)}" width="3.8" height="6.4" rx="1" fill="{MD}" stroke="{INK}" stroke-width="1.3" transform="rotate({a-270} {f(x)} {f(y)})"/>')
# thumb lip for opening the back, at the lower right
o.append('<path d="M'+'L'.join(f'{f(x)} {f(y)}' for x,y in [P(65,106)]+[P(69.2,a) for a in range(110,133,2)]+[P(65,136)])+f'Z" fill="{MD}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>')
# crown: large onion with curved flutes on a short neck
o.append(f'<rect x="164.5" y="136.6" width="4.5" height="6.8" fill="{MD}" stroke="{INK}" stroke-width="1.3"/>')
o.append(f'<path d="M167.6 131.2C169.6 127.6 177.6 127.4 180.4 132C182 136.4 182 143.6 180.4 148C177.6 152.6 169.6 152.4 167.6 148.8C166.8 144 166.8 136 167.6 131.2Z" fill="{ML}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')
o.append('<path d="'+''.join(f'M168.2 {f(140+q*.86)}Q174.5 {f(140+q*1.12)} 180.6 {f(140+q*.8)}' for q in(-8.4,-5.6,-2.8,0,2.8,5.6,8.4))+'" fill="none" stroke="#6c6e70" stroke-width=".8"/>')
# round case, rounded ring, glass edge, enamel dial
o.append(f'<circle cx="100" cy="140" r="66" fill="{M}" stroke="{INK}" stroke-width="2"/>')
o.append(f'<circle cx="100" cy="140" r="62.6" fill="{ML}" stroke="{INK}" stroke-width=".9"/>')
o.append(f'<circle cx="100" cy="140" r="58.8" fill="#e6e8e7" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="57" fill="{W}" stroke="#8d8f90" stroke-width=".6"/>')
# sunk centre and sunk small seconds dial
o.append('<circle cx="100" cy="140" r="31.4" fill="none" stroke="#d2cec1" stroke-width=".7"/>')
# minute track: short lines, small squares at the hours
d=''
for i in range(60):
    if i%5==0:continue
    (x0,y0),(x1,y1)=P(49.4,i*6),P(52.6,i*6);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
o.append(f'<path d="{d}" fill="none" stroke="{K}" stroke-width=".55"/>')
for i in range(12):
    x,y=P(51.2,i*30);o.append(f'<rect x="{f(x-1.15)}" y="{f(y-1.15)}" width="2.3" height="2.3" fill="{K}" transform="rotate({i*30} {f(x)} {f(y)})"/>')
# upright bold numerals, the 12 in red; no 6, the small dial takes its place
for n in range(1,13):
    if n==6:continue
    x,y=P(42.5,n*30);c=RED if n==12 else K;sx=1.2 if n>9 else 1.42
    o.append(f'<text x="0" y="4.3" font-family="{SER}" font-size="12.8" font-weight="bold" font-style="italic" fill="{c}" transform="translate({f(x-.4)} {f(y)}) scale({sx} 1)">{n}</text>')   # broad figures
# name as a plain bar
o.append('<rect x="88" y="116.2" width="24" height="1.3" rx=".65" fill="#8f8c86"/>')
# small seconds dial at 6
cy=171.6
o.append(f'<circle cx="100" cy="{cy}" r="17.5" fill="#f1efe6" stroke="{K}" stroke-width=".5"/>')
o.append(f'<circle cx="100" cy="{cy}" r="16.7" fill="none" stroke="{K}" stroke-width="1" stroke-dasharray=".875 .874"/>')
o.append(f'<circle cx="100" cy="{cy}" r="16.1" fill="none" stroke="{K}" stroke-width=".4"/>')
d=''
for a in range(30,360,60):
    (x0,y0),(x1,y1)=P(13.4,a,100,cy),P(15.9,a,100,cy);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
o.append(f'<path d="{d}" fill="none" stroke="{K}" stroke-width=".5"/>')
for a,t,r in((0,'60',0),(60,'10',60),(120,'20',-60),(180,'30',0),(240,'40',60),(300,'50',-60)):
    x,y=P(12.2,a,100,cy);o.append(f'<text x="{f(x)}" y="{f(y+1.4)}" font-family="{SER}" font-size="4.1" fill="{K}"'+(f' transform="rotate({r} {f(x)} {f(y)})"' if r else '')+f'>{t}</text>')
def hand(a,pts,fill,cx=100,cy=140,sw=.45):
    c,s_=cos(D(a-90)),sin(D(a-90));return pg([(cx+x*c-r*s_,cy+x*s_+r*c) for r,x in pts],fill,f' stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"')
sym=lambda L:L+[(-r,x) for r,x in L[::-1]]
o.append(hand(103,sym([(.28,-6.5),(.7,-5.2),(.28,-3.6),(.28,10),(.12,15.6)]),BL,100,cy,.3))
o.append(f'<circle cx="100" cy="{cy}" r="2.6" fill="{BL}" stroke="{INK}" stroke-width=".5"/><circle cx="100" cy="{cy}" r=".6" fill="#b89a5a"/>')
# blued hands: hour hand with a pear-shaped swelling, slim pointed minute hand
HA,MA=305,60
o.append(hand(HA,sym([(.5,2),(.5,19.4),(2,23.2),(1.8,25.4),(.5,29),(.12,41.6)]),BL))
o.append(hand(MA,sym([(.4,2),(.4,24),(1.5,31.5),(.6,42),(.1,53.4)]),BL))
o.append(f'<circle cx="100" cy="140" r="5" fill="{BL}" stroke="{INK}" stroke-width=".8"/>')
o.append('<circle cx="100" cy="140" r="1.2" fill="#b89a5a"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
