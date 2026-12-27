# Omega Speedmaster CK2915-1 (1957/58): steel, engraved steel speed ring, broad arrow hands, flat-link steel bracelet. Writes front.svg.
# Measured on two straight dealer photos (Menta Watches IMG_7120, Analog:Shift AS04480): ring 39 mm = 138 units, so 1 mm = 3.54 units.
# Element numbers used by model.py are printed at the end.
import os
from math import sin,cos,radians as D,atan2,acos,degrees,hypot
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
INK='#15171c';M,ML,MD='#bdc2c6','#d9dcdf','#8f959a';BZ='#a9aeb2';BT='#34373b'
DIAL,SUB,WH='#17181a','#1e1f22','#eceae3';LU='#dfbd62';HS='#c5c9cc'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a,c=(100,140):(c[0]+r*sin(D(a)),c[1]-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w,c=(100,140)):
    dx,dy=cos(D(a))*w/2,sin(D(a))*w/2;a0,a1=P(r0,a,c),P(r1,a,c)
    return [(a0[0]-dx,a0[1]-dy),(a0[0]+dx,a0[1]+dy),(a1[0]+dx,a1[1]+dy),(a1[0]-dx,a1[1]-dy)]
def tick(r0,r1,a,c=(100,140)):(x0,y0),(x1,y1)=P(r0,a,c),P(r1,a,c);return f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
def txt(s,r,a,size,fill,rot=0,c=(100,140),w='normal'):
    x,y=P(r,a,c);return f'<text x="{f(x)}" y="{f(y+size*.36)}" font-size="{size}" fill="{fill}"'+(f' font-weight="{w}"' if w!='normal' else '')+(f' transform="rotate({f(rot)} {f(x)} {f(y)})"' if rot else '')+f'>{s}</text>'
o=[];IDX={}
R=69;HW=33.7;TIP=83
# ---- end link, then the flat-link bracelet: a middle row of wide brushed links that starts between the lugs,
# and two rows of small links that start at the lug tips, half a link further
for v in(-1,1):
    IDX['band_top' if v<0 else 'band_bottom']=len(o)
    Y=lambda d:140+v*d
    half=lambda d:31.7-(d-TIP)*.04
    arc=[(100+x,Y((70.2**2-x*x)**.5)) for x in [HW-2*HW*i/16 for i in range(17)]]
    o.append(pg([(100-HW,Y(TIP)),(100+HW,Y(TIP))]+arc,M,f' stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"'))
    o.append(f'<path d="M81.2 {f(Y(TIP))}V{f(Y(67.6))}M118.8 {f(Y(TIP))}V{f(Y(67.6))}" fill="none" stroke="{INK}" stroke-width="1.1"/>')
    g=''
    for h in(-1,1):                                                # outer rows
        for d0 in [TIP+.8+18.6*k for k in range(4)]:
            x0=100+h*19.6;x1=100+h*half(d0+8.6)
            g+=f'<rect x="{f(min(x0,x1))}" y="{f(min(Y(d0),Y(d0+17.2)))}" width="{f(abs(x1-x0))}" height="17.2" rx=".8" fill="{ML}" stroke="{INK}" stroke-width="1.4"/>'
    for d0 in [75+18.6*k for k in range(4)]:                       # middle row
        g+=f'<rect x="81.2" y="{f(min(Y(d0),Y(d0+17.2)))}" width="37.6" height="17.2" rx=".8" fill="{M}" stroke="{INK}" stroke-width="1.4"/>'
    o.append(f'<g>{g}</g>')
# ---- crown: wide, ridged, no guards
IDX['crown']=len(o)
o.append(f'<rect x="167" y="135" width="4" height="10" fill="{MD}" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<rect x="170.2" y="128.8" width="10" height="22.4" rx="2.2" fill="{ML}" stroke="{INK}" stroke-width="1.8"/>')
o.append('<path d="'+''.join(f'M171.2 {f(y)}H179.2' for y in [131.2+2.52*i for i in range(8)])+'" fill="none" stroke="#5e6266" stroke-width=".9"/>')
# ---- two round pump pushers at 2 and 4, pointing away from the centre: neck, then a plain flat-ended cap
IDX['pushers']=len(o)
for a in(66,114):
    o.append(pg(quad(66,75,a,5.4),MD,f' stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"'))
    o.append(pg(quad(74.2,84.6,a,10),ML,f' stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"'))
# ---- case: round, with straight flanks running to four straight lugs with a flat end
IDX['case']=len(o)
tipx,tipin=42.5,34.2
t0=degrees(atan2(tipx,TIP));tt=degrees(acos(R/hypot(tipx,TIP)));ta=t0+tt
tp=(R*sin(D(ta)),-R*cos(D(ta)))
lug=lambda sx,sy:Polygon([(sx*tipin,sy*40),(sx*tipin,sy*(TIP-.6)),(sx*(tipin+.6),sy*TIP),(sx*(tipx-.5),sy*TIP),(sx*(tipx+.3),sy*(TIP-1)),(sx*tp[0],-sy*tp[1]),(sx*20,0)])
U=unary_union([Point(0,0).buffer(R,64)]+[lug(sx,sy) for sx in(-1,1) for sy in(-1,1)])
out=[(x,y) for x,y in list(U.simplify(.05).exterior.coords)[:-1]]
o.append(pg([(100+x,140+y) for x,y in out],M,f' stroke="{INK}" stroke-width="2" stroke-linejoin="round"'))
# polished bevel along the outside of each lug
d=''
for sx in(-1,1):
    for sy in(-1,1):d+=f'M{f(100+sx*(tipx-2.6))} {f(140+sy*(TIP-1.2))}L{f(100+sx*58.4)} {f(140+sy*37.5)}'
o.append(f'<path d="{d}" fill="none" stroke="{ML}" stroke-width="1.5"/>')
# ---- wide brushed steel ring with the engraved speed scale, base 1000
IDX['ring']=len(o)
o.append(f'<circle cx="100" cy="140" r="{R}" fill="{BZ}" stroke="{INK}" stroke-width="2"/>')
o.append(f'<circle cx="100" cy="140" r="67.3" fill="none" stroke="#c3c7ca" stroke-width=".8"/>')
TA=[300,275,250,225,200,190,180,170,160,150,140,130,120,110,100,90,85,80,75,70,65,60]
ang=lambda n:(21600/n)%360
o.append('<path d="'+''.join(tick(60.3,61.2,ang(n)) for n in TA)+f'" fill="none" stroke="{BT}" stroke-width=".7"/>')
for n in TA:
    a=ang(n);k=abs(sin(D(a)))                                     # the numbers stand upright; at the sides they need the whole width of the ring
    o.append(txt(n,64.6-.2*k,a,(4.3 if n>=100 else 4.5)-.55*k,BT,0,w='bold'))
for i,ch in enumerate('TACHYMÈTRE BASE 1000'):
    if ch!=' ':o.append(txt(ch,64.5,11+2.6*i,3.7,BT,11+2.6*i,w='bold'))
# ---- glass edge, then the black dial with a lower outer step
IDX['dial']=len(o)
o.append(f'<circle cx="100" cy="140" r="59.6" fill="#c5cace" stroke="{INK}" stroke-width="1.3"/>')
o.append(f'<circle cx="100" cy="140" r="56.4" fill="none" stroke="#e9ecee" stroke-width="1.8"/>')
o.append(f'<circle cx="100" cy="140" r="52.4" fill="{DIAL}" stroke="{INK}" stroke-width=".9"/>')
o.append(f'<circle cx="100" cy="140" r="44.9" fill="none" stroke="#303236" stroke-width=".7"/>')
# seconds track: a white line per second, short lines for the fifths of a second
o.append('<path d="'+''.join(tick(50.3,51.6,1.2*i) for i in range(300) if i%5)+f'" fill="none" stroke="{WH}" stroke-width=".25"/>')
o.append('<path d="'+''.join(tick(45.7,51.6,6*i) for i in range(60) if i%5)+f'" fill="none" stroke="{WH}" stroke-width=".5"/>')
# ---- three sunken small dials with fine circles
IDX['small']=len(o)
SR=15.9;CD=24.2
c9,c6,c3=(100-CD,140),(100,140+CD),(100+CD,140)
def small(c,nums,nt,every,dash=()):
    s=f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{SR}" fill="{SUB}" stroke="#34363a" stroke-width=".7"/>'
    s+=''.join(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{r}" fill="none" stroke="#2b2d31" stroke-width=".3"/>' for r in(4,7,10))
    s+=f'<path d="'+''.join(tick(13.7 if i%every==0 else 14.3,15.4,360*i/nt,c) for i in range(nt))+f'" fill="none" stroke="{WH}" stroke-width=".45"/>'
    for n,a,r in nums:s+=txt(n,r,a,3.9,WH,0,c)
    for a in dash:s+=f'<path d="{tick(12.6,14.6,a,c)}" fill="none" stroke="{WH}" stroke-width=".6"/>'
    return '<g>'+s+'</g>'
o.append(small(c9,[('60',0,11.4),('20',121,11),('40',239,11)],12,1))
o.append(small(c3,[('30',0,11.4),('10',121,11),('20',239,11)],30,5))
o.append(small(c6,[('12',0,11.4),('3',90,11.4),('6',180,11.6),('9',270,11.4)],12,3))
# ---- hour markers: slim painted glowing bars at every hour, aged to yellow; a dot on each side of the foot of the 12
IDX['markers']=len(o)
for h in range(12):
    o.append(pg(quad(40.6,51.4,30*h,1.8),LU))
for sx in(-1,1):o.append(f'<circle cx="{f(100+sx*2.8)}" cy="98.9" r="1.1" fill="{LU}"/>')
# ---- lettering under 12: a short bar for the emblem, bars for the maker name and the model name; SWISS MADE at the foot
IDX['text']=len(o)
o.append('<rect x="97.4" y="106.6" width="5.2" height="2.6" rx="1.3" fill="#9b9c9d"/>')
o.append('<rect x="93.4" y="113.9" width="13.2" height="2.1" rx="1.05" fill="#9b9c9d"/>')
o.append('<rect x="89.8" y="118.6" width="20.4" height="1.7" rx=".85" fill="#9b9c9d"/>')
o.append(f'<text x="100" y="193.7" font-size="1.7" letter-spacing=".25" fill="#b9b8b3">SWISS MADE</text>')
# ---- hands
IDX['hands']=len(o)
def hand(a,pts,fill,st=INK,sw=.6,c=(100,140)):
    cs,sn=cos(D(a)),sin(D(a));return pg([(c[0]+x*cs+r*sn,c[1]+x*sn-r*cs) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
def subhand(c,a):return hand(a,[(-.5,1),(-.9,4.5),(0,12),(.9,4.5),(.5,1)],WH,INK,.3,c)+f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="1.7" fill="{WH}" stroke="{INK}" stroke-width=".4"/><circle cx="{f(c[0])}" cy="{f(c[1])}" r=".55" fill="{INK}"/>'
o.append('<g>'+subhand(c9,205)+subhand(c3,0)+subhand(c6,0)+'</g>')
HA,MA=304.4,53
# hour hand: a shaft that gets slimmer, then a large arrow head filled with glowing paint (the broad arrow)
o.append(hand(HA,[(-2.4,0),(-2.4,2.5),(-1.2,20.6),(-6.6,20),(0,32.4),(6.6,20),(1.2,20.6),(2.4,2.5),(2.4,0)],HS))
o.append(hand(HA,[(-4.3,21.6),(0,29.8),(4.3,21.6)],LU,'none',0))
# minute hand: long blade, widest near the centre, with a glowing strip
o.append(hand(MA,[(-2.4,0),(-2.5,5),(0,46.3),(2.5,5),(2.4,0)],HS))
o.append(hand(MA,[(-1.2,8),(-.35,33),(.35,33),(1.2,8)],LU,'none',0))
o.append(f'<circle cx="100" cy="140" r="3.3" fill="{HS}" stroke="{INK}" stroke-width=".6"/>')
# stopwatch hand: thin steel needle with a small spear tip, resting at 12
o.append(pg([(99.55,150),(100.45,150),(100.4,97),(100.95,95.5),(100,88.6),(99.05,95.5),(99.6,97)],'#e6e8e9',f' stroke="{INK}" stroke-width=".3" stroke-linejoin="round"'))
o.append(f'<circle cx="100" cy="140" r="1.5" fill="#e6e8e9" stroke="{INK}" stroke-width=".5"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements',IDX)
