# Jaeger-LeCoultre Reverso Tribute Duoface ref. Q3908420: steel, silver front dial with blue markers and small seconds, blue second dial, blue alligator strap.
# Writes front.svg (first face) and back.svg (the case turned over in its frame, showing the second face).
# Case 25.5 mm = 113 units, so 1 mm = 4.43 units. Measured on straight dealer photos (European Watch 51709, images 1 and 3).
# Element order matters for model.py: 0-1 strap, 2 end pieces, 3 lugs, 4 crown, 5 case, 6 ridges, 7 dial frame, 8.. dial and hands.
import os,random
from math import sin,cos,tan,pi,hypot,radians as D
INK='#15171c';M,ML,MD='#d6d9db','#eff1f2','#a4a9ae'
S,SE,SG,ST='#27334f','#1a2338','#141c2e','#5d6f99'
SV,BL,BLD,BLL='#e9eaec','#1d3a7a','#11244f','#3a5aa0'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def hit(a,hw,hh):
    """where the ray at clock angle a meets a rectangle of half width hw and half height hh"""
    dx,dy=sin(D(a)),-cos(D(a));t=min(hw/abs(dx) if abs(dx)>1e-9 else 1e9,hh/abs(dy) if abs(dy)>1e-9 else 1e9);return dx*t,dy*t
def dagger(a,L,w,hw=36.2,hh=45.2,off=0):
    x,y=hit(a,hw,hh);l=hypot(x,y);ux,uy=x/l,y/l;nx,ny=-uy,ux;T=lambda r,q:(100+x-ux*r+nx*(q+off),140+y-uy*r+ny*(q+off))
    return [T(0,-w/2),T(0,w/2),T(L-w*1.3,w/2),T(L,0),T(L-w*1.3,-w/2)]
def hand(a,pts,fill,st=INK,sw=.5,cx=100,cy=140):
    c,s_=cos(D(a)),sin(D(a));return pg([(cx+x*c+r*s_,cy+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
def strap(v,seed):
    random.seed(seed);y0,y1=(-3,60) if v<0 else (220,283)
    s=f'<path d="M58 {y1 if v<0 else y0}H142L139.5 {y0 if v<0 else y1}H60.5Z" fill="{S}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
    a,b=(y0+2,y1-9) if v<0 else (y0+9,y1-2);d=f'M72 {a}V{b}M128 {a}V{b}';y=a+random.uniform(4,8)
    while y<b-3:
        k=random.uniform(-2,2);m=random.uniform(94,106);d+=f'M72 {f(y)}Q{f((72+m)/2)} {f(y+k)} {f(m)} {f(y+k*.4)}T128 {f(y-k*.6)}'
        if random.random()<.6:x=random.uniform(88,112);d+=f'M{f(x)} {f(y)}V{f(min(b,y+random.uniform(9,13)))}'
        y+=random.uniform(9,13)
    for x0,x1 in((65.5,72),(128,134.5)):
        y=a+random.uniform(2,4)
        while y<b-2:d+=f'M{x0} {f(y)}H{x1}';y+=random.uniform(4.5,6.5)
    s+=f'<path d="{d}" fill="none" stroke="{SG}" stroke-width=".9"/>'
    s+=f'<path d="M64.5 {a}V{b}M135.5 {a}V{b}" fill="none" stroke="{ST}" stroke-width="1" stroke-dasharray="2.6 1.9" stroke-linecap="butt"/>'
    ye=y1-8 if v<0 else y0+8
    return f'<g>{s}<path d="M59 {ye}H141" fill="none" stroke="{SE}" stroke-width="1"/></g>'
def outside(o,crown=1):
    o+=[strap(-1,8),strap(1,9)]
    # sloping steel end pieces of the frame, between the lugs
    o.append(f'<g><path d="M57 58.5H143V72H57Z" fill="{MD}" stroke="{INK}" stroke-width="1.6"/><path d="M58 68H142" fill="none" stroke="{M}" stroke-width="3"/><path d="M57 221.5H143V208H57Z" fill="{MD}" stroke="{INK}" stroke-width="1.6"/><path d="M58 212H142" fill="none" stroke="{M}" stroke-width="3"/></g>')
    # four lugs with a straight inner edge and a slanted outer edge, narrow at the tip
    L=''
    for h in(-1,1):
        for v in(-1,1):
            X=lambda x:f(100+h*x);Y=lambda y:f(140+v*y)
            L+=f'<path d="M{X(56.5)} {Y(68)}L{X(49.4)} {Y(92.3)}Q{X(49)} {Y(93.5)} {X(47.8)} {Y(93.5)}H{X(44.4)}Q{X(43.4)} {Y(93.5)} {X(43.4)} {Y(92.5)}L{X(43.2)} {Y(68)}Z" fill="{M}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M{X(50.6)} {Y(69)}L{X(46.6)} {Y(92)}" fill="none" stroke="{MD}" stroke-width="1.1"/>'
    o.append(f'<g>{L}</g>')
    # crown: ridged barrel on a short stem
    k=crown;X=lambda x:100+k*x
    o.append(f'<g><rect x="{f(min(X(54),X(59)))}" y="137" width="5" height="6" fill="{MD}" stroke="{INK}" stroke-width="1.2"/><rect x="{f(min(X(57.2),X(66.4)))}" y="129.3" width="9.2" height="21.4" rx="3" fill="{M}" stroke="{INK}" stroke-width="1.6"/><path d="'+''.join(f'M{f(X(58.2))} {f(y)}H{f(X(65.4))}' for y in [132.4+2.55*i for i in range(7)])+f'" fill="none" stroke="{INK}" stroke-width=".9"/></g>')
    # the case that turns over: polished sides, three raised ridges across each end
    o.append(f'<g><rect x="43.5" y="71.8" width="113" height="136.4" rx="1" fill="{M}" stroke="{INK}" stroke-width="2"/><rect x="44.5" y="86.5" width="7" height="107" fill="{ML}"/><rect x="150.5" y="86.5" width="5" height="107" fill="{MD}"/><path d="M150.5 86.5V193.5" fill="none" stroke="{INK}" stroke-width=".8"/></g>')
    R=''
    for v in(-1,1):
        for y in(56.4,61.1,65.8):R+=f'<rect x="42.3" y="{f(140+v*y-2.2)}" width="115.4" height="4.4" rx="2" fill="{ML}" stroke="{INK}" stroke-width="1"/><path d="M45 {f(140+v*y+1)}H155" fill="none" stroke="{MD}" stroke-width="1"/>'
    o.append(f'<g>{R}</g>')
    o.append(f'<g><rect x="57" y="87.6" width="86" height="104.8" fill="{MD}" stroke="{INK}" stroke-width="1.2"/><rect x="58.8" y="89.4" width="82.4" height="101.2" fill="{ML}" stroke="{INK}" stroke-width=".7"/></g>')
head='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'
here=os.path.dirname(os.path.abspath(__file__))
# ---------------- first face: silver dial ----------------
o=[];outside(o)
o.append(f'<rect x="60" y="90" width="80" height="100" fill="{SV}" stroke="{INK}" stroke-width="1.1"/>')
# small seconds dial at 6, only printed lines on the photos, no visible rim
SX,SY=100,168.5
# rectangular railway minute track in blue, cut off at a slant on both sides of the small dial
d='M88.1 185.8H62.9V94.2H137.1V185.8H111.9L114.3 183.6H134.9V96.4H65.1V183.6H85.7Z'
for i in range(60):
    (x0,y0),(x1,y1)=hit(i*6,34.9,43.6),hit(i*6,37.1,45.8)
    if y0>40 and abs(x0)<15:continue
    d+=f'M{f(100+x0)} {f(140+y0)}L{f(100+x1)} {f(140+y1)}'
o.append(f'<path d="{d}" fill="none" stroke="{BL}" stroke-width=".45" stroke-linecap="butt" stroke-linejoin="miter"/>')
ray=lambda a,r0,r1:f'M{f(SX+r0*sin(D(a)))} {f(SY-r0*cos(D(a)))}L{f(SX+r1*sin(D(a)))} {f(SY-r1*cos(D(a)))}'
o.append('<path d="'+''.join(ray(i*6,15.2,17.1) for i in range(60) if i%5)+f'" fill="none" stroke="{BL}" stroke-width=".4" stroke-linecap="butt"/>')
o.append('<path d="'+''.join(ray(a,14.5,17.6) for a in range(0,360,30))+f'" fill="none" stroke="{BL}" stroke-width=".9" stroke-linecap="butt"/>')
# raised blue pointed bars that aim at the centre; two at 12, none at 6
for h,L in((0,16),(1,18.4),(2,15),(3,13),(4,15),(5,14.2),(7,14.2),(8,15),(9,13),(10,15),(11,18.4)):
    for off in((-1.75,1.75) if h==0 else (0,)):
        P_=dagger(h*30,L,2.7 if h else 2.4,37,45.7,off);o.append(pg(P_,BL,f' stroke="{BLD}" stroke-width=".4" stroke-linejoin="round"'))
        o.append(pg([P_[0],P_[4],P_[3],((P_[0][0]+P_[1][0])/2,(P_[0][1]+P_[1][1])/2)],BLL))
# lettering: a short bar for the emblem, a long bar for the maker name, SWISS MADE at the bottom
o.append('<rect x="97.2" y="115.3" width="5.6" height="2.4" rx="1.2" fill="#7d8494"/>')
o.append('<rect x="80.7" y="120.7" width="38.6" height="2.2" rx="1.1" fill="#7d8494"/>')
o.append('<text x="100" y="188.500" font-size="1.7" letter-spacing=".3" fill="#4a5263">SWISS MADE</text>')
# hands: broad blue dauphine hands with a light and a dark half; thin seconds hand
for a,L,w in((304,20.8,4.2),(59,43.6,3.5)):
    o.append(hand(a,[(0,-7.2),(-w,1),(0,L),(w,1)],BL,BLD,.5));o.append(hand(a,[(0,-6.5),(-w+.4,1),(0,L-1.2)],BLL,'none',0))
o.append(f'<circle cx="100" cy="140" r="1.5" fill="{ML}" stroke="{INK}" stroke-width=".6"/>')
o.append(hand(258,[(-.4,-6.6),(-.6,0),(-.2,15.5),(.2,15.5),(.6,0),(.4,-6.6)],BL,BLD,.3,SX,SY))
o.append(f'<circle cx="{SX}" cy="{SY}" r="2.1" fill="{BL}" stroke="{BLD}" stroke-width=".4"/>')
open(os.path.join(here,'front.svg'),'w').write(head+''.join(o)+'</svg>');print(len(o),'elements')
# ---------------- second face: blue dial, case turned over, crown on the left ----------------
o=[];outside(o,-1)
DB,DBD,WH='#27437f','#182c5c','#eef1f6'
o.append(f'<rect x="60" y="90" width="80" height="100" fill="{DB}" stroke="{INK}" stroke-width="1.1"/>')
o.append('<defs><clipPath id="w108-c"><rect x="60.6" y="90.6" width="78.8" height="98.8"/></clipPath></defs>')
o.append('<path d="'+''.join(f'M{60+k*2.2-100} 90l100 100M{60+k*2.2} 90l-100 100' for k in range(0,84))+f'" fill="none" stroke="{DBD}" stroke-width=".35" clip-path="url(#w108-c)"/>')
CY=131.8;o.append(f'<circle cx="100" cy="{CY}" r="34.6" fill="#22407f" stroke="{DBD}" stroke-width="1.4"/>')
d=''
for i in range(60):
    a=i*6
    if 150<=a<=210 or a%30==0:continue
    d+=f'M{f(100+30.3*sin(D(a)))} {f(CY-30.3*cos(D(a)))}L{f(100+32.5*sin(D(a)))} {f(CY-32.5*cos(D(a)))}'
o.append(f'<path d="{d}" fill="none" stroke="{WH}" stroke-width=".45" stroke-linecap="butt"/>')
for r in(30.3,32.5):
    p=lambda a:f'{f(100+r*sin(D(a)))} {f(CY-r*cos(D(a)))}'
    o.append(f'<path d="M{p(211)}A{r} {r} 0 1 1 {p(149)}" fill="none" stroke="{WH}" stroke-width=".45" stroke-linecap="butt"/>')
for h in(0,1,2,3,4,8,9,10,11):
    for off in((-1.7,1.7) if h==0 else (0,)):
        a=h*30;c,s_=cos(D(a)),sin(D(a));w=1.3 if h==0 else .95
        o.append(pg([(100+x*c+r*s_,CY+x*s_-r*c) for x,r in((off,21.2),(w+off,22.8),(w+off,32.5),(-w+off,32.5),(-w+off,22.8))],ML,f' stroke="{INK}" stroke-width=".35"'))
for a in(150,210):o.append(hand(a,[(-1,30.2),(1,30.2),(1,32.6),(-1,32.6)],WH,'none',0,100,CY))   # short blocks where the bars at 5 and 7 are cut off
o.append('<rect x="97.4" y="114.2" width="5.2" height="2.2" rx="1.1" fill="#aeb9d3"/>')
o.append('<rect x="83" y="119.2" width="34" height="2" rx="1" fill="#aeb9d3"/>')
# 24-hour dial below, overlapping the round dial: 12 at the top, 24 at the bottom
TY=169.4
# NIGHT and DAY on two small plates that are cut to the curve of the 24-hour dial
for h,x,t in((-1,73.4,'NIGHT'),(1,126.2,'DAY')):
    o.append(pg([(100+h*36,176.2),(100+h*17,176.2),(100+h*13.6,183.3),(100+h*36,183.3)],'#1d3670',f' stroke="#4668ac" stroke-width=".7" stroke-linejoin="round"'))
    o.append(f'<text x="{x}" y="181.500" font-size="5" fill="{WH}">{t}</text>')
o.append(f'<circle cx="100" cy="{TY}" r="17.3" fill="#1d3670" stroke="{DBD}" stroke-width="1"/>')
o.append(f'<circle cx="100" cy="{TY}" r="12.1" fill="none" stroke="{WH}" stroke-width=".7"/>')
# the piece of the minute track at 6 runs on inside the small dial
q=lambda r,a:f'{f(100+r*sin(D(a)))} {f(CY-r*cos(D(a)))}'
o.append(f'<path d="M{q(30.3,192)}A30.3 30.3 0 0 0 {q(30.3,168)}M{q(32.5,192)}A32.5 32.5 0 0 0 {q(32.5,168)}'+''.join(f'M{q(30.3,a)}L{q(32.5,a)}' for a in(168,174,186,192))+f'" fill="none" stroke="{WH}" stroke-width=".45" stroke-linecap="butt"/>')
for x in(-1.7,1.7):o.append(f'<rect x="{f(98.9+x)}" y="{f(CY+30.3)}" width="2.2" height="2.2" fill="{WH}"/>')
o.append('<path d="'+''.join(f'M{f(100+12.1*sin(D(a)))} {f(TY-12.1*cos(D(a)))}L{f(100+15.7*sin(D(a)))} {f(TY-15.7*cos(D(a)))}' for a in range(15,360,15) if a!=180)+f'" fill="none" stroke="{WH}" stroke-width=".6" stroke-linecap="butt"/>')
o.append(f'<text x="100" y="{TY-12.8:.1f}" font-size="4" fill="{WH}">12</text>')
o.append(f'<text x="100" y="{TY+15.9:.1f}" font-size="4" fill="{WH}">24</text>')
for a,L,w in((304,19,3.8),(59,32,3.2)):
    o.append(hand(a,[(0,-6.6),(-w,1),(0,L),(w,1)],ML,INK,.5,100,CY));o.append(hand(a,[(0,-5.9),(-w+.4,1),(0,L-1.2)],MD,'none',0,100,CY))
o.append(f'<circle cx="100" cy="{CY}" r="1.4" fill="{ML}" stroke="{INK}" stroke-width=".6"/>')
o.append(hand(331,[(0,-5),(-2.4,1),(0,14.6),(2.4,1)],ML,INK,.5,100,TY))
o.append(f'<circle cx="100" cy="{TY}" r="1.3" fill="{WH}" stroke="{DBD}" stroke-width=".4"/>')
open(os.path.join(here,'back.svg'),'w').write(head+''.join(o)+'</svg>')
