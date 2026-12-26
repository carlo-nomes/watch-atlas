# Longines Weems Second-Setting Watch, modern 47.5 mm steel version L2.713.4.13.0, white dial, brown alligator strap. Writes front.svg and idx.json.
# Measured on a straight dealer photo: case 445 px wide = 148 units, so 1 px = 0.333 units and 1 mm = 3.12 units.
import os,sys;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(os.path.dirname(H),'111'))
from dk import *
import random
M,ML,MD='#c3c8cd','#dfe2e5','#a9afb5';BR,BRD,BRL='#5a3521','#3d2315','#6b4129'
WH,SV,BLK,BLU='#f7f6f1','#d9dadb','#1c1c1f','#1d4a9c'
SER='Times New Roman,Liberation Serif,Times,serif'
S=Sheet()
# strap: brown alligator, a few large uneven scales in the middle and small ones at the sides, pale stitching
random.seed(114)
for v in(-1,1):
    y0=140+v*76 if v>0 else -6;h=140-76+6
    S.add('band',re(60.5,y0,79,h,BR,2))
    d=''
    for col,(x0,x1) in enumerate(((66.5,74),(75.5,99),(100.5,124.5),(126,133.5))):
        y=y0+2+(3 if col%2 else 0)
        while y<y0+h-3:
            hh=(5.5 if col in(0,3) else 11)+random.uniform(-1.2,1.6);hh=min(hh,y0+h-2-y);a=x0+random.uniform(0,.8);b=x1-random.uniform(0,.8)
            d+=f'M{f(a+1.5)} {f(y)}H{f(b-1.5)}Q{f(b)} {f(y)} {f(b)} {f(y+1.5)}V{f(y+hh-1.5)}Q{f(b)} {f(y+hh)} {f(b-1.5)} {f(y+hh)}H{f(a+1.5)}Q{f(a)} {f(y+hh)} {f(a)} {f(y+hh-1.5)}V{f(y+1.5)}Q{f(a)} {f(y)} {f(a+1.5)} {f(y)}Z';y+=hh+1.4
    S.add('band',pa(d,BRL,.6,BRD))
    S.add('band',pa(f'M63.6 {f(y0)}V{f(y0+h)}M136.4 {f(y0)}V{f(y0+h)}','none',1,'#e9dfc8',' stroke-dasharray="3 2.2" stroke-linecap="butt"'))
# lugs: slim, curved outwards, rounded tips
for h in(1,-1):
    for v in(1,-1):
        S.add('lugs',pa('M40 56V87.4Q40 88.6 41.4 88.4L46.4 86.6Q48 85.9 48.3 84.3L50.2 75Q51.4 65 53.4 57.5Q56 48 62 39L50 40Z',M,2,extra=f' transform="translate(100 140) scale({h} {v})" stroke-linejoin="round"'))
# latch of the hinged back at 4, and the onion crown at 3
S.add('latch',f'<g transform="rotate(108.5 100 140)"><rect x="98" y="59.6" width="4" height="4" rx=".6" fill="{MD}" stroke="{INK}" stroke-width="1.1"/><path d="M90.5 67.5L96 61.8H104L109.500 67.5Z" fill="{ML}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/></g>')
S.add('crown',re(172,134.6,5,10.8,MD,1.4))
S.add('crown',pa('M176.5 131.5Q178.5 126.4 184.5 126.2Q194.6 127.5 194.6 140Q194.6 152.500 184.5 153.800Q178.5 153.600 176.5 148.500Z',ML,2,extra=' stroke-linejoin="round"'))
S.add('crown',pa('M177.4 133.4Q185 129.6 192.6 132.6M177 136.6Q186 134.4 194.2 136.8M177 140H194.6M177 143.4Q186 145.6 194.2 143.2M177.4 146.6Q185 150.4 192.6 147.4','none',.9))
# case: round, with a wide rounded polished ring
S.add('case',ci(74,M,2))
S.add('ring',ci(72.6,ML,.8,'#f2f3f4'))
S.add('ring',ci(68.2,'none',.7,MD))
S.add('open',ci(66,'#8f959b',1.4))
# dial: white, railway minute track at the edge
S.add('dial',ci(64.8,'#c3c7cb',.7),ci(61.6,WH,.5,'#7e8489'))     # sloping inner wall, then the white dial
S.add('dial',ci(58.8,'none',.5,BLK),ci(56.3,'none',.5,BLK))
S.add('dial',ticks(56.3,58.8,[6*i for i in range(60) if i%5],BLK,.5))
S.add('dial',ticks(56,59.1,[30*i for i in range(12)],BLK,1.5))
# upright bold numerals 1 to 12
for n in range(1,13):
    x,y=P(48.6 if n not in(10,11) else 47.8,30*n);k=1.16                              # wide numerals: stretched sideways
    S.add('dial',f'<text x="0" y="0" font-size="14.6" fill="{BLK}" font-family="{SER}" font-weight="bold" transform="translate({f(x)} {f(y+4.8)}) scale({k} 1)">{n}</text>')
# maker name as a plain bar, the word AUTOMATIC
S.add('dial',bar(100,101.8,28,2.1,'#8a8a88'))
S.add('dial',tx(100,180.3,'AUTOMATIC',3,'#3a3a3c',extra=' letter-spacing=".5"'))
# turning centre disc: silver, own railway track, 10 to 60. Drawn with 60 at the top
S.add('disc',ci(34.4,SV,.7))
S.add('disc',ci(33.3,'none',.4,BLK),ci(31,'none',.4,BLK),ci(25.3,'none',.4,BLK))
S.add('disc',ticks(31,33.3,[6*i for i in range(60) if i%5],BLK,.4))
S.add('disc',ticks(25.3,33.3,[30*i for i in range(12) if i%2],BLK,.5))
for i in range(6):                                                    # numbers turn with the disc; a line runs between their two digits
    a=60*i;t=str(i*10 or 60);fl_=90<a<270;x,y=P(28.1,a);ro=a+(180 if fl_ else 0)
    S.add('disc',ticks(25.3,33.3,[a],BLK,.45))
    S.add('disc',f'<text x="0" y="2.1" font-size="6.2" fill="{BLK}" font-family="{SER}" transform="translate({f(x)} {f(y)}) rotate({f(ro)})"><tspan x="-2.2">{t[0]}</tspan><tspan x="2.2">{t[1]}</tspan></text>')
# hands: blued, slim, each with an open ring near the tip; thin blued seconds hand with a small spade on the tail
def breguet(a,L,rc,rr,w):
    m=(rc-rr)*.5;o=hand(a,[(-.5,3),(-w*.42,m*.55),(-w*.5,m),(-w*.42,m*1.4),(-.5,rc-rr),(.5,rc-rr),(w*.42,m*1.4),(w*.5,m),(w*.42,m*.55),(.5,3)],BLU,.4)
    x,y=P(rc,a);o+=ci(rr-.55,'none',1.25,BLU,x,y)
    return o+hand(a,[(-.5,rc+rr-.3),(-1.15,rc+rr+2.2),(0,L),(1.15,rc+rr+2.2),(.5,rc+rr-.3)],BLU,.4)
HA,MA,SA=304,46,196
S.add('hands',f'<g>{breguet(HA,41,31,2.9,2.9)}</g>',f'<g>{breguet(MA,53.6,40.7,2.6,2.7)}</g>')
S.add('hands',hand(SA,[(-.3,-17),(-.3,58),(.3,58),(.3,-17)],BLU,.2),hand(SA,[(-.3,-17),(-1.4,-20.5),(0,-24.3),(1.4,-20.5),(.3,-17)],BLU,.2))
S.add('hands',ci(3.3,BLU,.7),ci(1.1,'#8fa5cf'))
S.write(H)
