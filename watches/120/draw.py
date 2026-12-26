# Breguet Classique 5157, reference 5157BB/11/9V6: white gold, silvered gold dial engraved by hand, black alligator strap. Writes front.svg.
# Case 38 mm = 138 units, so 1 mm = 3.63 units. Measured on the maker's straight product photo (2688 x 3840 px).
# Element order matters for model.py: 0-1 strap, 2 lugs with screw heads, 3 crown, 4 case, 5-6 rounded rim, 7.. dial, numerals, hands.
import os
from math import sin,cos,radians as D,sqrt
INK='#15171c';M,ML,MD,MK='#c3c7ca','#e2e4e6','#9aa0a4','#6f757a'
ST,SE,SS='#24262b','#3f434a','#3a3d43'          # black leather, seams between the scales, stitching
DI,DR,DC='#e7e8e6','#d2d4d3','#eceded';BE='#9da1a2';BL='#1d6288';NUM='#17191d'
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
half=lambda d:36.2-(abs(d)-66)*6.6/76             # half width of the strap at this distance from the centre
if __name__=='__main__':
    o=[]
    # strap: black alligator with a few large scales in the middle, small ones along the sides, stitching in the same colour
    for v,cx,(xa,xb) in((-1,0,(-16,9.5)),(1,1,(-9,12))):
        e=lambda x,d:f'{f(100+x)} {f(140+v*d)}'
        g=f'<path d="M{e(-half(66),66)}L{e(half(66),66)}L{e(half(143),143)}L{e(-half(143),143)}Z" fill="{ST}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
        s=f'M{e(cx,72)}L{e(cx+.6,84)}L{e(cx-.3,96)}'                                   # seam down the middle of the first two scales
        s+=f'M{e(-26.5,91)}Q{e(-22,97)} {e(-8,98.5)}Q{e(8,99.5)} {e(20,97)}Q{e(25,95.5)} {e(26.5,91)}'   # arched seam across
        s+=f'M{e(xa,98.6)}L{e(xa+1,112)}L{e(xa-.6,126)}L{e(xa+.4,143)}M{e(xb,98.4)}L{e(xb-.8,113)}L{e(xb+.5,128)}L{e(xb-.2,143)}'
        s+=f'M{e(xa+.6,119)}Q{e((xa+xb)/2,121.5)} {e(xb-.2,120)}'
        for h in(-1,1):                                                              # borders of the small side scales
            s+=f'M{e(h*27.5,74)}L{e(h*26.5,91)}L{e(h*25.6,108)}L{e(h*24.8,125)}L{e(h*24,143)}'
            for d in(82,91,100,109.5,118,127.5,136):s+=f'M{e(h*(27.2-(d-74)*.05),d)}L{e(h*(half(d)-.6),d+h*.8)}'
        g+=f'<path d="{s}" fill="none" stroke="{SE}" stroke-width=".8" stroke-linecap="round" stroke-linejoin="round"/>'
        g+=f'<path d="M{e(-half(75)+2.6,75)}L{e(-half(143)+2.6,143)}M{e(half(75)-2.6,75)}L{e(half(143)-2.6,143)}" fill="none" stroke="{SS}" stroke-width=".7" stroke-dasharray="2.4 1.6"/>'
        o.append(f'<g>{g}</g>')
    # four thin straight lugs, soldered to the case side, each with the head of the strap screw on its outer side
    g=''
    for h in(-1,1):
        for v in(-1,1):
            x0,x1=sorted((100+h*36.5,100+h*43.1));y0,y1=sorted((140+v*50,140+v*81))
            g+=f'<rect x="{f(100+h*43.4-.9)}" y="{f(140+v*73.6-1.4)}" width="1.8" height="2.8" rx=".6" fill="{MD}" stroke="{INK}" stroke-width=".8"/>'
            g+=f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(x1-x0)}" height="{f(y1-y0)}" rx="1.3" fill="{ML}" stroke="{INK}" stroke-width="1.7"/>'
            g+=f'<path d="M{f(100+h*38.3)} {f(140+v*60)}V{f(140+v*79.4)}" fill="none" stroke="{M}" stroke-width=".9"/>'
    o.append(f'<g>{g}</g>')
    # small flat crown at 3 with fine ridges
    cr=f'<rect x="167" y="131.2" width="10" height="17.6" rx="2" fill="{ML}" stroke="{INK}" stroke-width="1.7"/>'
    cr+='<path d="'+''.join(f'M170.2 {f(140+8*sin(D(-75+25*i)))}H176' for i in range(7))+f'" fill="none" stroke="{MK}" stroke-width=".7"/>'
    o.append(f'<g>{cr}</g>')
    # case: a narrow, rounded and polished rim round a wide dial
    o.append(f'<circle cx="100" cy="140" r="69" fill="{ML}" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<circle cx="100" cy="140" r="66.4" fill="none" stroke="#f4f5f6" stroke-width="1.6"/>')
    o.append(f'<circle cx="100" cy="140" r="63.4" fill="none" stroke="{M}" stroke-width="2.6"/>')
    o.append(f'<circle cx="100" cy="140" r="61.8" fill="{DI}" stroke="{INK}" stroke-width=".9"/>')
    # from the edge inwards: a beaded band, a dot for every minute with a small pearl at the hours, a second beaded band
    o.append(f'<circle cx="100" cy="140" r="58.8" fill="none" stroke="{BE}" stroke-width="1.2" stroke-dasharray=".8 .74"/>')
    g=''
    for i in range(60):
        x,y=P(56.4,i*6)
        g+=f'<circle cx="{f(x)}" cy="{f(y)}" r=".8" fill="#f3f4f4" stroke="{MK}" stroke-width=".45"/>' if i%5==0 else f'<circle cx="{f(x)}" cy="{f(y)}" r=".52" fill="{NUM}"/>'
    o.append(f'<g>{g}</g>')
    # the brushed ring for the hours, edged with fine beading on both sides
    o.append(f'<circle cx="100" cy="140" r="54.1" fill="{DR}" stroke="{BE}" stroke-width=".9" stroke-dasharray=".7 .66"/>')
    o.append(f'<circle cx="100" cy="140" r="53.5" fill="none" stroke="#b9bcbc" stroke-width=".35"/>')
    # centre: hobnail pattern of tiny pyramids. Its rows run diagonally, 1.46 units (0.4 mm) apart, one side of each pyramid in the shade
    o.append(f'<circle cx="100" cy="140" r="44.9" fill="{DC}" stroke="{BE}" stroke-width=".9" stroke-dasharray=".7 .66"/>')
    R=44.2;n=30
    for sx,col,wd in((-1,'#b1b5b7',.4),(1,'#8f9496',.45)):
        d=''
        for k in range(-n,n+1):
            c=k*1.46;a=.7071
            if abs(c)>=R-1:continue
            hh=sqrt(R*R-c*c);x0,y0=sx*(c*a-hh*a),(c*a+hh*a);x1,y1=sx*(c*a+hh*a),(c*a-hh*a)
            d+=f'M{f(100+x0)} {f(140+y0)}L{f(100+x1)} {f(140+y1)}'
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{wd}"/>')
    # two curved plates cut into the pattern: the maker name under 12 and the individual number above 6, both drawn as bars
    def plate(a0,a1,r0,r1,flip):
        pts=[P(r1,a) for a in [a0+(a1-a0)*i/16 for i in range(17)]]
        m=P((r0+r1)/2+ (.2),a1+flip*1.6);pts+=[m]+[P(r0,a) for a in [a1-(a1-a0)*i/16 for i in range(17)]]+[P((r0+r1)/2+.2,a0-flip*1.6)]
        return pg(pts,DR,f' stroke="#a3a7a8" stroke-width=".5" stroke-linejoin="round"')
    o.append(plate(-27,27,36.8,43.6,-1));o.append(plate(154,206,36.4,43.6,-1))
    def cbar(r,a0,a1,w,c):
        (x0,y0),(x1,y1)=P(r,a0),P(r,a1);return f'<path d="M{f(x0)} {f(y0)}A{r} {r} 0 0 {1 if a1>a0 else 0} {f(x1)} {f(y1)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    o.append(cbar(40.4,-18.5,18.5,2.4,'#55595d'))                                      # the lettering follows the curve of the dial
    o.append(cbar(40.6,196.5,164,2.4,'#55595d'))
    # two faint engraved signatures beside the 12, and a tiny line of text under the 6
    for a in(-15.6,15.6):
        x,y=P(49.9,a);o.append(f'<rect x="{f(x-3.3)}" y="{f(y-.5)}" width="6.6" height="1" rx=".5" fill="#c1c4c4" transform="rotate({a} {f(x)} {f(y)})"/>')
    (x0,y0),(x1,y1)=P(58.9,190.5),P(58.9,169.5)
    o.append(f'<path d="M{f(x0)} {f(y0)}A58.9 58.9 0 0 0 {f(x1)} {f(y1)}" fill="none" stroke="{DI}" stroke-width="2.2"/><path d="M{f(P(58.6,189.5)[0])} {f(P(58.6,189.5)[1])}A58.6 58.6 0 0 0 {f(P(58.6,170.5)[0])} {f(P(58.6,170.5)[1])}" fill="none" stroke="#6d7174" stroke-width=".8" stroke-linecap="round"/>')
    # black Roman numerals that stand with their feet towards the centre, IIII for the 4
    # drawn stroke by stroke: thick and thin lines with fine serifs, 6.5 units high
    r0,r1=46,52.5;ADV={'I':2,'V':4.2,'X':4.2}
    for h,t in enumerate(['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']):
        a=h*30;c_,s_=cos(D(a)),sin(D(a));q=lambda x,r:(100+x*c_+r*s_,140+x*s_-r*c_);g=''
        def st(x0,y0,x1,y1,w):
            return 'M'+'L'.join(f'{f(u)} {f(v)}' for u,v in(q(x0-w/2,y0),q(x0+w/2,y0),q(x1+w/2,y1),q(x1-w/2,y1)))+'Z'
        x=-sum(ADV[k] for k in t)/2
        for k in t:
            m=x+ADV[k]/2;x+=ADV[k]
            if k=='I':g+=st(m,r0,m,r1,.95)+st(m,r0,m,r0+.35,1.8)+st(m,r1-.35,m,r1,1.8)
            elif k=='V':g+=st(m-1.3,r1,m+.1,r0,.95)+st(m+1.3,r1,m+.1,r0,.35)+st(m-1.3,r1-.35,m-1.3,r1,1.9)+st(m+1.3,r1-.35,m+1.3,r1,1.4)
            else:g+=st(m-1.35,r1,m+1.35,r0,.95)+st(m+1.35,r1,m-1.35,r0,.35)+''.join(st(m+sx*1.35,ry,m+sx*1.35,ry+.35,1.6) for sx in(-1,1) for ry in(r0,r1-.35))
        o.append(f'<path d="{g}" fill="{NUM}"/>')
    # blued steel hands: a slim stem, a round disc with an off-centre hole near the tip (thick on the side of the stem, thin on the side of the point), then a sharp point; no seconds hand
    def hand(a,L,rc,rr,hc,hr,w0,w1,wt):
        c,s_=cos(D(a-90)),sin(D(a-90));q=lambda x,r:(100+x*c-r*s_,140+x*s_+r*c)
        X,Y=q(rc,0);u,v=q(hc,0)
        ring=f'<path d="M{f(X-rr)} {f(Y)}a{rr} {rr} 0 1 0 {2*rr} 0a{rr} {rr} 0 1 0 {-2*rr} 0ZM{f(u-hr)} {f(v)}a{hr} {hr} 0 1 0 {2*hr} 0a{hr} {hr} 0 1 0 {-2*hr} 0Z" fill="{BL}" fill-rule="evenodd"/>'
        return pg([q(0,w0),q(rc-rr+.3,w1),q(rc-rr+.3,-w1),q(0,-w0)],BL)+pg([q(rc+rr-.35,wt),q(L,.08),q(L,-.08),q(rc+rr-.35,-wt)],BL)+ring
    o.append(f'<g>{hand(302.4,46,32,3.45,32.75,2.3,.75,.55,1.15)}</g>')
    o.append(f'<g>{hand(47.6,56,42.5,2.55,42.8,1.8,.6,.4,.75)}</g>')
    o.append(f'<circle cx="100" cy="140" r="3.6" fill="{BL}" stroke="#123c58" stroke-width=".6"/>')
    o.append('<circle cx="100" cy="140" r="1.4" fill="#d9dcde" stroke="#123c58" stroke-width=".4"/>')
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
    print(len(o),'elements')
