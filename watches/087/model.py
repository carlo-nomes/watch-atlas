# Omega Seamaster 300, ref. 165.024. Case 149 units = 41 mm, so 1 mm = 3.63 units. 12.5 mm = 45.5 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"081"))
from h import *
F=Front('087/front.svg')
M,ML,MD='#cfd3d7','#e2e5e8','#a4aab0';BD,BE,BI='#8d9180','#777b6a','#9da18f'
top=lin([(0,25),(34,25),(52,23.4),(66,18),(79,10)]);bot=lin([(0,8.5),(34,8.5),(50,7),(64,3.4),(79,-2)])
O=pts(F,11);O=[p for i,p in enumerate(O) if hypot(p[0]-O[i-1][0],p[1]-O[i-1][1])>.3]
O2=[]
for a,b in zip(O,O[1:]+O[:1]):
    n=max(1,int(hypot(a[0]-b[0],a[1]-b[1])/4));O2+=[(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(n)]
parts=[body(circle(62),[(-13,0),(-11,.4),(-4,3),(-1.500,6),(0,9)],ML,bottom=ML,bias=-60)]
parts+=slab(O2,top,bot,ML,M,MD,36.6)
p=drape(F,[12,13],lambda x,y:top(y),(0,0,16));p.bias=41;parts.append(p)
parts+=[body(circle(70),[(0,8.5),(0,26)],M,bias=-20),
 body(circle(71.5),[(-1,25.4),(0,26.6),(0,31.6),(-1.4,33.2)],MD,cap=ML,knurl=74,layer=1),
 fl(F,(16,20),33.2),fl(F,(21,48),33.2,1),
 body(circle(57.5),[(0,33),(0,35),(-1.500,36)],ML,s=1.2,layer=1,views=SIDES,bias=4),
 body(circle(54),[(0,36),(-.3,40),(-2.6,43.2),(-10,45),(-22,45.500)],GL,s=1.2,layer=1,views=SIDES,bias=5),glass_(54,[(0,34),(-.3,40),(-2.6,43.2),(-9,44.8)]),
]+crown2(90,[(70,7),(72.5,7),(72.5,11.5),(84.5,11.5),(86.5,10.8),(88,8)],17,M,ML,ridges=20,rr=(72.5,84.5,11.5))
# spring bars between the lugs
def bars(V):
    o=''
    for v in(-1,1):
        L=[(-36,v*74.5,5.5),(36,v*74.5,5.5)]
        q=[V.pr(*k) for k in L];dx=1.6
        if V.name in TURN:o+=path(pd(q,False),s=3.6)+path(pd(q,False),s=1.7,c='#dfe2e5')
    return o
parts.append(free(bars,(0,0,5),TURN,-25))
# one-piece fabric strap: over the pins, then flat under the case
def under(V):
    k=V.pr(0,0,1)[0];P0=smooth([(74,3.4),(70,1.6),(64,-.6),(56,-1.4),(40,-1.4)])
    U=P0+[(-y,z) for y,z in P0[::-1]];In=[(y,z-3.8) for y,z in U]
    return path(pd([V.pr(0,y,z) for y,z in U]+[V.pr(0,y,z) for y,z in In[::-1]]),BE,1.5)
parts.append(free(under,(0,0,-6),('left','right'),-90))
curve=smooth([(69.5,3),(70.2,6),(72,8.6),(75,9.6),(80,8.8),(88,5),(98,-1.5),(108,-10),(118,-20.5),(128,-33)])
parts+=Band(curve,32,4.6,BD,BE,BI,F,[1,2]).parts()
if __name__=='__main__':
    a=C(69.5,M,1.3)+C(62,ML,1.500)+C(57.5,ML,.8,LIN)
    for i in range(6):
        a+=f'<rect x="-4.500" y="-60" width="9" height="6.600" fill="#4d535a" stroke="{INK}" stroke-width="1" transform="translate(100 140) rotate({-11+60*i})"/>\n'
    a+=C(48.500,'#9da3a9',1.2)+C(47,'none',.6,LIN)
    for s0,s1 in((-72,-10),(12,78),(102,150),(168,250)):a+=arcbar(38,s0,s1,3.2,LIN)
    a+=C(21,'none',1,LIN)+C(18,'none',.7,LIN)+bar(100,140,18,3,LIN)
    ends=''
    for v in(1,-1):ends+=P(f'M68 {140+v*150}V{140+v*70}H132V{140+v*150}Z',BI,1.8)+P(''.join(f'M69 {140+v*y}H131' for y in range(73,124,3)),'none',.7,'#767a69')
    back(87,'0','');s=ends+P('M58 64H142M58 216H142','none',4)+P('M58 64H142M58 216H142','none',2,'#c5cacf')
    # strap ends lie behind the pins, and are cut off so that the back stays visible
    back(87,'8-11',a);t=open(HERE+'/087/back.svg').read();i=t.index('<g');h=t[:i]
    ends2=''.join(P(f'M68 {140+v*150}V{140+v*76}H132V{140+v*150}Z',BI,1.8)+P(''.join(f'M69 {140+v*y}H131' for y in range(79,124,3)),'none',.7,'#767a69') for v in(1,-1))
    open(HERE+'/087/back.svg','w').write(h+ends2+t[i:].replace('</svg>',P('M62.500 65.500H137.500M62.500 214.500H137.500','none',4.200)+P('M63.500 65.500H136.500M63.500 214.500H136.500','none',2.200,'#dfe2e5')+'</svg>'));sheet(87,parts)
