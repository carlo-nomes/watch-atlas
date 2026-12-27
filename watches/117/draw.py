# Citizen Parawater, 1959: the 19 jewel watch in the dealer announcement of July and August 1959, steel, silver-white dial with the maker name at the top, steel bracelet.
# No size is published; with an 18 mm bracelet the case comes to about 34 mm = 138 units, so 1 mm = about 4.06 units.
# Measured on the straight photo in the 1959 dealer announcement (Plus9Time) ; colours after Citizen's own small photo of a slightly different dial.
# Element order matters for model.py: 0-5 bracelet, 6-8 crown, 9 case outline with lugs, 10 case circle, 11.. ring, glass edge, dial, hands.
import os
from math import sin,cos,radians as D
INK='#15171c';M,ML,MD,MK='#b9bdc0','#d6d9db','#8f9497','#666b70'
DIAL='#ebeae5'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
o=[]
# bracelet: two wide outer rows and three narrow rows of small bricks in the middle; a plain straight end piece with a raised bar
BH=35.2;X=[100-BH,100-BH+19,100-5.4,100+5.4,100+BH-19,100+BH]
for v in(-1,1):
    y0,y1=(-3,66.4) if v<0 else (213.6,283)
    o.append(f'<rect x="{100-BH}" y="{y0}" width="{2*BH}" height="{y1-y0}" fill="{M}" stroke="{INK}" stroke-width="2"/>')
    e0=140+v*76.4;e1=140+v*82.4       # raised end bar
    d=f'M{f(X[0])} {f(e0)}H{f(X[5])}M{f(X[0])} {f(e1)}H{f(X[5])}';hl=''
    ys=[e1+v*15.6*i for i in range(1,6)]
    for x in X[1:5]:d+=f'M{f(x)} {f(e1)}V{f(y0 if v<0 else y1)}'
    for y in ys:
        d+=f'M{f(X[0])} {f(y)}H{f(X[1])}M{f(X[4])} {f(y)}H{f(X[5])}M{f(X[1])} {f(y)}H{f(X[2])}M{f(X[3])} {f(y)}H{f(X[4])}M{f(X[2])} {f(y-v*7.8)}H{f(X[3])}'
        hl+=f'M{f(X[0]+2.5)} {f(y-v*11.6)}H{f(X[1]-2.5)}M{f(X[4]+2.5)} {f(y-v*11.6)}H{f(X[5]-2.5)}'
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.1"/>')
    o.append(f'<path d="{hl}M{f(X[0]+2)} {f((e0+e1)/2)}H{f(X[5]-2)}" fill="none" stroke="#e9ebec" stroke-width="1.6"/>')
# crown: large, ridged, with a rounded end, no guards
o.append(f'<rect x="167.5" y="135" width="3.5" height="10" fill="{MD}" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<path d="M170 130H177.4Q182.6 131.4 182.6 140Q182.6 148.6 177.4 150H170Z" fill="{ML}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')
o.append('<path d="'+''.join(f'M171 {f(y)}H{f(179.4 if abs(y-140)>6 else 181.4)}' for y in [131.9+2.3*i for i in range(8)])+f'" fill="none" stroke="{MK}" stroke-width=".9"/>')
# round case with four long straight lugs that spread a little towards the case
def lug(sx,sy):
    q=lambda x,y:f'{f(100+sx*x)} {f(140+sy*y)}'
    return [q(36.3,58.7),q(36.3,86),q(36.3,87.6),q(38,87.6),q(43.3,87.6),q(45.4,87.6),q(45.6,85.4),q(47.8,70),q(50.3,47.2)]
a=lug(-1,-1);b=lug(1,-1);c=lug(1,1);d_=lug(-1,1)
def run(p,rev=False):
    if not rev:return f'L{p[0]}L{p[1]}Q{p[2]} {p[3]}L{p[4]}Q{p[5]} {p[6]}L{p[7]}L{p[8]}'
    return f'L{p[8]}L{p[7]}L{p[6]}Q{p[5]} {p[4]}L{p[3]}Q{p[2]} {p[1]}L{p[0]}'
path=f'M{a[8]}'+run(a,True)[len('L'+a[8]):]+f'A69 69 0 0 1 {b[0]}'+run(b)[len('L'+b[0]):]+f'A69 69 0 0 1 {c[8]}'+run(c,True)[len('L'+c[8]):]+f'A69 69 0 0 1 {d_[0]}'+run(d_)[len('L'+d_[0]):]+f'A69 69 0 0 1 {a[8]}Z'
o.append(f'<path d="{path}" fill="{M}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
o.append(f'<circle cx="100" cy="140" r="69" fill="{ML}" stroke="{INK}" stroke-width="2"/>')
# wide sloping polished ring in two bands, pale edge of the domed plastic glass, silver-white dial
o.append(f'<circle cx="100" cy="140" r="62.5" fill="#c4c8cb" stroke="{MK}" stroke-width=".8"/>')
o.append(f'<circle cx="100" cy="140" r="56.6" fill="#dde1e3" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<circle cx="100" cy="140" r="53.6" fill="{DIAL}" stroke="#8d9093" stroke-width=".7"/>')
# raised steel daggers that point to the centre, one bright and one dark half; a double one at 12
def dagger(a,r0,r1,w,off=0):
    dx,dy=cos(D(a)),sin(D(a));(tx,ty),(bx,by)=P(r0,a),P(r1,a);tx+=dx*off;ty+=dy*off;bx+=dx*off;by+=dy*off
    L=(bx-dx*w/2,by-dy*w/2);R=(bx+dx*w/2,by+dy*w/2)
    return pg([(tx,ty),L,(bx,by)],'#e6e8e9')+pg([(tx,ty),(bx,by),R],'#7b8186')+pg([(tx,ty),L,R],'none',f' stroke="#4f5358" stroke-width=".55" stroke-linejoin="round"')
for h in range(12):
    if h==0:o.append('<g>'+dagger(0,41.2,52,5.6,-2.9)+dagger(0,41.2,52,5.6,2.9)+'</g>')
    else:o.append('<g>'+dagger(h*30,39.8,52,6)+'</g>')
# lettering as on the 1959 announcement: the maker name in script with a small line about the jewels under it, three short lines below the centre
for y,wd,h,c in((116,35,2.7,'#74777b'),(121,22.5,1.3,'#8b8e91'),(159.9,32,1.8,'#84878b'),(163.5,27,1.5,'#8b8e91'),(167,22,1.4,'#8b8e91')):
    o.append(f'<rect x="{f(100-wd/2)}" y="{f(y-h/2)}" width="{f(wd)}" height="{h}" rx="{h/2:g}" fill="{c}"/>')
# hands: slim steel dauphine hands, thin seconds needle
def hand(a,pts,fill,st='#4b4f54',sw=.6):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
HA,MA,SA=304.3,52,208
for a_,Ln,w in((HA,35.5,2.8),(MA,51.5,2.4)):
    o.append(hand(a_,[(0,-7),(-w,0),(0,Ln),(w,0)],'#7f858a'))
    o.append(hand(a_,[(0,-6.2),(-w+.4,0),(0,Ln-1.2)],'#dfe2e4','none',0))
o.append(hand(SA,[(-.35,-17),(-.35,49.5),(.35,49.5),(.35,-17)],'#8a8f93','#4b4f54',.3))
o.append(f'<circle cx="100" cy="140" r="2.3" fill="{ML}" stroke="{INK}" stroke-width=".8"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
