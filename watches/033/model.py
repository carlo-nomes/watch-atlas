# Crash London. Case 198 units = 43 mm tall, so 1 mm = 4.6 units. Thickness about 8 mm = 37 units (estimate).
from shape import *
G,GL,GD,LN='#dcb05c','#f0cf85','#b5853a','#8a622a'
L,LD,LI='#6d3f26','#4d2b19','#c9a783'
F=Front('033/front.svg')
def cut(P,a,b,g=0):
    q=Polygon(P).buffer(g).intersection(Polygon([(-200,a),(200,a),(200,b),(-200,b)]));return resample(list(q.exterior.coords)[:-1],120)
C0=resample(CASE,150)
box=cut(CASE,-49,49,-4)
curve=[(50,2),(50.6,6.5),(53,9.2),(57,10)]+[(57+d,10-.12*d-.0068*d*d) for d in range(4,86,4)]
b=Band(curve,30,8,L,LD,LI,F,[0,1,2,3],s_=1.7)
def screws(V):
    if abs(V.v[0])<.2:return ''
    o=''
    for y in(-22,24) if V.v[0]>0 else(-26,30):
        x=max(p[0] for p in CASE if abs(p[1]-y)<4) if V.v[0]>0 else min(p[0] for p in CASE if abs(p[1]-y)<4)
        o+=poly([V.pr(x,y+1.9*cos(a*pi/7),12.6+1.9*sin(a*pi/7)) for a in range(14)],GL,.8,LN)
    return o
parts=[body(box,[(-2,-4),(0,-1),(0,9)],G,bottom=G,s=1.6),
 body(C0,[(-1.5,9),(0,11),(0,16)],G,s=1.7),
 body(C0,[(0,16),(-1,21),(-3.5,26),(-7,29),(-11,30)],G,cap=G,s=1.7,at=(0,0,22),layer=1),
 body(resample(OPEN,120),[(0,30),(-1.5,31.5),(-6,33)],'#cfe3ee',s=1.1,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,[10],29.8),dial(F,(11,19),27.6),
 turned_part([(43,3),(50,3),(50.5,4.5),(51.5,9.3),(55,9.3),(57,6.4)],13,CY,G,'#2b4c9b',12,line=LN),
 turned_part([(57,6.2),(60,5.6),(62,3.6),(63,1)],13,CY,'#2b4c9b','#2b4c9b',bias=1,s=.7),
 Part([],(300,0,13),('left','right','turned30','turned50'),screws)]
parts+=b.parts()
if __name__=='__main__':
    m=lambda P:[(-x,y) for x,y in P]
    o=poly(m(CASE),G,2.2)+path(pd(m(grow(CASE,-2.6))),s=1.3,c=GL)
    o+=poly(m(box),GD,1.4)+poly(m(cut(CASE,-46,46,-9)),G,1.3)
    o+='<g stroke="#c1964a" stroke-width=".7">'+''.join(f'<path d="M{x} {-34+abs(x-6)*.25}V{38-abs(x+4)*.2}"/>' for x in range(-24,38,6))+'</g>'
    o+=bar(0,-40.5,34,2.6,LN)
    for v in(-1,1): # strap folded round the bar, held by a tube in the middle
        o+=poly([(-30,v*51),(30,v*51),(30,v*146),(-30,v*146)],LI,2)+poly([(-30,v*51),(30,v*51),(30,v*61),(-30,v*61)],L,1.6)
        o+=''.join(f'<path d="M{h*25.5} {v*66}V{v*146}" stroke="#8c6a48" stroke-width="1" stroke-dasharray="3 1.8" fill="none"/>' for h in(-1,1))
        o+=f'<rect x="-9" y="{f(v*53-5)}" width="18" height="10" rx="3" fill="{GL}" stroke="{INK}" stroke-width="1.4"/>'
    write_back(33,[4,5,6,7],o,F)
    sheet(33,parts)
