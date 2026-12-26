# Patek Philippe Aquanaut Travel Time 5650G, 40.8 mm. Case 142 units, so 1 mm = 3.5 units. 11 mm = 38.5 units thick.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
F=Front('073/front.svg');M,ML,MD='#d3d4d6','#eceef0','#9fa2a7';DARK,EDGE,LIN_='#1c2437','#141b2a','#2c3850'
O=F.outline(20,120);n=len(F.kids);S=lambda i:clockwise(resample(F.shapes([i])[0][0],60))
def sh(i,k):P_=S(i);cx=sum(p[0] for p in P_)/60;cy=sum(p[1] for p in P_)/60;return [(cx+(x-cx)*k,cy+(y-cy)*k) for x,y in P_]
def groove(V):  # polished bevel on the long pushers
    o=''
    for i in(13,15):
        Q=[p for p in S(i)]
    return o
parts=[body(circle(68),[(-14,0),(-6,1),(-1,4),(0,6)],ML,bottom=ML,bias=-6),
 body(O,[(-1.6,5),(0,8),(0,24)],M,bias=-2),
 body(O,[(0,24),(0,28),(-3.6,33.6),(-4.5,34)],ML,cap=M,layer=1),
 flat(F,(22,n-1),34),
 body(F.outline(22,96),[(0,33.9),(-.6,37.4),(-4,38.5)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 solid([(S(12),8),(S(12),22),(sh(12,.94),25)],M,ML,1.5,bias=2),
 solid([(S(13),8.5),(S(13),22),(sh(13,.88),25)],ML,ML,1.5,bias=2),solid([(S(15),8.5),(S(15),22),(sh(15,.88),25)],ML,ML,1.5,bias=2),
 turned_part(90,[(70,7),(77,7),(77,11.5),(86.5,11.5)],16,M,ML,ridges=22,rr=(77,85,11.5),ring=.75,bias=3)]
out=plin([(40,63),(55,58.6),(61,57),(76,53),(90,51)])
top=[(40,24),(56,24)]+smooth([(62,22),(72,16),(82,8),(90,0)]);low=smooth([(88,-5),(80,-2.6),(70,1.4),(60,4.6),(52,6)])+[(40,6)]
parts+=lugs(top+low,lambda d:41-(d-40)*.01,out,ML,M,MD,crease=(0,len(top)-1,len(top)))
curve=smooth([(62,20),(68,19),(76,15.4),(84,10.4),(92,4.6),(102,-3.6),(112,-13),(124,-25.5),(140,-44)])
parts+=Band(curve,plin([(60,41),(142,38)]),11,DARK,EDGE,None,F,[0,1,2,3],close=False).parts()
if __name__=='__main__':
    q=placed(523,497,(0,-1),.2536);SI,GO,GOD='#cdd0d3','#dcb768','#a88440'
    a=''
    for v in(1,-1):
        Y=lambda y:f(140+v*y);a+=P(f'M59.5 {Y(58)}H140.5L138 {Y(142)}H62Z',LIN_,2)
        for h in(-1,1):a+=P(f'M{f(100+h*40.4)} {Y(78.4)}H{f(100+h*30)}V{Y(83)}H{f(100+h*40.4)}Z','#141b2a',.8)+P(f'M{f(100+h*42.5)} {Y(80.7)}H{f(100+h*30.6)}','none',2.4,ML)
        a+=P(f'M80 {Y(96)}H120','none',3,'#1c2437','stroke-linecap="round"')+P(f'M91 {Y(101.4)}H109','none',2,'#1c2437','stroke-linecap="round"')
    from shapely.geometry import Point
    a+=P(pd([(100-x,140+y) for x,y in O]),M,2)+C(69.6,ML,1.5)+C(66,'none',1,'#b9bcc0')+C(58,M,1)+C(49.6,ML,1.1)+C(48.2,'#7b8087',1)
    for x,y in((595,287),(737,454),(663,660),(455,702),(307,541),(378,331)):
        b=math.degrees(math.atan2(x-523,497-y));a+=f'<rect x="-4.6" y="-56.6" width="9.2" height="5.6" fill="#e9eaeb" stroke="{INK}" stroke-width="1" transform="translate(100 140) rotate({b:.0f})"/>'
    m=dot_(q,497,352,14,GO,1)+dot_(q,497,352,10.5,'#c9a04e',.6)
    P2=[(362,420),(395,362),(450,338),(520,334),(590,352),(628,380),(612,420),(600,450),(560,478),(520,480),(430,520),(385,500)]
    P3=[(622,388),(668,424),(690,480),(690,520),(640,548),(590,535),(578,490),(606,452)]
    m+=poly(q,P2,SI,1.2)+poly(q,P3,SI,1.2)
    m+='<clipPath id="b73"><path d="%s"/></clipPath><g clip-path="url(#b73)">'%pd([q(x,y) for x,y in P2])+P(''.join('M%s %sL%s %s'%tuple(f(v) for v in q(x,560)+q(x+70,320)) for x in range(290,680,34)),'none',3.4,'#bdc1c5')+'</g>'
    m+=dot_(q,423,411,6.2,'#1d2024',1)
    for x,y in((500,396),(464,483),(597,476),(609,526),(641,512)):m+=dot_(q,x,y,2.7,'#e4e6e8',.5)+dot_(q,x,y,1.7,'#8d3a86',.5)
    m+=dot_(q,625,438,2.6,'#c98a3c',.7)
    for x,y,r,b in((376,386,3,60),(395,454,2.5,90),(428,454,2,90),(623,383,2.8,40),(672,388,3.4,60),(583,331,2.8,20),(655,497,2.2,30)):m+=scr(q,x,y,r,b)
    rot=[(326,478),(384,486),(402,542),(478,512),(500,540),(548,540),(568,520),(598,548),(642,558),(652,520),(722,515)]
    d_='M'+'L'.join('%s %s'%tuple(f(v) for v in q(x,y)) for x,y in rot)+f'A48.2 48.2 0 0 1 {f(q(326,478)[0])} {f(q(326,478)[1])}Z'
    m+=P(d_,GO,1.4)+arcbar(44.6,100,262,2.2,GOD)
    for x in(420,470,523,580,630):m+=P('M%s %sQ%s %s %s %s'%tuple(f(v) for v in q(523,545)+q((x+523)/2+20,610)+q(x,655)),'none',.8,GOD)
    m+=C(10.8,GO,1.2,y=140)+C(7.4,'#c9a04e',.7)+C(5.2,'#d9dcde',.8)+screw(100,140,2.7,0,'#8f959a',.8)
    a+=clipped('w73',48,m)+C(48.2,'none',1.1)
    back(73,'4 6 8 10 12 13 15 17-19',a);sheet(73,parts)
