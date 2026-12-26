# Grand Seiko 44GS, reference 4420-9000, steel, later dial with the small symbol under the name. Writes front.svg.
# Case 37.9 mm = 138 units, so 1 mm = 3.64 units. Measured on a straight dealer photo (Belmont Watches) and checked on the Phillips photo.
# Element order matters for model.py: 0-5 strap, 6-8 crown, 9 case outline with lugs, 10 flat top face, 11 ring, 12.. glass edge, dial, hands.
import os,random
from math import sin,cos,pi,atan2,acos,hypot,degrees,radians as D
INK='#15171c';M,ML,MD,MK='#b7bbbe','#d3d6d8','#8e9396','#6a6f74'
S,SE,ST='#4a2f25','#33201a','#2a1a15'
DIAL='#e8e8e4'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w,off=0,cut=0):
    dx,dy=cos(D(a)),sin(D(a));a0,a1=P(r0,a),P(r1,a);l,r=off-w/2,off+w/2
    return [(a0[0]+dx*l,a0[1]+dy*l),(a0[0]+dx*r,a0[1]+dy*r),(a1[0]+dx*r,a1[1]+dy*r),(a1[0]+dx*l,a1[1]+dy*l)]
o=[];random.seed(116)
# strap: dark brown crocodile leather, 18 mm between the lugs, a few large uneven scales, dark stitching along the sides
SH=33.2
for v,y0,y1 in((-1,-3,69.5),(1,210.5,283)):
    o.append(f'<rect x="{100-SH}" y="{y0}" width="{2*SH}" height="{y1-y0}" fill="{S}" stroke="{INK}" stroke-width="2"/>')
    d='';ya=y0+1.5 if v>0 else y1-1.5;y=ya+v*9      # the first bit near the case stays smooth
    while (y<y1 if v>0 else y>y0):
        h=random.uniform(9,14);w=random.uniform(12,15)
        d+=f'M{f(100-w)} {f(y)}Q100 {f(y+v*random.uniform(-1.6,1.6))} {f(100+w)} {f(y)}'
        d+=f'M{f(100-w)} {f(y)}V{f(y+v*h)}M{f(100+w)} {f(y)}V{f(y+v*h)}'
        for hh in(-1,1):
            for k in range(2):
                yy=y+v*h*(k+random.uniform(.3,.7))/2;d+=f'M{f(100+hh*w)} {f(yy)}L{f(100+hh*(SH-4.5))} {f(yy+random.uniform(-1.5,1.5))}'
        y+=v*h
    o.append(f'<path d="{d}" fill="none" stroke="{SE}" stroke-width=".9"/>')
    ys,ye=(y0+12,y1) if v>0 else (y0,y1-12)
    o.append(f'<path d="M{100-SH+3.6} {ys}V{ye}M{100+SH-3.6} {ys}V{ye}" fill="none" stroke="{ST}" stroke-width="1" stroke-dasharray="3.2 2" stroke-linecap="butt"/>')
# crown: large and ridged, its inner end sunk into the case side
o.append(f'<rect x="166" y="134" width="4" height="12" fill="{MD}" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<rect x="167.6" y="129.6" width="11.2" height="20.8" rx="2.2" fill="{ML}" stroke="{INK}" stroke-width="1.8"/>')
o.append('<path d="'+''.join(f'M168.8 {f(y)}H177.7' for y in [131.9+2.3*i for i in range(8)])+f'" fill="none" stroke="{MK}" stroke-width=".9"/>')
# case: straight slanted flanks from the lug tips to the widest part, a shallow curve in the middle, a straight slab between the lugs
TX,TY,IN,SL=43.6,78,33.6,69.6           # lug tip outer corner, strap half width, slab between the lugs
KX,KY=64.3,25.5                          # where the straight flank meets the curve
def outline():                           # each lug tip is cut off at a slant
    Q=[(IN,-TY),(37,-TY),(TX-2,-TY+1.9),(TX,-TY+3.9),(KX,-KY),None,(KX,KY),(TX,TY-3.9),(TX-2,TY-1.9),(37,TY),(IN,TY),(IN,SL)]
    def side(s_,L):
        o_='';k=0
        while k<len(L):
            if L[k] is None:
                e=L[k+1];y=1 if e[1]>0 else -1;o_+=f'Q{f(100+s_*69)} {f(140-y*14.5)} {f(100+s_*69)} 140Q{f(100+s_*69)} {f(140+y*14.5)} {f(100+s_*e[0])} {f(140+e[1])}';k+=2;continue
            o_+=f'L{f(100+s_*L[k][0])} {f(140+L[k][1])}';k+=1
        return o_
    return 'M'+side(1,Q)[1:]+side(-1,[(IN,SL)]+Q[:-1][::-1])+f'L{f(100-IN)} {f(140-SL)}L{f(100+IN)} {f(140-SL)}Z'
o.append(f'<path d="{outline()}" fill="{ML}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
# flat brushed face between the lugs, a little wider than the strap; outside its straight edge lies the large polished facet of each lug
RB=65.5
top=[(IN,-SL),(IN,-TY+1),(37.2,-TY+1),(38.3,-54),(38.3,54),(37.2,TY-1),(IN,TY-1),(IN,SL),(-IN,SL),(-IN,TY-1),(-37.2,TY-1),(-38.3,54),(-38.3,-54),(-37.2,-TY+1),(-IN,-TY+1),(-IN,-SL)]
o.append(pg([(100+x,140+y) for x,y in top],M,f' stroke="{MK}" stroke-width=".8" stroke-linejoin="round"'))
# wide flat polished ring, tall edge of the box-shaped plastic glass, silver dial
o.append(f'<circle cx="100" cy="140" r="{RB}" fill="#dfe2e4" stroke="{INK}" stroke-width="1.6"/>')
o.append(f'<circle cx="100" cy="140" r="60.3" fill="#c3c9cd" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="57" fill="none" stroke="#eef1f2" stroke-width="1.8"/>')
o.append(f'<circle cx="100" cy="140" r="53.6" fill="{DIAL}" stroke="#878c90" stroke-width=".7"/>')
# minute track: fine short black lines, well inside the edge; the hour lines are a little thicker and sit just beyond the bars
for sel,w_ in((0,.55),(1,.95)):
    d=''
    for i in range(60):
        if (i%5==0)!=bool(sel):continue
        (x0,y0),(x1,y1)=P(48.9,i*6),P(50.8,i*6);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
    o.append(f'<path d="{d}" fill="none" stroke="#2c2e33" stroke-width="{w_}"/>')
# raised steel bars with a flat top and bevelled sides: a double-width bar with a groove at 12, single wide bars elsewhere
for h in range(12):
    a=h*30;w=8.4 if h==0 else 4.3
    o.append(pg(quad(34.4,48.6,a,w),'#eceeef',f' stroke="#55595e" stroke-width=".6" stroke-linejoin="round"'))
    if h==0:
        for s in(-1,1):o.append(pg(quad(35.5,47.5,a,2.4,s*2),'#868c91'))
    else:o.append(pg(quad(35.5,47.5,a,2.2),'#868c91'))
# lettering: a raised bar for the name at the top; below the centre a short bar for the emblem, a bar for the name, a dot-sized bar for the symbol
o.append('<rect x="87.7" y="114.7" width="24.6" height="3.4" rx="1.2" fill="#9ea3a7" stroke="#6a6f74" stroke-width=".4"/>')
o.append('<rect x="96.4" y="155.6" width="7.2" height="3.6" rx="1.8" fill="#6f7277"/>')
o.append('<rect x="86.8" y="162.7" width="26.4" height="2.2" rx="1.1" fill="#6f7277"/>')
o.append('<rect x="98.2" y="167.7" width="3.6" height="1.6" rx=".8" fill="#6f7277"/>')
# hands: wide faceted dauphine hands with a bright and a dark half, thin steel seconds needle
def hand(a,pts,fill,st='#4b4f54',sw=.6):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
HA,MA,SA=304,50,127
for a,Ln,w in((HA,33,2.7),(MA,48,2.2)):
    o.append(hand(a,[(1.4,-10.2),(-1.4,-10.2),(-w,0),(0,Ln),(w,0)],'#8f959a'))
    o.append(hand(a,[(0,-9.6),(-1,-9.6),(-w+.4,0),(0,Ln-1.2)],'#e4e7e9','none',0))
o.append(hand(SA,[(-.35,-14.2),(-.35,50),(.35,50),(.35,-14.2)],'#aeb3b7','#4b4f54',.3))
o.append(f'<circle cx="100" cy="140" r="2.4" fill="{ML}" stroke="{INK}" stroke-width=".8"/>')
o.append(f'<circle cx="100" cy="140" r=".8" fill="#b79a5a"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
