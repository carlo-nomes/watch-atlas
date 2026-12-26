# Patek Philippe Henry Graves Supercomplication. Case 143 units = 74 mm, so 1 mm = 1.93 units. 36 mm with both glasses = 70 units thick.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
F=Front('074/front.svg');n=len(F.kids);M,ML,MD='#d8ac45','#f0d78f','#9c7622';Z=2;CY=8.5;T3=('turned30','turned50')
sm=lambda P:smooth(P,4);R=71.5
def sl(i,z0,z1):
    P_=clockwise(resample(F.shapes([i])[0][0],40));cx=sum(p[0] for p in P_)/40;cy=sum(p[1] for p in P_)/40
    return solid([(P_,z0),(P_,z1)],'#c2963a',ML,1.4,at=(cx*1.0,cy*1.0,Z))
W=resample(list(Polygon([(x,y) for x,y in F.shapes([1])[0][0]]).exterior.coords)[:-1],80) if 0 else [p for p in F.shapes([1])[0][0]]
def bow(V):
    d=pd([V.pr(x,y,Z) for x,y in W],False);return path(d,s=8.6)+path(d,s=5.4,c=M)
T_=lambda prof,side,**k:turned_part(0,prof,Z,side,ML,at_xy=(0,CY),**k)
parts=[
 body(circle(53.6,cy=CY),sm([(-30, -33), (-12, -31.6), (-3, -29.8), (0, -28)]),GL,s=1.2,views=SIDES,bias=-20),
 body(circle(R,cy=CY),sm([(-17, -28.6), (-8, -25), (-2.4, -18), (0, -8), (0, 2)]),M,bottom=M),
 body(circle(R,cy=CY),sm([(0, 2), (0, 12), (-2.4, 22), (-8, 29), (-17, 32.6)]),M,cap=ML,layer=1),
 flat(F,(17,n-1),32.6),
 body(circle(53.6,cy=CY),sm([(0, 32), (-3, 33.8), (-12, 35.6), (-30, 37)]),GL,s=1.2,layer=1,views=SIDES,bias=20),
 T_([(66,14.5),(67.5,15),(75.5,15),(77.5,13)],M),T_([(77,10),(83,7.4),(90,9.4)],M),
 T_([(87.5,9.5),(90.5,14),(93,19),(96,19),(98.5,14),(101.5,9.5)],M),
 T_([(99,11.5),(102,12.4),(106,12.4),(109,10.5)],M,ridges=22,rr=(100,108.5,12.2)),T_([(108.8,4.6),(113.5,4.6)],M),
 free(bow,(0,-86,Z),bias=-1)]
for i,(a_,b_) in {8:(24,46),9:(27,43),10:(24,46),11:(26,44),12:(24,46),13:(27,43),14:(28,42)}.items():parts.append(sl(i,a_-33,b_-33))
if __name__=='__main__':
    BL='#24448a';U=lambda r,t,x=0,y=0:(100+x+r*sin(D(t)),140+y-r*cos(D(t)))
    def tx(t,r,b,s,x=0,y=0,w=400,flip=0):
        X,Y=U(r,b,x,y);return f'<text transform="translate({f(X)} {f(Y)}) rotate({0 if flip==2 else f(b)})" y="{f(s*.36)}" font-size="{s}" font-weight="{w}" fill="{INK}" font-family="Arial,Helvetica,sans-serif" text-anchor="middle">{t}</text>'
    def tk(r0,r1,N,s,x=0,y=0):return P(''.join('M%s %sL%s %s'%tuple(f(v) for v in U(r0,360*i/N,x,y)+U(r1,360*i/N,x,y)) for i in range(N)),'none',s)
    a=C(71.5,M,2)+C(64,'none',6.5,ML)+C(56.6,MD,1.2)+C(55,'#f1f0ec',.9)
    a+=C(54,'none',.5)+C(51.8,'none',.5)+tk(51.8,54,60,.5)+tk(51.2,54,12,1.1)
    for h_ in range(24):
        if h_ not in(8,12,16):a+=tx(24 if h_==0 else h_,47.3,15*h_,6.4,w=700)
    a+='<rect x="88" y="104.6" width="24" height="1.6" rx=".8" fill="#6d6d70"/><rect x="91.5" y="107.8" width="17" height="1.4" rx=".7" fill="#6d6d70"/>'
    a+=f'<ellipse cx="100" cy="128.8" rx="27" ry="19" fill="#1d3a86" stroke="{INK}" stroke-width="1.2"/><clipPath id="s74"><ellipse cx="100" cy="128.8" rx="26.4" ry="18.4"/></clipPath><g clip-path="url(#s74)">'+P('M86 150Q90 132 104 126Q114 121 129 121','none',5,'#8c8a63')
    import random;rnd=random.Random(4)
    a+=P(''.join(f'M{f(100+rnd.uniform(-25,25)-.45)} {f(128.8+rnd.uniform(-17,17))}a.45 .45 0 1 0 .9 0a.45 .45 0 1 0 -.9 0' for _ in range(90)),'#f0d78f',0)+'</g>'
    for x in(-31.2,31.2):
        a+=C(12,'#f7f6f2',.9,x=100+x,y=157)+tk(10,12,12,.6,x,17)+C(10,'none',.4,x=100+x,y=157)+''.join(tx(t_,7.6,b,3.3,x,17,flip=2) for t_,b in((12,0),(3,90),(6,180),(9,270)))
        a+=P('M%s %sL%s %s'%tuple(f(v) for v in U(5.5,30,x,17)+(100+x,157)),'none',1,BL)+P('M%s %sL%s %s'%tuple(f(v) for v in U(8.5,200,x,17)+(100+x,157)),'none',.7,BL)+C(1.3,BL,.4,x=100+x,y=157)
    a+=P('M86.5 167.5A20 20 0 0 1 113.5 167.5L111 170.2A16.4 16.4 0 0 0 89 170.2Z','#f7f6f2',.8)+P(''.join('M%s %sL%s %s'%tuple(f(v) for v in U(16.6,b,0,42)+U(19,b,0,42)) for b in range(-40,41,8)),'none',.45)
    a+=C(12.2,'#f7f6f2',.9,y=177)+tk(10.8,12.2,60,.35,0,37)+tk(10.2,12.2,12,.7,0,37)+''.join(tx(t_,7.9,b,3.4,0,37,flip=2) for t_,b in((60,0),(15,90),(30,180),(45,270)))
    a+=P('M%s %sL%s %s'%tuple(f(v) for v in U(10.5,75,0,37)+U(4,255,0,37)),'none',.7,BL)+C(1.4,BL,.4,y=177)
    # pear shaped hands and the thin hand of the time equation
    a+=f'<g transform="translate(100 140) rotate(222)">'+P('M-.6 0H.6L.5 -49L0 -51L-.5 -49Z',BL,.4)+'</g><g transform="translate(100 140) rotate(160)">'+P('M-.8 0H.8V-20Q3.6 -26 2.6 -29.5Q1.2 -32 0 -37Q-1.2 -32 -2.6 -29.5Q-3.6 -26 -.8 -20Z',BL,.5)+'</g>'
    a+=P('M100 140V170.5','none',.7,'#b08a2c')+C(3,BL,.8)+C(1.1,'#d8ac45',.4)
    back(74,'0-14',f'<g transform="translate(0 {CY})">{a}</g>');sheet(74,parts)
