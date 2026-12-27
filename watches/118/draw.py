# Hamilton Khaki Navy Frogman Auto 42 mm, reference H77605135: steel, black dial and ring, steel bracelet. Writes front.svg.
# Ring 42 mm = 137.5 units, so 1 mm = 3.27 units. Measured on the maker's straight product photo (2000 px).
# Element order matters for model.py: 0-5 bracelet, 6 case outline with lugs, 7 crown, 8 arm with pivot, 9 plate marked LOCK, 10 ring outline, 11.. ring print, dial, hands.
import os
from math import sin,cos,radians as D
INK='#15171c';M,ML,MD,MK='#b7bbbe','#d6d9db','#8e9396','#666b70'
BK,DIAL,W='#1d1e21','#1a1b1e','#f2f2ee'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w):
    dx,dy=cos(D(a))*w/2,sin(D(a))*w/2;a0,a1=P(r0,a),P(r1,a)
    return [(a0[0]-dx,a0[1]-dy),(a0[0]+dx,a0[1]+dy),(a1[0]+dx,a1[1]+dy),(a1[0]-dx,a1[1]-dy)]
RC=70.8                                  # the round middle of the case
def arc(a0,a1,r=RC,n=24):return [(r*sin(D(a0+(a1-a0)*i/n)),-r*cos(D(a0+(a1-a0)*i/n))) for i in range(n+1)]
LUG=[(32.8,-60),(32.8,-83.5),(40.6,-83.5),(42.8,-81.3)]          # one lug, top right; the flank runs straight to the round middle
def plain():
    """the case without the crown parts, both sides alike (centre at 0,0)"""
    r=LUG+arc(56.2,123.8)+[(x,-y) for x,y in LUG[::-1]]
    return r+[(-x,y) for x,y in r[::-1]]
def case():
    """the same with the block that carries the arm at 2 and the pointed guard under the crown"""
    r=LUG+[(53.2,-53),(62.9,-54.8),(79,-31),(79,-25.2),(70.5,-21.5)]+arc(73,86)+[(74,18.4),(76.5,19.8),(76.4,23.8),(66.4,34.6),(58.6,46.8)]+[(x,-y) for x,y in LUG[::-1]]
    l=LUG+arc(56.2,123.8)+[(x,-y) for x,y in LUG[::-1]]
    return r+[(-x,y) for x,y in l[::-1]]
def half(d):
    """half width of the bracelet at this distance from the centre: 20 mm between the lugs, then narrower"""
    return 32.6-max(0,abs(d)-83)*.072
def edge(r1,r0,step=2.4,n=720):
    """edge of the turning ring: raised to r1 around 12, 2, 4, 6, 8 and 10, cut back to r0 for about 27 degrees around 1, 3, 5, 7, 9 and 11"""
    o=[]
    for i in range(n):
        a=360*i/n;k=(abs(a%60-30)-13.5)/step+.5;k=min(1,max(0,k));o.append(P(r0+(r1-r0)*k,a))
    return o
if __name__=='__main__':
    o=[]
    # bracelet: three rows, a wide polished middle row between two brushed outer rows; a solid end link fills the space between the lugs
    ch=lambda d:16.5-max(0,abs(d)-83)*.016
    for v in(-1,1):
        q=lambda x,d:(100+x,140+v*d);E=143
        o.append(pg([q(-half(58),58),q(half(58),58),q(half(83),83),q(half(E),E),q(-half(E),E),q(-half(83),83)],M,f' stroke="{INK}" stroke-width="2"'))
        o.append(pg([q(-ch(58),58),q(ch(58),58),q(ch(83),83),q(ch(E),E),q(-ch(E),E),q(-ch(83),83)],ML))
        d=''.join(f'M{f(100+h*ch(60))} {f(140+v*60)}L{f(100+h*ch(83))} {f(140+v*83)}L{f(100+h*ch(E))} {f(140+v*E)}' for h in(-1,1))
        for y in(77,92,107.5,123,138.5):d+=f'M{f(100-ch(y))} {f(140+v*y)}H{f(100+ch(y))}'
        for y in(83,99.5,116,132):d+=''.join(f'M{f(100+h*half(y))} {f(140+v*y)}H{f(100+h*ch(y))}' for h in(-1,1))
        o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.1"/>')
    # case
    o.append('<path d="M'+'L'.join(f'{f(100+x)} {f(140+y)}' for x,y in case())+f'Z" fill="{M}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    # crown at 3 under a large screw-down cap: neck, faceted barrel and a cone-shaped end. It sits a little below the middle line
    CY=142.2
    cr=f'<rect x="167.6" y="{f(CY-11.2)}" width="5" height="22.4" fill="#2b2d31" stroke="{INK}" stroke-width="1.2"/>'
    FC=(-13.4,-8.9,-3.1,3.1,8.9,13.4)                                                 # edges of the flat facets round the cap (16 in all), closer together towards the sides
    def facets(xa,xb,H,ca,cb):
        """a faceted barrel from xa to xb, light and dark facets in turn"""
        Y=(-H,)+FC+(H,);g=''
        for i,(a,b) in enumerate(zip(Y,Y[1:])):g+=f'<rect x="{f(xa)}" y="{f(CY+a)}" width="{f(xb-xa)}" height="{f(b-a)}" fill="{cb if i%2 else ca}"/>'
        return g+'<path d="'+''.join(f'M{f(xa)} {f(CY+y)}H{f(xb)}' for y in FC)+f'" fill="none" stroke="{MK}" stroke-width=".8"/>'
    cr+=facets(172.6,181,16.1,MD,ML)
    cr+='<path d="M172.6 '+f'{f(CY-16.1)}L170.8 {f(CY-12.4)}V{f(CY+12.4)}L172.6 {f(CY+16.1)}Z" fill="{MD}" stroke="{MK}" stroke-width=".6"/>'
    cr+=f'<path d="M172.6 {f(CY-16.1)}H181V{f(CY+16.1)}H172.6L170.8 {f(CY+12.4)}V{f(CY-12.4)}Z" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    cr+=facets(186,190,14.6,M,ML)
    cr+=f'<path d="M190 {f(CY-14.4)}L192.6 {f(CY-11.2)}V{f(CY+11.2)}L190 {f(CY+14.4)}Z" fill="{MD}" stroke="{MK}" stroke-width=".8"/>'
    cr+=f'<path d="M185.6 {f(CY-15.9)}H187.6L190 {f(CY-14.6)}L192.6 {f(CY-11.2)}V{f(CY+11.2)}L190 {f(CY+14.6)}L187.6 {f(CY+15.9)}H185.6Z" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    o.append(f'<g>{cr}</g>')
    # the arm that keeps the cap on the watch: a pivot on the case, a short bar, and a ring round the neck of the cap
    o.append(f'<g><path d="M172.9 115.3H184.2L185.3 116.4V{f(CY+16.5)}H180.8V125.5H172.9A4.4 5.1 0 0 1 172.9 115.3Z" fill="{ML}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><path d="M182.3 118V{f(CY+15.8)}M183.8 118V{f(CY+15.8)}" fill="none" stroke="{MK}" stroke-width=".7"/><circle cx="173" cy="120.2" r="2.5" fill="{MD}" stroke="{INK}" stroke-width="1"/></g>')
    # the plate above it, marked LOCK, with a few small grip teeth on its outer edge
    o.append(f'<g><path d="M157.4 88.6L167.9 88.8L185.2 112.6L185 113.7L174.5 113.7L165.4 99.1L160.6 99.1Z" fill="{ML}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><path d="'+''.join(f'M{f(169.4+1.45*i)} {f(90.9+2*i)}l-1.5 .3' for i in range(4))+f'" stroke="{MK}" stroke-width=".7" fill="none"/><text x="172.3" y="104" font-size="6.3" font-weight="bold" textLength="18" lengthAdjust="spacingAndGlyphs" fill="{INK}" transform="rotate(54.5 172.3 101.8)">LOCK</text></g>')
    # turning ring: a steel edge that steps in and out. It is raised at 12, 2, 4, 6, 8 and 10 and cut back at the odd hours; the black insert follows it
    o.append(pg(edge(70.4,68.8),'#c3c7ca',f' stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"'))
    o.append(pg(edge(68.7,67),BK,f' stroke="{INK}" stroke-width=".5" stroke-linejoin="round"'))
    # ring print: triangle with a dot at 12, a line at every minute, thick bars at 5, 15, 25, 35, 45 and 55, numbers 10 to 50 with their tops outwards
    d=''
    for i in range(1,60):
        if i%5==0 or i%10 in(1,9):continue
        (x0,y0),(x1,y1)=P(55.4,i*6),P(61,i*6);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
    o.append(f'<path d="{d}" fill="none" stroke="{W}" stroke-width="1.2" stroke-linecap="butt"/>')
    for i in(5,15,25,35,45,55):o.append(pg(quad(55,64.4,i*6,2.5),W))
    o.append(pg([P(56.6,0),(100+7.3,140-66.6),(100-7.3,140-66.6)],W)+f'<circle cx="100" cy="{140-63.2}" r="1.6" fill="#cfd6c8" stroke="#9aa39a" stroke-width=".4"/>')
    for n in(10,20,30,40,50):
        a=n*6;x,y=P(57.2,a)
        o.append(f'<text x="{f(x)}" y="{f(y)}" font-size="13.4" font-weight="bold" textLength="14.6" lengthAdjust="spacingAndGlyphs" fill="{W}" transform="rotate({a} {f(x)} {f(y)})">{n}</text>')
    # polished steel inner edge, then the black dial
    o.append(f'<circle cx="100" cy="140" r="54" fill="{ML}" stroke="{INK}" stroke-width="1"/>')
    o.append(f'<circle cx="100" cy="140" r="52" fill="{DIAL}" stroke="{INK}" stroke-width=".7"/>')
    d=''
    for i in range(60):
        if i%5==0 or i in(1,14,16,29,31,44,46,59):continue
        (x0,y0),(x1,y1)=P(44.2,i*6),P(48.5,i*6);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
    o.append(f'<path d="{d}" fill="none" stroke="{W}" stroke-width=".9" stroke-linecap="butt"/>')
    # markers: a large 12, triangles that point to the centre at 3, 6 and 9, framed white bars elsewhere
    fr=' stroke="#b9bdc0" stroke-width=".7" stroke-linejoin="round"'
    for h in range(1,12):
        a=h*30
        if h%3==0:
            (bx,by),(tx,ty)=P(49.5,a),P(34,a);dx,dy=cos(D(a))*5.8,sin(D(a))*5.8
            o.append(pg([(bx-dx,by-dy),(bx+dx,by+dy),(tx,ty)],W,fr))
        else:o.append(pg(quad(37.3,48.2,a,3.5),W,fr))
    # the 12 has square, open figures
    for c_,w_ in(('#b9bdc0',3.5),(W,2.7)):o.append(f'<path d="M94 91.4V105.6M97.7 93H104.6Q105.8 93 105.8 94.2V97.2Q105.8 98.4 104.6 98.4H99.2Q98 98.4 98 99.6V104H107.3" fill="none" stroke="{c_}" stroke-width="{w_}" stroke-linejoin="round" stroke-linecap="butt"/>')
    # lettering: a short bar for the emblem and a bar for the name; AUTOMATIC and the depth below the centre; SWISS and MADE beside the triangle at 6
    o.append('<rect x="97.2" y="114.6" width="5.6" height="1.8" rx=".9" fill="#b4b6b8"/>')
    o.append('<rect x="83.1" y="121.5" width="33.8" height="2.2" rx="1.1" fill="#b4b6b8"/>')
    o.append(f'<text x="100" y="161.3" font-size="3.5" font-weight="bold" textLength="24.6" fill="#dcdcd8">AUTOMATIC</text>')
    o.append(f'<text x="100" y="165.8" font-size="4.1" font-weight="bold" textLength="25.4" lengthAdjust="spacingAndGlyphs" fill="#dcdcd8">300m/1000ft</text>')
    for t,a in(('SWISS',193.5),('MADE',167.5)):
        x,y=P(43.6,a);o.append(f'<text x="{f(x)}" y="{f(y)}" font-size="2.5" font-weight="bold" fill="#c9c9c5" transform="rotate({a-180} {f(x)} {f(y)})">{t}</text>')
    # date between 4 and 5: a white window turned with the dial, black figure that leans the same way
    dx_,dy_=P(34.1,135.6)
    o.append(f'<g transform="rotate(46.5 {f(dx_)} {f(dy_)})"><rect x="{f(dx_-4)}" y="{f(dy_-3.5)}" width="8" height="7" fill="#0c0d0f"/><rect x="{f(dx_-3.2)}" y="{f(dy_-2.8)}" width="6.4" height="5.6" fill="#f4f4f1"/><text x="{f(dx_)}" y="{f(dy_+1.9)}" font-size="5.2" font-weight="bold" fill="{INK}">8</text></g>')
    # hands: hour hand with a broad blunt arrowhead, long tapering minute hand, both white in a steel frame with a short flared tail;
    # thin seconds hand with a red tip that starts as a small white-filled dart
    def hand(a,pts,fill,st='#3c3f44',sw=.6):
        c,s_=cos(D(a-90)),sin(D(a-90));return pg([(100+x*c-r*s_,140+x*s_+r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
    sym=lambda L:L+[(x,-r) for x,r in L[::-1]]
    HA,MA,SA=304.6,55.4,221.6;ST='#c9cccf'
    o.append(hand(MA,sym([(-9.2,2.7),(-3,1.7),(3,2.9),(8,2.9),(45.4,1),(46.5,.5)]),ST))
    o.append(hand(MA,sym([(8.6,1.9),(44,.5)]),W,'none',0))
    o.append(hand(HA,sym([(-9.2,2.7),(-3,1.7),(3,2.7),(8,2.7),(20.4,2),(20.4,5),(31.6,2.2),(33,1.4)]),ST))
    o.append(hand(HA,sym([(8.6,1.8),(19.4,1.2),(21.6,1.2),(21.6,3.6),(31.2,1.2),(31.8,.9)]),W,'none',0))
    o.append(hand(SA,sym([(-11,.5),(24.6,.4)]),ST,'#3c3f44',.3))
    o.append(hand(SA,sym([(24.4,1.9),(26,2.1),(33,.5),(46.6,.25)]),'#d2202a','#8a1218',.3))
    o.append(hand(SA,sym([(25.4,1.1),(26.2,1.2),(31,.3)]),W,'none',0))
    o.append(f'<circle cx="100" cy="140" r="3.7" fill="{ML}" stroke="{INK}" stroke-width=".8"/>')
    o.append(f'<circle cx="100" cy="140" r=".8" fill="{MK}"/>')
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
    print(len(o),'elements')
