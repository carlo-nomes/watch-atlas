# Patek Philippe Calatrava ref. 3919J: yellow gold, hobnail ring, white dial with black Roman numerals, small seconds. Writes front.svg.
# Case 33.5 mm = 136 units. Measured on two straight dealer photos (Analog:Shift AS11304, European Watch Company 69874).
# Hobnail ring counted on the European Watch Company photo: two rows of 140 pyramids, point to point on the same rays.
# Element order matters for model.py: 0-2 strap, 3-6 lugs, 7-8 crown, 9 case, 10-12 hobnail ring, 13-14 inner ring, 15.. dial, numerals, hands.
import os
from math import sin,cos,radians as D
INK='#15171c';G,GL,GD,GE='#d9b45a','#edd391','#b08a3c','#8f6d2a'
S,SE='#1d1e22','#34363c';W='#f7f6f1';K='#1c1c1f'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
f2=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
P=lambda r,a,cx=100,cy=140:(cx+r*sin(D(a)),cy-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f2(x)},{f2(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
o=[]
# strap: black crocodile, large scales in the middle, small ones along the sides, no sheen
for v in(-1,1):
    y=lambda d:f(140+v*d)
    o.append(f'<path d="M63.6 {y(68.6)}H136.4L133.4 {y(144)}H66.6Z" fill="{S}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
d=''
for v in(-1,1):
    y=lambda q:f(140+v*q)
    d+=f'M74.5 {y(76)}L76 {y(144)}M125.5 {y(76)}L124 {y(144)}'                       # borders of the middle field
    for q,x in((86,100),(96.5,93),(107,104),(118,96),(129.5,101)):                   # rows of large scales, uneven
        d+=f'M75 {y(q)}Q{x-12} {y(q+1.6)} {x} {y(q-.4)}T125 {y(q+.6)}'
    for q,x in((80,97),(91,108),(102,99),(112.5,90),(123.5,106),(136,95)):d+=f'M{x} {y(q+5.6)}V{y(q-4.6)}'
    for q in range(80,144,6):d+=f'M66.4 {y(q)}L74.8 {y(q+1)}M125.2 {y(q+1)}L133.6 {y(q)}'  # small side scales
o.append(f'<path d="{d}" fill="none" stroke="{SE}" stroke-width=".8"/>')
# four slim straight lugs
for h in(-1,1):
    for v in(-1,1):
        x=100+h*40.1;y0=140+v*76.2 if v<0 else 140+48
        o.append(f'<rect x="{f(x-3.05)}" y="{f(y0)}" width="6.1" height="28.2" rx="1.6" fill="{GL}" stroke="{INK}" stroke-width="1.6"/>')
# small ridged crown at 3
o.append(f'<rect x="167" y="134" width="8.2" height="12" rx="1.3" fill="{GL}" stroke="{INK}" stroke-width="1.5"/>')
o.append('<path d="'+''.join(f'M169 {f(q)}H174.4' for q in(136,138,140,142,144))+f'" fill="none" stroke="{GE}" stroke-width=".7"/>')
# case and hobnail ring: small pyramids in rows, drawn as crossing lines
o.append(f'<circle cx="100" cy="140" r="68" fill="{G}" stroke="{INK}" stroke-width="2"/>')
n=140;c=360/n;din=dout=dr=''
R3=(67.2,64.9,62.5)                                              # edges of the two rows
o.append(f'<circle cx="100" cy="140" r="64.85" fill="none" stroke="{GL}" stroke-width="4.7"/>')
def tri(a,b,c):                                                  # small triangle, written short
    q=lambda v:f(v).replace('0.','.') if abs(v)<1 else f(v)
    a,b,c=[(round(x,1),round(y,1)) for x,y in(a,b,c)];return f'M{q(a[0])} {q(a[1])}l{q(b[0]-a[0])} {q(b[1]-a[1])} {q(c[0]-b[0])} {q(c[1]-b[1])}z'
for ro,ri in zip(R3,R3[1:]):                                     # each pyramid: light flanks, dark inner face, half-dark outer face
    rm=(ro+ri)/2
    for i in range(n):
        a=i*c;din+=tri(P(ri,a),P(rm,a+c/2),P(ri,a+c));dout+=tri(P(ro,a),P(rm,a+c/2),P(ro,a+c))
o.append(f'<path d="{dout}" fill="{G}"/>')
o.append(f'<path d="{din}" fill="{GE}"/>')
# smooth stepped inner ring, white dial
o.append(f'<circle cx="100" cy="140" r="62.4" fill="{GL}" stroke="{GE}" stroke-width=".7"/>')
o.append(f'<circle cx="100" cy="140" r="59.2" fill="{GD}" stroke="none"/>')
o.append(f'<circle cx="100" cy="140" r="57.8" fill="{W}" stroke="{INK}" stroke-width=".9"/>')
# black Roman numerals that fan out from the centre: thick and thin strokes with fine serifs
H=7.8
def glyph(ch,x):
    t,u=1.45,.5;q=[]
    if ch=='I':
        q.append([(x-t/2,-H/2),(x+t/2,-H/2),(x+t/2,H/2),(x-t/2,H/2)]);ends=[(x,-H/2),(x,H/2)]
    if ch=='V':
        q.append([(x-2.25,-H/2),(x-.8,-H/2),(x+.55,H/2),(x-.5,H/2)]);q.append([(x+1.55,-H/2),(x+2.05,-H/2),(x+.3,H/2),(x-.2,H/2)]);ends=[(x-1.5,-H/2),(x+1.8,-H/2)]
    if ch=='X':
        q.append([(x-2.2,-H/2),(x-.75,-H/2),(x+2.2,H/2),(x+.75,H/2)]);q.append([(x+1.4,-H/2),(x+1.9,-H/2),(x-1.4,H/2),(x-1.9,H/2)]);ends=[(x-1.5,-H/2),(x+1.65,-H/2),(x-1.65,H/2),(x+1.5,H/2)]
    for ex,ey in ends:q.append([(ex-1.25,ey-.22),(ex+1.25,ey-.22),(ex+1.25,ey+.22),(ex-1.25,ey+.22)])
    return q
ADV={'I':3.1,'V':5.1,'X':5.3}
for n_,s in enumerate(['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']):
    a=n_*30;w=sum(ADV[c_] for c_ in s);x=-w/2;polys=[]
    for c_ in s:polys+=glyph(c_,x+ADV[c_]/2);x+=ADV[c_]
    ca,sa=cos(D(a)),sin(D(a));cx,cy=P(48.6,a);dd=''
    for q in polys:dd+='M'+'L'.join(f'{f2(cx+px*ca-py*sa)} {f2(cy+px*sa+py*ca)}' for px,py in q)+'Z'
    o.append(f'<path d="{dd}" fill="{K}"/>')
# name in two lines as plain bars, SWISS under the VI
o.append('<rect x="84" y="113.4" width="32" height="1.9" rx=".95" fill="#77767a"/>')
o.append('<rect x="93.2" y="117.6" width="13.6" height="1.5" rx=".75" fill="#8a898d"/>')
o.append(f'<text x="100" y="196.1" font-size="2.1" font-weight="bold" letter-spacing=".3" fill="{K}">SWISS</text>')
# small seconds at 6: a ring of fine marks, longer at every five seconds, no numbers
cy=164.8;d=dl=''
for i in range(60):
    (x0,y0),(x1,y1)=P(13.6 if i%5==0 else 14.1,i*6,100,cy),P(14.9,i*6,100,cy)
    if i%5==0:dl+=f'M{f2(x0)} {f2(y0)}L{f2(x1)} {f2(y1)}'
    else:d+=f'M{f2(x0)} {f2(y0)}L{f2(x1)} {f2(y1)}'
o.append(f'<path d="{d}" fill="none" stroke="{K}" stroke-width=".4"/>')
o.append(f'<path d="{dl}" fill="none" stroke="{K}" stroke-width=".6"/>')
def hand(a,pts,fill,cx=100,cy=140,sw=.4):
    c,s_=cos(D(a-90)),sin(D(a-90));return pg([(cx+x*c-r*s_,cy+x*s_+r*c) for r,x in pts],fill,f' stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"')
sym=lambda L:L+[(-r,x) for r,x in L[::-1]]
o.append(hand(52,sym([(.3,-4.4),(.3,6),(.12,13.4)]),K,100,cy,.2))
o.append(f'<circle cx="100" cy="{cy}" r="1.25" fill="{K}"/>')
# slim black leaf hands
HA,MA=302,48
o.append(hand(HA,sym([(.45,1.5),(.75,6),(1.25,13),(1.1,20),(.6,28),(.1,34.6)]),'#26272c'))
o.append(hand(MA,sym([(.45,1.5),(.7,8),(1.05,18),(.95,28),(.5,39),(.1,47.6)]),'#26272c'))
o.append(f'<circle cx="100" cy="140" r="2.8" fill="#26272c" stroke="{INK}" stroke-width=".7"/>')
o.append('<circle cx="100" cy="140" r=".9" fill="#c9c2ae"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
