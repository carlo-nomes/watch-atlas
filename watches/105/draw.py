# Cartier Tank Louis Cartier, large model ref. WGTA0011: rose gold, silvered dial with a patterned centre, brown alligator strap. Writes front.svg.
# Measured on the straight official front picture shown by Watches of Switzerland: case 25.5 mm wide = 110 units, so 1 mm = 4.31 units.
# Element numbers used by model.py are printed at the end.
import os,random
from math import sin,cos,pi,hypot,radians as D
INK='#15171c';G,GL,GD='#e2b091','#f4d6c0','#c08a6a'
S,SE,SG,ST='#4d3d37','#332723','#2f2420','#6f5a51'
DL,DC,NUM,BLU,BLD='#ecebe7','#e2e1dc','#1b1a1a','#2b4fa0','#162a5c'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
o=[];IDX={}
BW,BH=55,73.4          # half width over the side bars, half length of the bars
BI=42.4                # inner edge of the bars
RY=56                  # outer edge of the cross rails, where the strap begins
DX,DY=40.3,48.5        # half size of the dial opening
# ---- strap: brown alligator, large uneven scales in the middle, small ones along the sides, tone-on-tone stitching
def strap(v,seed):
    random.seed(seed);h0,h1=41.7,39.4
    ya,yb=140+v*RY,140+v*143
    s=f'<path d="M{f(100-h0)} {f(ya)}H{f(100+h0)}L{f(100+h1)} {f(yb)}H{f(100-h1)}Z" fill="{S}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
    a,b=(min(ya,yb)+2,max(ya,yb)-9) if v<0 else (min(ya,yb)+9,max(ya,yb)-2)
    d=f'M74 {f(a)}V{f(b)}M126 {f(a)}V{f(b)}';y=a+random.uniform(5,9)
    while y<b-4:
        k=random.uniform(-2,2);m=random.uniform(94,106);d+=f'M74 {f(y)}Q{f((74+m)/2)} {f(y+k)} {f(m)} {f(y+k*.4)}T126 {f(y-k*.6)}'
        if random.random()<.65:x=random.uniform(88,112);d+=f'M{f(x)} {f(y)}V{f(min(b,y+random.uniform(10,14)))}'
        y+=random.uniform(10,14)
    for x0,x1 in((66.5,74),(126,133.5)):
        y=a+random.uniform(2,4)
        while y<b-2:d+=f'M{x0} {f(y)}H{x1}';y+=random.uniform(5,7)
    s+=f'<path d="{d}" fill="none" stroke="{SG}" stroke-width=".9"/>'
    s+=f'<path d="M64.6 {f(a)}V{f(b)}M135.4 {f(a)}V{f(b)}" fill="none" stroke="{ST}" stroke-width="1" stroke-dasharray="2.8 2" stroke-linecap="butt"/>'
    ye=ya+v*7.5
    return f'<g>{s}<path d="M{f(100-h0+.8)} {f(ye)}H{f(100+h0-.8)}" fill="none" stroke="{SG}" stroke-width="1"/></g>'
IDX['strap']=len(o);o+=[strap(-1,5),strap(1,6)]
# ---- crown: ring of gold beads, a smooth gold collar that narrows, then a pointed blue stone
IDX['crown']=len(o)
o.append(f'<path d="M159.6 131.4L166.2 134.2V145.8L159.6 148.6Z" fill="{GL}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>')
o.append('<g>'+f'<rect x="153.6" y="130.4" width="7" height="19.2" rx="2.6" fill="{G}" stroke="{INK}" stroke-width="1.6"/>'+''.join(f'<ellipse cx="157.4" cy="{f(132.8+2.4*i)}" rx="2.2" ry="1.1" fill="{GL}" stroke="{GD}" stroke-width=".5"/>' for i in range(7))+'</g>')
o.append(f'<path d="M166.2 134.6Q171.4 135.6 173.4 138.4Q174.4 140 173.4 141.6Q171.4 144.4 166.2 145.4Z" fill="{BLU}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>')
# ---- case: two cross rails between the bars, then the two long rounded side bars that run on past the dial as lugs
IDX['rails']=len(o)
o.append(f'<rect x="{100-BI-1}" y="{140-RY}" width="{2*BI+2}" height="{2*RY}" fill="{G}" stroke="{INK}" stroke-width="1.6"/>')
o.append(f'<path d="M{100-BI} {f(140-RY+1.7)}H{100+BI}" fill="none" stroke="{GL}" stroke-width="1.6"/>')
o.append(f'<path d="M{100-BI} {f(140+RY-1.7)}H{100+BI}" fill="none" stroke="{GD}" stroke-width="1.6"/>')
IDX['bars']=len(o)
for h in(1,-1):
    X=lambda x:f(100+h*x)
    o.append(f'<path d="M{X(BI)} {f(140-BH)}H{X(BW-6.5)}Q{X(BW)} {f(140-BH)} {X(BW)} {f(140-BH+6.5)}V{f(140+BH-6.5)}Q{X(BW)} {f(140+BH)} {X(BW-6.5)} {f(140+BH)}H{X(BI)}Z" fill="{G}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    o.append(f'<path d="M{X(47)} {f(140-BH+2.6)}V{f(140+BH-2.6)}" fill="none" stroke="{GL}" stroke-width="2.8"/>')
    o.append(f'<path d="M{X(53)} {f(140-BH+7)}V{f(140+BH-7)}" fill="none" stroke="{GD}" stroke-width="1.6"/>')
# ---- dial: silvered, with a finely patterned centre inside a rectangular railway minute track
IDX['dial']=len(o)
o.append(f'<rect x="{100-DX}" y="{140-DY}" width="{2*DX}" height="{2*DY}" fill="{DL}" stroke="{INK}" stroke-width="1.2"/>')
TX,TY,tx,ty=21.9,27.8,18.9,24.8
o.append(f'<rect x="{100-tx}" y="{140-ty}" width="{2*tx}" height="{2*ty}" fill="{DC}"/>')
o.append('<defs><clipPath id="w105-c"><rect x="%s" y="%s" width="%s" height="%s"/></clipPath></defs>'%(100-tx,140-ty,2*tx,2*ty))
# wavy rings from the centre outwards: the engine-turned pattern, kept faint
d=''
for r in range(5,34,4):
    n=28;pts=[(100+(r+.5*cos(n/2*2*pi*i/180))*sin(2*pi*i/180),140-(r+.5*cos(n/2*2*pi*i/180))*cos(2*pi*i/180)) for i in range(180)]
    d+='M'+'L'.join(f'{f(x)} {f(y)}' for x,y in pts)+'Z'
o.append(f'<path d="{d}" fill="none" stroke="#cfcec8" stroke-width=".4" clip-path="url(#w105-c)"/>')
def hit(a,hw,hh):
    dx,dy=sin(D(a)),-cos(D(a));t=min(hw/abs(dx) if abs(dx)>1e-9 else 1e9,hh/abs(dy) if abs(dy)>1e-9 else 1e9);return dx*t,dy*t
d=f'M{100-TX} {140-TY}H{100+TX}V{140+TY}H{100-TX}ZM{100-tx} {140-ty}H{100+tx}V{140+ty}H{100-tx}Z'
blocks=''
for i in range(60):
    (x0,y0),(x1,y1)=hit(i*6,tx,ty),hit(i*6,TX,TY)
    if abs(abs(x0)-tx)<.01:x1=TX*(1 if x0>0 else -1);y1=y0*TX/tx
    else:y1=TY*(1 if y0>0 else -1);x1=x0*TY/ty
    if i%5:d+=f'M{f(100+x0)} {f(140+y0)}L{f(100+x1)} {f(140+y1)}'
    else:
        nx,ny=(0,1.05) if abs(abs(x0)-tx)<.01 else (1.05,0)
        blocks+='M'+'L'.join(f'{f(100+x)} {f(140+y)}' for x,y in((x0-nx,y0-ny),(x0+nx,y0+ny),(x1+nx*1.1,y1+ny*1.1),(x1-nx*1.1,y1-ny*1.1)))+'Z'
o.append(f'<path d="{d}" fill="none" stroke="{NUM}" stroke-width=".45" stroke-linecap="butt" stroke-linejoin="miter"/>')
o.append(f'<path d="{blocks}" fill="{NUM}"/>')
# ---- Roman numerals: thick and thin strokes that fan out from the centre, feet towards the centre; 4 is written IIII
IDX['numerals']=len(o)
HW=1.1   # half width of a thick stroke at the inner line
def band(side):
    """maps (u,v): u along the band at its inner line (reading direction), v 0 = foot (inner), 1 = head (outer)"""
    if side=='top':yin,yout=-30.9,-42.4;return lambda c,u,v:((c+u)*(1+v*(yout-yin)/yin),yin+v*(yout-yin))
    if side=='bottom':yin,yout=31,42.4;return lambda c,u,v:((c-u)*(1+v*(yout-yin)/yin),yin+v*(yout-yin))
    if side=='right':xin,xout=25,36.4;return lambda c,u,v:(xin+v*(xout-xin),(c+u)*(1+v*(xout-xin)/xin))
    xin,xout=-25,-36.4;return lambda c,u,v:(xin+v*(xout-xin),(c-u)*(1+v*(xout-xin)/xin))
def glyph(s):
    """strokes [(u foot, u head, half width)] and total width for a Roman numeral"""
    S=[];u=0
    for ch in s:
        if ch=='I':S.append((u+HW,u+HW,HW));u+=2*HW+1
        elif ch=='V':S.append((u+3.1,u+HW,HW));S.append((u+3.1,u+5.6,.28));u+=6.2+1.0
        elif ch=='X':S.append((u+5.4,u+HW,HW));S.append((u+.6,u+5.8,.28));u+=6.4+1.25
    w=u-1 if s[-1]=='I' else u-1.25 if s[-1]=='X' else u-1.0
    return [(a-w/2,b-w/2,h) for a,b,h in S]
NUMS=[('top','XI',-16.6),('top','XII',0),('top','I',18.5),('right','II',-17.2),('right','III',0),('right','IIII',18),
      ('bottom','V',19.7),('bottom','VI',0),('bottom','VII',-16.2),('left','VIII',20.2),('left','IX',0),('left','X',-17.2)]
for side,s,c in NUMS:
    m=band(side);d='';sf=''
    for a,b,h in glyph(s):
        P=[m(c,a-h,0),m(c,a+h,0),m(c,b+h,1),m(c,b-h,1)]
        d+='M'+'L'.join(f'{f(100+x)} {f(140+y)}' for x,y in P)+'Z'
        for uu,v in((a,0),(b,1)):                                   # thin serif at the foot and at the head of every stroke
            p,q=m(c,uu-h-.75,v),m(c,uu+h+.75,v);sf+=f'M{f(100+p[0])} {f(140+p[1])}L{f(100+q[0])} {f(140+q[1])}'
    o.append(f'<g><path d="{d}" fill="{NUM}"/><path d="{sf}" fill="none" stroke="{NUM}" stroke-width=".45" stroke-linecap="butt"/></g>')
# ---- lettering: a bar for the maker name inside the track, SWISS MADE under the VI
IDX['text']=len(o)
o.append('<rect x="86.2" y="121.4" width="27.6" height="2.3" rx="1.15" fill="#6d6b68"/>')
o.append(f'<text x="100" y="185.2" font-size="1.9" letter-spacing=".3" fill="#4b4a48">SWISS MADE</text>')
# ---- hands: two slim blued-steel swords
IDX['hands']=len(o)
def hand(a,pts,fill,st=BLD,sw=.5):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
o.append(hand(304.8,[(-.65,0),(-1.25,19),(0,23.4),(1.25,19),(.65,0)],BLU))
o.append(hand(58,[(-.65,0),(-1.2,28.6),(0,33),(1.2,28.6),(.65,0)],BLU))
o.append(f'<circle cx="100" cy="140" r="3.7" fill="{BLU}" stroke="{BLD}" stroke-width=".7"/>')
o.append('<circle cx="100" cy="140" r=".9" fill="#aebbdc"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements',IDX)
