# Tudor Black Bay Fifty-Eight, reference M79030N-0001: steel, black dial and ring with gold-coloured print, riveted steel bracelet. Writes front.svg.
# Ring 39 mm = 146 units, so 1 mm = 3.74 units. Measured on the maker's straight press photo of 2018 (2100 px).
# Element order matters for model.py: 0-7 bracelet, 8 case with lugs, 9 lug facets, 10 crown, 11 ring edge, 12 its teeth, 13 black ring, 14.. ring print, glass edge, dial, hands.
import os
from math import sin,cos,radians as D
INK='#15171c';M,ML,MD,MK='#b7bbbe','#d6d9db','#8e9396','#666b70'
BK,DIAL='#1c1d20','#17181a';G,GD='#cfa869','#a9843f';CR='#f1e9cc';RED='#b3262b'
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w):
    dx,dy=cos(D(a))*w/2,sin(D(a))*w/2;a0,a1=P(r0,a),P(r1,a)
    return [(a0[0]-dx,a0[1]-dy),(a0[0]+dx,a0[1]+dy),(a1[0]+dx,a1[1]+dy),(a1[0]-dx,a1[1]-dy)]
LW=37.5                                   # half the space between the lugs (20 mm)
FLANK=[(37.5,89.2),(46.4,89.2),(48.4,88.5),(49.4,86.4),(58.3,57.7),(64.6,39.5),(69.6,28.7),(72.3,20.5)]   # one lug, from the tip to the round middle
def case():
    """outline of the case with its four lugs, centre at 0,0, clockwise from the top right lug"""
    q=[(37.5,-58)]+[(x,-y) for x,y in FLANK]+[(73.9*sin(D(a)),-73.9*cos(D(a))) for a in range(77,104,2)]+[(x,y) for x,y in FLANK[::-1]]+[(37.5,58)]
    return q+[(-x,y) for x,y in q[::-1]]
ROWS=[(86.5,112.5,35.6),(112.5,138.5,33.3),(138.5,164.5,31.4)]   # outer links: from, to, half width. Each one is a step narrower
if __name__=='__main__':
    o=[]
    # riveted bracelet: wide middle row, outer links that step in at every link, a rivet head near each end of an outer link
    for v in(-1,1):
        g=''
        for y0,y1,h in ROWS[::-1]:
            a,b=sorted((140+v*y0,140+v*y1))
            for yr in(y0+5.3,y1-5.3):
                for s in(-1,1):g+=f'<circle cx="{f(100+s*(h+.5))}" cy="{f(140+v*yr)}" r="1.7" fill="{ML}" stroke="{INK}" stroke-width=".9"/>'
            g+=f'<rect x="{f(100-h)}" y="{f(a)}" width="{f(2*h)}" height="{f(b-a)}" fill="{M}" stroke="{INK}" stroke-width="1.6"/>'
        o.append(f'<g>{g}</g>')
        a,b=sorted((140+v*60,140+v*86.5))
        o.append(f'<rect x="{100-LW}" y="{f(a)}" width="{2*LW}" height="{f(b-a)}" fill="{M}" stroke="{INK}" stroke-width="1.6"/>')      # end link between the lugs
        a,b=sorted((140+v*60,140+v*150))
        o.append(f'<rect x="{100-16.8}" y="{f(a)}" width="33.6" height="{f(b-a)}" fill="{ML}" stroke="{INK}" stroke-width="1.3"/>')
        o.append('<path d="'+''.join(f'M{100-16.8} {f(140+v*y)}H{100+16.8}' for y in(83,102,128))+f'" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    # case and lugs in one piece, with the polished facet along each lug
    o.append('<path d="M'+'L'.join(f'{f(100+x)} {f(140+y)}' for x,y in case())+f'Z" fill="{M}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    o.append('<path d="'+''.join(f'M{f(100+h*46.2)} {f(140+v*86)}L{f(100+h*61.2)} {f(140+v*40.5)}' for h in(-1,1) for v in(-1,1))+f'" fill="none" stroke="{ML}" stroke-width="1.5"/>')
    # large ridged crown at 3 on a short steel tube, no guards
    cr=f'<rect x="171" y="134" width="4.6" height="12.6" fill="{MD}" stroke="{INK}" stroke-width="1.3"/>'
    cr+=f'<rect x="174.4" y="127.6" width="12.5" height="25.4" rx="2.2" fill="{ML}" stroke="{INK}" stroke-width="1.9"/>'
    cr+='<path d="'+''.join(f'M176.2 {f(130.4+2.83*i)}H186' for i in range(8))+f'" fill="none" stroke="{MK}" stroke-width=".9"/>'
    o.append(f'<g>{cr}</g>')
    # turning ring: finely toothed steel edge, black insert
    o.append(f'<circle cx="100" cy="140" r="73.7" fill="{ML}" stroke="{INK}" stroke-width="1.3"/>')
    d=''
    for i in range(150):
        (x0,y0),(x1,y1)=P(71.6,i*2.4),P(73.4,i*2.4);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width=".5"/>')
    o.append(f'<circle cx="100" cy="140" r="71.4" fill="{BK}" stroke="{INK}" stroke-width=".5"/>')
    # ring print in a gold colour: a line for each of the first 15 minutes, bars at the fives, numbers 10 to 50 with their tops outwards
    d=''
    for i in range(1,15):
        if i%5:(x0,y0),(x1,y1)=P(60.9,i*6),P(65.5,i*6);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
    o.append(f'<path d="{d}" fill="none" stroke="{G}" stroke-width="1" stroke-linecap="butt"/>')
    for i in(5,15,25,35,45,55):o.append(pg(quad(60.9,71.1,i*6,2.8),G))
    for n in(10,20,30,40,50):
        a=n*6;x,y=P(61.1,a)
        o.append(f'<text x="{f(x)}" y="{f(y)}" font-size="13.7" textLength="13.2" lengthAdjust="spacingAndGlyphs" fill="{G}" stroke="{G}" stroke-width=".35" transform="rotate({a} {f(x)} {f(y)})">{n}</text>')
    # red triangle at 12 that points to the centre, with a glowing dot in a gold-coloured rim
    o.append(pg([(100-6.7,140-70.8),(100+6.7,140-70.8),(100,140-61.2)],RED))
    o.append(f'<circle cx="100" cy="{140-67.6}" r="3" fill="#f3efe2" stroke="{G}" stroke-width="1"/>')
    # edge of the domed glass, then the matt black dial
    o.append(f'<circle cx="100" cy="140" r="59.4" fill="#63676b" stroke="{INK}" stroke-width="1"/>')
    o.append(f'<circle cx="100" cy="140" r="55" fill="{DIAL}" stroke="{INK}" stroke-width=".9"/>')
    # minute track: a thin circle with a line for every minute on its inside, heavier at the hours
    o.append(f'<circle cx="100" cy="140" r="50.6" fill="none" stroke="{G}" stroke-width=".5"/>')
    d=e=''
    for i in range(60):
        (x0,y0),(x1,y1)=P(46.6,i*6),P(50.6,i*6);s=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
        if i%5:d+=s
        else:e+=s
    o.append(f'<path d="{d}" fill="none" stroke="{G}" stroke-width=".55" stroke-linecap="butt"/>')
    o.append(f'<path d="{e}" fill="none" stroke="{G}" stroke-width="1.7" stroke-linecap="butt"/>')
    # markers: cream dots, bars at 3, 6 and 9, a long triangle at 12, each in a thin gold-coloured rim
    rim=f' stroke="{G}" stroke-width=".8" stroke-linejoin="round"'
    for h in(1,2,4,5,7,8,10,11):
        x,y=P(39.9,h*30);o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="3.9" fill="{CR}"{rim}/>')
    o.append(pg([(100-5.2,140-43.6),(100+5.2,140-43.6),(100,140-26.2)],CR,rim))
    for a in(90,180,270):o.append(pg(quad(30.2,44.1,a,4.4),CR,rim))
    # lettering: a short bar for the shield, a bar for the name, GENEVE under it; depth and two lines about the chronometer test below the centre
    o.append(f'<rect x="97.7" y="117.6" width="4.6" height="2.6" rx="1.2" fill="{GD}"/>')
    o.append(f'<rect x="89.9" y="124.3" width="20.2" height="2.6" rx="1.3" fill="{GD}"/>')
    T=lambda y,s,w,t:f'<text x="100" y="{y}" font-size="{s}" font-weight="bold" textLength="{w}" lengthAdjust="spacingAndGlyphs" fill="{G}">{t}</text>'
    o.append(T(130.6,3.1,13.6,'GENEVE'))
    o.append(T(157.8,3.4,20.6,'200m : 660ft'))
    o.append(T(161.7,3.1,28.6,'CHRONOMETER'))
    o.append(T(165.5,3.1,40.2,'OFFICIALLY CERTIFIED'))
    for a0,a1 in((188.5,182),(178,171.5)):                                              # SWISS MADE under the 6, too small to read
        (x0,y0),(x1,y1)=P(52.8,a0),P(52.8,a1);o.append(f'<path d="M{f(x0)} {f(y0)}A52.8 52.8 0 0 0 {f(x1)} {f(y1)}" fill="none" stroke="{GD}" stroke-width="1" stroke-linecap="round"/>')
    # hands: gold-coloured frames with cream filling. Hour hand with a large angular lozenge, plain pointed minute hand, thin seconds hand with a small lozenge
    def hand(a,pts,fill,st=G,sw=1):
        c,s_=cos(D(a-90)),sin(D(a-90));return pg([(100+x*c-r*s_,140+x*s_+r*c) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"' if sw else '')
    sym=lambda L:L+[(x,-r) for x,r in L[::-1]]
    HA,MA,SA=304.5,54,222
    o.append(hand(SA,sym([(-16.4,.75),(0,.6),(30,.45),(49,.25)]),G,'none',0))
    o.append(hand(SA,[(30,0),(33.2,2.9),(36.4,0),(33.2,-2.9)],CR,G,.8))
    o.append(hand(HA,sym([(0,2.1),(17.8,2.1),(23.3,8.4),(29.4,2.2),(32.3,2.2),(33.5,0)]),CR,G,1.1))
    o.append(hand(MA,sym([(0,2.1),(45.6,1.65),(49.9,0)]),CR,G,1.1))
    o.append(f'<circle cx="100" cy="140" r="4.8" fill="{G}" stroke="{INK}" stroke-width=".7"/>')
    o.append(f'<circle cx="100" cy="140" r="2.9" fill="none" stroke="{GD}" stroke-width=".6"/>')
    o.append(f'<circle cx="100" cy="140" r=".8" fill="{INK}"/>')
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
    print(len(o),'elements')
