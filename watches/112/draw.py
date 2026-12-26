# Breitling Navitimer, first series of 1954 to 1955 with Valjoux 72 and no reference number. Writes front.svg.
# Measured on the straight photo of the 1955 watch at Craft & Tailored: case ring 682 px = 149 units (about 40 mm, 1 mm = 3.7 units).
# The slide rule is worked out: a full turn is a factor of ten. Outer ring angle = 360*log10(n/40), dial angle = 360*log10(n/60).
import os
from math import sin,cos,radians as D,log10
from PIL import ImageFont
INK='#15171c';M,ML,MD='#c1c5c8','#e3e5e7','#92979c';CRM,BLK,W='#ece2cc','#131417','#ece6d6'
LU,TAN,GILT='#cdb98b','#dcab77','#77643a';L1,LE,LS='#8a4a32','#5b2e1f','#2a1a14'
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.') if abs(v)>.004 else '0'
P=lambda r,a,cx=100,cy=140:(cx+r*sin(D(a)),cy-r*cos(D(a)))
o=[]
def poly(L,fill,sw=0,c=INK,extra=''):return '<path d="M'+'L'.join(f'{f(x)} {f(y)}' for x,y in L)+f'Z" fill="{fill}"'+(f' stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"' if sw else '')+extra+'/>'
def circ(r,fill,sw=0,c=INK,x=100,y=140):return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"'+(f' stroke="{c}" stroke-width="{sw}"' if sw else '')+'/>'
def seg(L,c,w,cx=100,cy=140):
    """radial lines [(r0, r1, angle)]"""
    return '<path d="'+''.join('M%s %sL%s %s'%tuple(f(v) for v in P(a,t,cx,cy)+P(b,t,cx,cy)) for a,b,t in L)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="butt"/>'
FB=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',200)
def word(t,r,a,cap,flip=False,cx=100,cy=140,rot=None):
    x,y=P(r,a,cx,cy);q=(a+(180 if flip else 0)) if rot is None else rot
    return f'<text transform="translate({f(x)} {f(y)}) rotate({f(q)})" y="{f(cap/2)}">{t}</text>'
def group(ws,cap,c):return f'<g font-size="{f(cap/.716)}" font-weight="700" fill="{c}">'+''.join(ws)+'</g>'
# ---- leather strap, plain, dark stitches along the sides that stop short of the case
for v in(-1,1):
    Y=lambda y:140+v*y
    o.append(poly([(60.4,Y(76.5)),(139.6,Y(76.5)),(139.6,Y(100)),(137.5,Y(146)),(62.5,Y(146)),(60.4,Y(100))],L1,2))
    o.append(f'<path d="M61.5 {f(Y(81))}H138.5" fill="none" stroke="{LE}" stroke-width="1"/>')
    d=''
    for h in(-1,1):
        y=95
        while y<142:d+=f'M{f(100+h*(34.4-(y-95)*.03))} {f(Y(y))}V{f(Y(y+3.6))}';y+=5.4
    o.append(f'<path d="{d}" fill="none" stroke="{LS}" stroke-width="1.3"/>')
nS=len(o)
# ---- lugs, each with a wide polished slope on the outer edge
for h in(-1,1):
    for v in(-1,1):
        q=lambda x,y:(100+h*x,140+v*y)
        o.append(poly([q(40.6,40),q(40.6,86),q(43,86),q(50,81.5),q(53.2,66),q(57.6,46),q(62,34)],M,2))
        o.append(poly([q(43,85.3),q(49.4,81.2),q(52.6,66),q(57,46),q(60,38),q(56,42),q(49.6,56),q(46,72)],ML,.7))
nL=len(o)
# ---- buttons at 2 and 4, thick necks and round heads; ridged crown at 3
for a in(63,118):
    c,s=cos(D(a)),sin(D(a));B=lambda r,t:(100+r*s+t*c,140-r*c+t*s)
    o.append(poly([B(70,-4.4),B(80,-4.4),B(80,4.4),B(70,4.4)],MD,1.4))
    o.append(poly([B(79,-6.5),B(86.4,-6.5),B(87.8,-5.2),B(87.8,5.2),B(86.4,6.5),B(79,6.5)],M,1.7))
o.append(f'<rect x="173" y="134.5" width="4" height="11" fill="{MD}" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<rect x="175.6" y="127.4" width="10.6" height="25.2" rx="2.4" fill="{M}" stroke="{INK}" stroke-width="1.8"/>')
o.append('<path d="'+''.join(f'M176.6 {f(130+2.5*i)}H185.4' for i in range(9))+f'" fill="none" stroke="{INK}" stroke-width=".8"/>')
nK=len(o)
# ---- turning ring with 125 fine beads
o.append(circ(74.5,MD,1.8))
o.append('<g fill="'+ML+f'" stroke="{INK}" stroke-width=".42">'+''.join(f'<circle cx="{f(P(72.5,i*2.88)[0])}" cy="{f(P(72.5,i*2.88)[1])}" r="1.72"/>' for i in range(125))+'</g>')
o.append(circ(70.4,CRM,1))
def steps(L):  # [(from, to, step, long every)]
    r=[]
    for a,b,s,k in L:
        n=round((b-a)/s)
        for i in range(n):r.append((a+i*s,i%k==0))
    return r
A1=lambda n:360*log10(n/40)%360;A2=lambda n:360*log10(n/60)%360
OUT=steps([(10,15,.1,5),(15,25,.2,5),(25,50,.5,2),(50,100,1,5)]);NO=[10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95]
o.append(seg([(61.4,63.3 if not l else 64.0,A1(n)) for n,l in OUT if round(n,2) not in NO],INK,.42))
o.append(seg([(61.4,64.9,A1(n)) for n in NO],INK,.7))
o.append(group([word(n,67.2,A1(n),2.9) for n in NO],2.9,'#1b1b1c'))
# ---- glossy black dial, one piece: slide-rule scale, hours and minutes of flying time, seconds track
o.append(circ(61.4,BLK,1))
INN=[10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,30,35,40,45,50,55,70,80,90]
o.append(seg([(58.8 if not l else 58,61.2,A2(n)) for n,l in OUT if round(n,2) not in INN and n!=60],W,.4))
o.append(seg([(57.6,61.2,A2(n)) for n in INN],W,.65))
o.append(group([word(n if n<60 else n//10,55.4,A2(n),2.7) for n in INN],2.7,W))
for n in(33,38,61):o.append(poly([P(61.2,A2(n)),P(57.5,A2(n)-1.15),P(57.5,A2(n)+1.15)],W))
o.append(group([word('NAUT.',55.4,A2(33)-1.2,2.2),word('STAT.',55.4,A2(38)-.6,2.2),word('KM',55.4,A2(61)+2.4,2.2)],2.2,W))
o.append(circ(53.2,'none',.5,W))
T=[(70,'1:10'),(80,'1:20'),(90,'1:30'),(100,'1:40'),(110,'1:50'),(120,'2:00'),(150,'2:30'),(180,'3:00'),(210,'3:30'),(240,'4:00'),(270,'4:30'),(300,'5:00'),(360,'6:00'),(420,'7:00'),(480,'8:00'),(540,'9:00')]
o.append(seg([(50.7,53.2,A2(n)) for n in[t for t,_ in T]+[130,140]],W,.7))
o.append(seg([(51.6,53.2,A2(n)) for n in[65,75,85,95,105,115,160,170,190,200,220,230,250,260,280,290,320,340,380,400,440,460,500,520,560,580]],W,.5))
o.append(group([word(t,47.6,A2(n),2.8) for n,t in T],2.8,W))
o.append(seg([(43.9,44.9,i*1.2) for i in range(300) if i%5 and 6<i*1.2<354],W,.3))
o.append(seg([(42.6,44.9,i*6) for i in range(2,59) if i not in(5,10,20,25,35,40,50,55)],W,.45))
o.append(group([word(n,42.2,n*6,1.9,flip=90<n*6<270) for n in(5,10,20,25,35,40,50,55)],1.9,W))
o.append(group([word('SWISS',41,198.5,1.3,True),word('MADE',41,161.5,1.3,True)],1.3,W))
# triangle with flared foot at 12, MPH in a frame
o.append(f'<path d="M100 80.4Q100.6 89.5 104.1 94.4H95.9Q99.4 89.5 100 80.4Z" fill="{W}"/>')
o.append(f'<rect x="94.4" y="95" width="11.2" height="5" fill="{BLK}" stroke="{W}" stroke-width=".55"/>');o.append(group([word('MPH',42.5,0,3)],3,W))
# ---- three black small dials with sunk rings
def sub(x,y,nums,ticks,extra=()):
    o.append(circ(14.6,'#0d0e10',.5,'#4d4e52',x,y));o.append(seg(ticks,W,.4,x,y))
    for e in extra:o.append(e)
    o.append(group([word(t,r,a,2.1,flip=90<a<270,cx=x,cy=y) for t,r,a in nums],2.1,W))
sub(70.8,140,[(n,10.3,n*6) for n in(10,20,30,40,50,60)],[(12.1 if i%5 else 11.8,13.4,i*6) for i in range(60) if i%5 or i%10])
sub(129.2,140,[(n,10.3,n*12) for n in(5,10,15,20,25,30)],[(12.3,13.4,i*12) for i in range(30)],[seg([(6.6,13.4,a) for a in(36,72,108)],W,.5,129.2,140)])
sub(100,169.2,[(n,10.8,n*30) for n in range(1,13)],[(10,12.4,i*30+15) for i in range(12)]+[(12.9,13.6,i*30) for i in range(12)])
# ---- large glowing numerals, aged to orange-tan, with a thin pale edge
def num(t,x,y):
    st=f' fill="{TAN}" stroke="{W}" stroke-width=".45"'
    bar=lambda q:f'<rect x="{f(100+q-1.05)}" y="{f(140+y-4.5)}" width="2.1" height="9" rx=".3"{st}/>'
    tx=lambda c,q:f'<text x="{f(100+q)}" y="{f(140+y+4.5)}" font-size="12.5" font-weight="700"{st}>{c}</text>'
    if t=='1':return bar(x)
    if t=='11':return bar(x-2.2)+bar(x+2.2)
    if len(t)==2:return bar(x-3.4)+tx(t[1],x+1.5)
    return tx(t,x)
o.append('<g>'+''.join(num(*q) for q in(('12',0,-34.8),('1',16.8,-30.6),('2',30,-19),('4',30.4,19.8),('5',19.6,31),('7',-18.6,31),('8',-29.8,20.4),('10',-29.8,-19),('11',-17.2,-30.6)))+'</g>')
# ---- bars: club emblem in dull gilt, model name in pale grey
o.append(f'<rect x="95.6" y="117.4" width="8.8" height="1.7" rx=".85" fill="{GILT}"/>');o.append(f'<rect x="84" y="120.2" width="32" height="1.9" rx=".95" fill="{GILT}"/>')
o.append('<rect x="86.7" y="151" width="26.6" height="1.6" rx=".8" fill="#9a9aa4"/>')
# ---- hands
def hand(a,pts,fill,sw=.5,cx=100,cy=140,c=INK):
    k,s=cos(D(a)),sin(D(a));return poly([(cx+x*k+r*s,cy+x*s-r*k) for x,r in pts],fill,sw,c)
def sym(L):return [(-x,r) for x,r in L]+[(x,r) for x,r in L[::-1]]
o.append(hand(88,sym([(.5,0),(.22,13.4)]),W,0,70.8));o.append(circ(1.8,W,.4,INK,70.8,140))
o.append(hand(0,sym([(.5,0),(.22,13.2)]),W,0,129.2));o.append(circ(1.8,W,.4,INK,129.2,140))
o.append(hand(0,sym([(.5,0),(.65,11.4),(.05,13.6)]),W,0,100,169.2));o.append(circ(1.9,W,.4,INK,100,169.2))
o.append(hand(304,sym([(.9,3),(1.1,6.5),(1.95,8.6),(1.95,26.6),(.75,29),(.35,30),(.2,35)]),W))
o.append(hand(304,sym([(1.25,9.2),(1.25,26.2)]),LU,0))
o.append(hand(52,sym([(.9,3),(1,5.4),(1.65,7),(1.65,33),(.7,35),(.35,36),(.2,42.5)]),W))
o.append(hand(52,sym([(1,7.8),(1,32.6)]),LU,0))
o.append(circ(4.3,'#c9b88e',.6))
o.append(hand(0,sym([(.85,-12.6),(.45,-3),(.32,3),(.2,47)]),W,.25))
o.append(circ(2.4,W,.5));o.append(circ(.8,MD,.3))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements; strap 0-',nS-1,'lugs -',nL-1,'buttons/crown -',nK-1,'ring',nK,'beads',nK+1,'cream',nK+2)
