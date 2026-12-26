# Heuer Carrera 1158 CHN, first version of 1970 (black date disc). Writes front.svg.
# Case measured on the straight photos at Antiquorum and Phillips, dial and bracelet on black-date watches 241006, 241007 and 249150 at OnTheDash: 38 mm = 149 units, 1 mm = 3.92 units.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import smooth
from math import sin,cos,radians as D,hypot
from PIL import ImageFont
from shapely.geometry import Polygon
INK='#15171c';G,GL,GD='#d6ae57','#f0d592','#9c7430';DI,TR='#e0bd72','#cfa550';BK,PALE='#1c1b1c','#f0dfae'
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.') if abs(v)>.004 else '0'
P=lambda r,a,cx=100,cy=140:(cx+r*sin(D(a)),cy-r*cos(D(a)))
o=[]
def poly(L,fill,sw=0,c=INK):return '<path d="M'+'L'.join(f'{f(x)} {f(y)}' for x,y in L)+f'Z" fill="{fill}"'+(f' stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"' if sw else '')+'/>'
def circ(r,fill,sw=0,c=INK,x=100,y=140):return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"'+(f' stroke="{c}" stroke-width="{sw}"' if sw else '')+'/>'
def seg(L,c,w,cx=100,cy=140):return '<path d="'+''.join('M%.1f %.1fL%.1f %.1f'%(P(a,t,cx,cy)+P(b,t,cx,cy)) for a,b,t in L)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="butt"/>'
FB=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',200)
def text(t,x,y,w,cap,fill,rot=0):
    fs=cap/.716;k=w/(FB.getlength(str(t))/200*fs)
    return f'<text transform="translate({f(x)} {f(y)})'+(f' rotate({f(rot)})' if rot else '')+f' scale({f(k)} 1)" y="{f(cap/2)}" font-size="{f(fs)}" font-weight="700" fill="{fill}">{t}</text>'
# ---- woven gold bracelet: slanted oval links on a dark ground, 13 across, as counted at OnTheDash. It starts in the straight notch of the case
def start(x):return max(71.2,(73**2-x*x)**.5 if abs(x)<74 else 0)
half=lambda y:38-max(0,y-90)*.075
xs=[-38+76*i/40 for i in range(41)]
bed=[(x,start(x)) for x in xs]+[(half(146),146),(-half(146),146)]
c_,s_=cos(D(27)),sin(D(27));LINK=[(.5,-4.8),(1.9,-2.3),(1.8,2.4),(-.5,4.8),(-1.9,2.3),(-1.8,-2.4)]
for v in(-1,1):
    o.append(poly([(100+x,140+v*y) for x,y in bed],'#7f5c22'))
    B=Polygon([(x,v*y) for x,y in bed]).buffer(-.35);d=''
    for i in range(-6,7):  # 13 columns; each column sits a little further along than the one beside it, so the links interlock
        for j in range(-26,27):
            y=j*7.9-(i*5)%7.9;x=i*5.85*half(abs(y))/38
            if not 60<v*y<152:continue
            q=Polygon([(x+a*c_-b*s_,y+a*s_+b*c_) for a,b in LINK]).intersection(B)
            if q.geom_type=='Polygon' and q.area>2:d+='M'+'L'.join(f'{100+a:.1f} {140+b:.1f}' for a,b in list(q.exterior.coords)[:-1])+'Z'
    o.append(f'<path d="{d}" fill="{G}" stroke="#5c4117" stroke-width=".45" stroke-linejoin="round"/>')
    o.append('<path d="'+''.join(f'M{f(100+h*38)} {140+v*71}V{140+v*90}L{f(100+h*33.8)} {140+v*146}' for h in(-1,1))+f'" fill="none" stroke="{INK}" stroke-width="2"/>')
nS=len(o)
# ---- ridged crown on the left, fluted buttons at 2 and 4
o.append(f'<rect x="16.8" y="128.6" width="11" height="22.8" rx="1.8" fill="{G}" stroke="{INK}" stroke-width="1.8"/>')
o.append('<path d="'+''.join(f'M17.8 {f(131.2+2.94*i)}H27' for i in range(7))+f'" fill="none" stroke="{GD}" stroke-width="1.1"/>')
for a in(59.5,120.5):
    c,s=cos(D(a)),sin(D(a));B=lambda r,t:(100+r*s+t*c,140-r*c+t*s)
    o.append(poly([B(70,-4.4),B(78.5,-4.4),B(78.5,4.4),B(70,4.4)],GD,1.4))
    o.append(poly([B(77.4,-7),B(85,-7),B(86.6,-5.4),B(86.6,5.4),B(85,7),B(77.4,7)],G,1.7))
    o.append('<path d="'+''.join('M%s %sL%s %s'%tuple(f(v) for v in B(78,t)+B(85.2,t)) for t in(-4.3,0,4.3))+f'" fill="none" stroke="{GD}" stroke-width="1"/>')
nK=len(o)
# ---- barrel case: broad curved sides that run into the lugs, straight notch for the bracelet
R=[(38.5,71),(38.5,84.8),(42.6,84.2),(48.8,75.5),(55,65),(60.4,54),(65.4,42),(70.2,28),(73.7,13.5),(74.8,0)]
R=R[:3]+smooth(R[2:],3)[1:]
Q=[(x,-y) for x,y in R]+[(x,y) for x,y in R[::-1][1:]];Q=Q+[(-x,y) for x,y in R]+[(-x,-y) for x,y in R[::-1][1:]]
o.append(poly([(100+x,140+y) for x,y in Q],G,2))
# ---- wide polished ring, thin gold inner edge, domed glass
o.append(circ(73.6,GL,1.6));nD=len(o);o.append(circ(64.2,'none',.8,GD));o.append(circ(62.3,G,1.1))
# ---- sloped inner ring with the speed scale, upright figures with a dot at each
o.append(circ(61,TR,.5,GD))
AN=lambda n:21600/n%360
NT=[60,65,70,75,80,85,90,100,110,120,130,140,150,160,170,180,190,200,225,250,275,300,350,400,500]
o.append(seg([(56.8,59.8,AN(n)) for n in range(61,100) if n%5]+[(56.8,59.6,AN(n)) for n in(95,105,115,125,135,145)],BK,.45))
def tn(n):
    a=AN(n);x,y=P(58.6,a);return text(n,x,y,2.05*len(str(n)),3.5,BK,{65:-14,70:-8,500:10,150:-6,140:-5}.get(n,0))
o.append('<g>'+''.join(tn(n) for n in NT)+'</g>')
o.append('<g fill="'+BK+'">'+''.join(f'<circle cx="{f(P(55.6,AN(n))[0])}" cy="{f(P(55.6,AN(n))[1])}" r=".42"/>' for n in NT)+'</g>')
o.append('<g>'+''.join(text(c,*P(58.6,a),w,2.9,BK,a) for c,a,w in(('T',15.8,2.2),('A',18.9,2.5),('C',22.1,2.4),('H',25.3,2.4),('Y',28.4,2.4)))+'</g>')
# ---- brushed champagne dial with a fine track in fifths of a second
o.append(circ(54.7,DI,.6,GD))
o.append('<path d="'+''.join(f'M{f(100+x)} {f(140-h)}V{f(140+h)}' for x in range(-45,46,6) for h in[(49**2-x*x)**.5])+f'" fill="none" stroke="#d6b064" stroke-width=".45"/>')
o.append('<path d="'+''.join('M%.1f %.1fL%.1f %.1f'%(P(51.1,i*1.2)+P(54.2,i*1.2)) for i in range(300) if i%5)+f'" fill="none" stroke="{BK}" stroke-width=".34" stroke-linecap="butt"/>');o.append(seg([(49.4,54.2,i*6) for i in range(60) if i%5],BK,.5));o.append(seg([(51.2,54.2,i*30) for i in range(12)],BK,.5))
# ---- raised gold hour bars with two black stripes; a block with a black field at 12
def box(r0,r1,w,a,fill,sw=0,c=INK,off=0):
    k,s=cos(D(a)),sin(D(a));return poly([(100+r*s+(t+off)*k,140-r*k+(t+off)*s) for r,t in((r0,-w/2),(r1,-w/2),(r1,w/2),(r0,w/2))],fill,sw,c)
for a in(30,60,120,150,210,240,300,330):
    o.append(box(41,50.4,4.3,a,GL,.45)+box(41.3,50.1,.85,a,BK,off=-.85)+box(41.3,50.1,.85,a,BK,off=1.1))
o.append(box(40.6,50.6,7.4,0,GL,.6));o.append(box(42.1,49.1,5.4,0,BK))
# ---- plain bars for the model name and the maker's shield, real words below the middle
o.append(f'<rect x="87.8" y="109.8" width="24.4" height="2.1" rx="1.05" fill="#3a3024"/>');o.append(f'<rect x="92" y="116.6" width="16" height="3" rx="1.5" fill="#3a3024"/>')
o.append(text('AUTOMATIC',100,158.3,23,2.2,BK));o.append(text('CHRONOGRAPH',100,161.6,28,2.2,BK));o.append(text('SWISS',100,169.4,7.6,1.3,BK))
# ---- two black small dials: 12 hours at 9, 30 minutes at 3
for x in(69.4,130.6):o.append(circ(17.4,BK,.5,'#3a3024',x,140))
o.append(seg([(15.6,17,i*30) for i in range(12)],G,.55,69.4,140))
o.append('<g>'+''.join(text(n,*P(13.2,n*30,69.4,140),1.9*len(str(n)),2.9,G) for n in range(1,13))+'</g>')
o.append(seg([(14.4,16.9,i*12) for i in range(30) if i%5],G,.45,130.6,140));o.append(seg([(12.9,16.9,i*60) for i in(1,2,3,4,5)],G,.75,130.6,140))
o.append('<g>'+text(30,130.6,128.6,6.4,3.3,G)+text(10,139.2,145.4,5.2,3.3,G)+text(20,122.6,145.8,6.4,3.3,G)+'</g>')
# ---- date at 6: gold frame, wide black bevel, black disc with a white figure
o.append(f'<rect x="92.1" y="172.7" width="15.8" height="17.2" fill="{GD}" stroke="{INK}" stroke-width=".5"/>');o.append(f'<rect x="93.1" y="173.7" width="13.8" height="15.2" fill="{BK}"/>')
o.append('<path d="M93.1 173.7L95.9 176.5M106.9 173.7L104.1 176.5M93.1 188.9L95.9 186.2M106.9 188.9L104.1 186.2" stroke="#55514e" stroke-width=".5" fill="none"/>')
o.append('<rect x="95.9" y="176.4" width="8.2" height="9.9" fill="#0d0d0e" stroke="#6a6662" stroke-width=".5"/>');o.append(text(15,100,181.3,5.9,6,'#f3f1ea'))
# ---- hands: gold with black edges, black arrow tips and blunt tails
def hand(a,pts,fill,sw=0,cx=100,cy=140,c=INK):
    k,s=cos(D(a)),sin(D(a));return poly([(cx+x*k+r*s,cy+x*s-r*k) for x,r in pts],fill,sw,c)
def sym(L):return [(-x,r) for x,r in L]+[(x,r) for x,r in L[::-1]]
for x in(69.4,130.6):o.append(hand(0,sym([(.9,0),(.8,15.2)]),G,.3,x));o.append(circ(2.7,GL,.5,GD,x));o.append(circ(.75,BK,0,INK,x))
for a,L,w in((303,33.4,1.85),(52,47.6,1.75)):
    o.append(hand(a,[(-w,-11.4),(-w,L-4.4),(-w-.55,L-4.4),(0,L),(w+.55,L-4.4),(w,L-4.4),(w,-11.4)],BK,.3))
    o.append(hand(a,sym([(w-.8,-11.2),(w-.8,L-4.6)]),G));o.append(hand(a,sym([(.42,L-17),(.42,L-5.4)]),PALE))
o.append(circ(2.9,G,.5,GD))
o.append(hand(0,sym([(1.5,-11.4),(1.45,0),(.2,53)]),'#231f20',.2));o.append(circ(.95,'#5a5048',.3))
# ---- everything inside the ring was drawn from the dial sizes below; the photos of a black-date watch show it 3.5% larger against the case
Z=1.035;import re
def grow(e):
    X=lambda v:f(100+(float(v)-100)*Z);Y=lambda v:f(140+(float(v)-140)*Z);R_=lambda v:f(float(v)*Z);N=r'(-?[\d.]+)'
    def path(m):
        f=globals()['f'] if len(m[1])<1500 else lambda v:('%.1f'%v).rstrip('0').rstrip('.')   # long tick paths: one decimal is enough
        X=lambda v:f(100+(float(v)-100)*Z);Y=lambda v:f(140+(float(v)-140)*Z);out=''
        for c,a in re.findall(r'([MLHVZ])([^MLHVZ]*)',m[1]):
            n=a.split();out+=c+(X(n[0]) if c=='H' else Y(n[0]) if c=='V' else f'{X(n[0])} {Y(n[1])}' if n else '')
        return f' d="{out}"'
    e=re.sub(r' d="([^"]*)"',path,e);e=re.sub(f'translate\\({N} {N}\\)',lambda m:f'translate({X(m[1])} {Y(m[2])})',e)
    e=re.sub(f' cx="{N}" cy="{N}" r="{N}"',lambda m:f' cx="{X(m[1])}" cy="{Y(m[2])}" r="{R_(m[3])}"',e)
    e=re.sub(f'<rect x="{N}" y="{N}" width="{N}" height="{N}"',lambda m:f'<rect x="{X(m[1])}" y="{Y(m[2])}" width="{R_(m[3])}" height="{R_(m[4])}"',e)
    return re.sub(f' y="{N}" font-size="{N}"',lambda m:f' y="{R_(m[1])}" font-size="{R_(m[2])}"',e)
o[nD:]=[grow(e) for e in o[nD:]]
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements; bracelet 0-',nS-1,'crown/buttons -',nK-1,'case',nK,'ring',nK+2)
