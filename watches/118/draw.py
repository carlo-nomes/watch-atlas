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
    r=LUG+[(53,-56.2),(64.5,-55.4),(80,-31),(80,-25.2),(71.5,-22.5)]+arc(73,86)+[(75,19),(78.2,20.6),(61.6,44)]+[(x,-y) for x,y in LUG[::-1]]
    l=LUG+arc(56.2,123.8)+[(x,-y) for x,y in LUG[::-1]]
    return r+[(-x,y) for x,y in l[::-1]]
if __name__=='__main__':
    o=[]
    # bracelet: three rows, a wide polished middle row between two brushed outer rows; a solid end link fills the space between the lugs
    BH=32.6;CH=16.2
    for v in(-1,1):
        y0,y1=(-3,82) if v<0 else (198,283)
        o.append(f'<rect x="{100-BH}" y="{y0}" width="{2*BH}" height="{y1-y0}" fill="{M}" stroke="{INK}" stroke-width="2"/>')
        o.append(f'<rect x="{100-CH}" y="{y0}" width="{2*CH}" height="{y1-y0}" fill="{ML}"/>')
        end=y0 if v<0 else y1
        d=f'M{100-CH} {f(140+v*60)}V{end}M{100+CH} {f(140+v*60)}V{end}'
        for y in [140+v*(77+17*i) for i in range(4)]:d+=f'M{100-CH} {f(y)}H{100+CH}'
        for y in [140+v*(84.5+17*i) for i in range(4)]:d+=f'M{100-BH} {f(y)}H{100-CH}M{100+CH} {f(y)}H{100+BH}'
        o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.1"/>')
    # case
    o.append('<path d="M'+'L'.join(f'{f(100+x)} {f(140+y)}' for x,y in case())+f'Z" fill="{M}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    # crown at 3 under a large screw-down cap: neck, faceted barrel and a cone-shaped end. It sits a little below the middle line
    CY=142.2
    cr=f'<rect x="169.6" y="{f(CY-10.3)}" width="3.4" height="20.6" fill="{MD}" stroke="{INK}" stroke-width="1.3"/>'
    cr+=f'<rect x="172.3" y="{f(CY-16.1)}" width="10.4" height="32.2" rx="2.4" fill="{ML}" stroke="{INK}" stroke-width="1.8"/>'
    cr+='<path d="'+''.join(f'M173.4 {f(CY+y)}H181.6' for y in(-10.4,-5.2,0,5.2,10.4))+f'" fill="none" stroke="{MK}" stroke-width="1.1"/>'
    cr+=f'<path d="M187 {f(CY-15.6)}H190.4L193.9 {f(CY-11.4)}V{f(CY+11.4)}L190.4 {f(CY+15.6)}H187Z" fill="{M}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    o.append(f'<g>{cr}</g>')
    # the arm that keeps the cap on the watch: a pivot on the case, a short bar, and a ring round the neck of the cap
    o.append(f'<g><path d="M174.4 115.4H185.6L187.3 117.1V{f(CY+16.3)}H182.3V124.2H174.4A4.4 4.4 0 0 1 174.4 115.4Z" fill="{ML}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><path d="M184.8 124.6V{f(CY+15.6)}" fill="none" stroke="{MK}" stroke-width=".8"/><circle cx="174.3" cy="119.8" r="2.3" fill="{MD}" stroke="{INK}" stroke-width="1"/></g>')
    # the plate above it, marked LOCK
    o.append(f'<g><path d="M158.6 88L170.9 88.4L186.2 111.7L185.9 113.3L176.5 113.4L166.9 98.9L161.8 98.9Z" fill="{ML}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><text x="173.6" y="102.2" font-size="5.3" font-weight="bold" fill="{INK}" transform="rotate(56.7 173.6 100.4)">LOCK</text></g>')
    # turning ring: a steel edge with six short raised grips at 1, 3, 5, 7, 9 and 11, each about 27 degrees wide
    ring=[P(70.2 if abs((a/2)%60-30)<13.5 else 68.9,a/2) for a in range(720)]
    o.append(pg(ring,'#a4a9ad',f' stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"'))
    o.append(f'<circle cx="100" cy="140" r="67.8" fill="{BK}" stroke="{INK}" stroke-width=".9"/>')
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
        if i%5==0 or i in(1,59):continue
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
    o.append(f'<text x="100" y="105.3" font-size="19.6" font-weight="bold" textLength="17.6" lengthAdjust="spacingAndGlyphs" fill="{W}" stroke="#b9bdc0" stroke-width=".4">12</text>')
    # lettering: a short bar for the emblem and a bar for the name; AUTOMATIC and the depth below the centre; SWISS and MADE beside the triangle at 6
    o.append('<rect x="97.2" y="114.6" width="5.6" height="1.8" rx=".9" fill="#b4b6b8"/>')
    o.append('<rect x="83.1" y="121.5" width="33.8" height="2.2" rx="1.1" fill="#b4b6b8"/>')
    o.append(f'<text x="100" y="161.3" font-size="3.5" font-weight="bold" letter-spacing=".5" fill="#dcdcd8">AUTOMATIC</text>')
    o.append(f'<text x="100" y="165.8" font-size="3.7" font-weight="bold" fill="#dcdcd8">300m/1000ft</text>')
    for t,a in(('SWISS',193.5),('MADE',167.5)):
        x,y=P(46.4,a);o.append(f'<text x="{f(x)}" y="{f(y)}" font-size="2.3" font-weight="bold" fill="#c9c9c5" transform="rotate({a-180} {f(x)} {f(y)})">{t}</text>')
    # date between 4 and 5: a white window turned with the dial, black figure that leans the same way
    dx_,dy_=P(35.2,136.5)
    o.append(f'<g transform="rotate(46.5 {f(dx_)} {f(dy_)})"><rect x="{f(dx_-4)}" y="{f(dy_-3.5)}" width="8" height="7" fill="#0c0d0f"/><rect x="{f(dx_-3.2)}" y="{f(dy_-2.8)}" width="6.4" height="5.6" fill="#f4f4f1"/><text x="{f(dx_)}" y="{f(dy_+1.9)}" font-size="5.2" font-weight="bold" fill="{INK}">8</text></g>')
    # hands: hour hand with a broad blunt arrowhead, long tapering minute hand, both white in a steel frame with a short flared tail;
    # thin seconds hand with a red tip that starts as a small white-filled dart
    def hand(a,pts,fill,st='#3c3f44',sw=.6):
        c,s_=cos(D(a-90)),sin(D(a-90));return pg([(100+x*c-r*s_,140+x*s_+r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
    sym=lambda L:L+[(x,-r) for x,r in L[::-1]]
    HA,MA,SA=301,55.4,221.6;ST='#c9cccf'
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
