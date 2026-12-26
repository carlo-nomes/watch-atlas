# Vacheron Constantin Overseas 4500V/110A-B128. Case 148 units = 41 mm, so 1 mm = 3.61 units. 11 mm thick = 39.7 units.
# The front comes from draw.py. Back after a straight dealer photo: round ring with seven square notches, glass, gold weight with a wind rose, release plates of the bracelet.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
sys.path.insert(0,V+"/091");from e031 import C_,arcbar,poly,write_back,bar
I=json.load(open(V+'/111/idx.json'));F=Front('111/front.svg')
HALF=[(0,74),(10,73.6),(20,71.8),(31,68.2),(40,65.4),(56,59.2),(74.5,51.3),(88,41.7)]
out=plin(HALF);top=plin([(0,25),(45,25),(74.5,20),(88,12.5)]);bot=plin([(0,4),(45,4),(66,1.6),(88,-2.5)])
def side(V):
    o=''
    for h in(-1,1):
        for v in(-1,1):o+=spot((h*out(80),v*80,6.5),2.2,h,V,40,SL)      # screw that holds the bracelet
    return o
T=[]
for k in range(6):
    c=30+60*k
    T+=[(72*sin(D(c+t)),-72*cos(D(c+t))) for t in[-14.5+29*i/8 for i in range(9)]]+[(65*sin(D(c+t)),-65*cos(D(c+t))) for t in[14.5+31*i/8 for i in range(9)]]
parts=[body(circle(71),[(-3,0),(-1,1.2),(0,4.2)],SL,bottom=SL,bias=-30),bridge(88,out,top,bot,ST,SL,side),drape(F,I['caseart'],lambda x,y:top(y),(0,0,25),bias=20),
 body(circle(72),[(0,24.8),(0,28.4)],'#aeb4ba',cap='#aeb4ba',s=1.1,layer=1),
 plate3(T,28.3,35,SW,SL,1.5,(0,0,32),1,edges=[i for i in range(len(T)) if i%18 in(0,8,9,17)]),
 flat(F,I['ringart']+I['open']+I['dial'],35.2),
 body(circle(60),[(0,35),(-.5,38.4),(-3.4,39.7)],GL,s=1.1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(70,10.2),(81.6,10.2),(83.6,8.6)],14.5,ST,SL,ridges=16,rr=(73,81.6,10.2),bias=-3,ring=.72)]
curve=smooth([(88,12.5),(94,9.4),(102,3.6),(111,-4),(121,-13.5),(132,-26)])
parts+=Bracelet(curve,plin([(86,41.7),(141,39.6)]),10,ST,SL,None,F,I['band'],joints=(108.5,129),square=True).parts()
if __name__=='__main__':
    G,GD,MV='#d9b869','#b8954a','#d6d9dc'
    # inside of the bracelet: plain links, and at each end the small plate with the lever that lets the bracelet go
    b=''
    for v in(-1,1):
        b+=poly([(-41.6,v*88.6),(41.6,v*88.6),(39.7,v*141),(-39.7,v*141)],ST,1.2)+f'<path d="M-40.8 {v*108.5}H40.8M-40 {v*129}H40" fill="none" stroke="{INK}" stroke-width="1.2"/>'
        b+=f'<path d="M-47.6 {v*76}H47.6" fill="none" stroke="{INK}" stroke-width=".9"/>'
        b+=f'<rect x="-16" y="{80 if v>0 else -98}" width="32" height="18" rx="2" fill="{SL}" stroke="{INK}" stroke-width="1.1"/><rect x="-7.4" y="{80 if v>0 else -89}" width="14.8" height="9" rx="1.6" fill="{SD}" stroke="{INK}" stroke-width="1"/>'
        for x in(-12,12):b+=C_(2.1,ST,.8,x=x,y=v*92)
    b+=C_(71.6,ST,1.5)+C_(69.8,SL,.8)
    for k in(-8.4,43,94.7,146.2,198.2,249,300.5):b+=f'<g transform="rotate({k})"><rect x="-3.9" y="-69.2" width="7.8" height="7.6" fill="{SD}" stroke="{INK}" stroke-width=".9"/></g>'
    for a0,a1 in((8,31),(56,83),(103,133),(160,186),(210,238),(261,289),(312,338)):b+=arcbar(65.4,a0,a1,2.6,SD)
    b+=C_(57.4,'#9aa0a6',1.2)+C_(54.6,MV,.9)
    # movement: silver plates and the gold balance wheel above, the gold swinging weight below, wind rose on its hub
    b+=f'<path d="M-44 -28A52 52 0 0 1 -8 -51M30 -42Q34 -30 24 -22" fill="none" stroke="#9aa0a6" stroke-width="1.6"/>'
    for x,y in((-38,-28),(-45,-16),(-18,-50),(20,-41),(30,-16),(45,-31)):b+=C_(2.6,'#8e9499',.7,x=x,y=y)
    b+=C_(2.4,'#a8386b',.6,x=-19.500,y=-17.500)
    b+=C_(9.4,'none',2.2,x=12.8,y=-24.8,c='#b98f35')+f'<path d="M5 -30L20.6 -19.6M7.6 -17L18 -32.6" fill="none" stroke="#b98f35" stroke-width="1.4"/>'+C_(1.9,'#a8386b',.5,x=12.8,y=-24.8)
    b+=f'<path d="M-54.6 2H-48V0H48V2H54.6A54.6 54.6 0 0 1 -54.6 2Z" fill="{G}" stroke="{INK}" stroke-width="1.2"/>'
    b+=f'<path d="M-48 2A48 48 0 0 0 48 2" fill="none" stroke="{GD}" stroke-width="1.2"/>'+arcbar(41.5,234,188,2.6,GD)+arcbar(41.5,172,126,2.6,GD)
    b+=''.join(f'<path d="M{24*sin(D(a)):.1f} {-24*cos(D(a)):.1f}L{35*sin(D(a)):.1f} {-35*cos(D(a)):.1f}" fill="none" stroke="{GD}" stroke-width="1"/>' for a in(112.5,157.5,202.5,247.5))
    b+=C_(21.6,G,1.1)
    star=[]
    for i in range(16):
        r={0:21.5,4:33,8:36.5,12:33,2:18.5,14:18.5,6:25,10:25}.get(i,12.5);star.append((r*sin(D(22.5*i)),-r*cos(D(22.5*i))))
    b+=poly(star,'#e6c97e',.9)+C_(13,G,.9)+C_(9.8,'#c3c8cc',1)+C_(2,'#a8386b',.5)
    for x,y in((0,-5),(-4.4,2.6),(4.4,2.6)):b+=C_(1.9,'#8e9499',.6,x=x,y=y)
    write_back(111,I['band']+I['crown']+I['case'],b,F);sheet(111,parts)
