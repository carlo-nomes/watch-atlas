# Jaeger-LeCoultre Memovox E855. Case 142 units = 37 mm, so 1 mm = 3.84 units. About 13 mm = 50 units thick with the domed glass.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
F=Front('060/front.svg');lg=lin([(50,46.7),(58,46),(66,44.9),(72,43.4),(79,41.4),(83.5,38)])
out=lambda y:lg(y) if abs(y)>=50 else (max(0,68.4**2-y*y))**.5
top=lin([(0,27),(44,27),(54,24.6),(66,17),(76,11),(83.5,8)]);bot=lin([(0,9.5),(42,9.5),(56,5),(70,-1.4),(83.5,-4.4)])
parts=[body(circle(66),[(-20,0),(-3,5),(0,6.4),(0,9.6)],SL,bottom=SL,bias=-24),body(circle(68.4),[(0,9.5),(0,27)],SL,bias=-22),
 flank(1,83.5,36,out,top,bot,ST,SL,SD,None,[25,27],F),flank(-1,83.5,36,out,top,bot,ST,SL,SD,None,[29,31],F),
 body(circle(71),[(-2.4,27),(0,28.4),(0,33),(-3,37),(-6.4,38.4)],SW,cap=ST,layer=1),
 flat(F,(35,76),38.5),
 body(circle(62.6),[(0,38.2),(-.5,42),(-4,46.4),(-16,49.2),(-30,50)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(62.6,[(0,38.2),(-.5,42),(-4,46.4),(-12,48.6)])]
for a in(64.3,115.7):parts.append(turned_part(a,[(64,6),(70.6,6),(70.8,9.2),(79,9.2),(80,8)],18,SL,SL,ridges=20,rr=(71,79,9.2),bias=-3,ring=.8))
DK,ED,LI='#8a4a2a','#5e2f19','#d9b98f'
curve=smooth([(70.6,-1.2),(70.9,2.6),(72.8,5.8),(76.8,7),(83,5.7),(92,1.2),(102,-5.4),(113,-13.8),(124,-23.8),(140,-40)])
parts+=Band(curve,34.4,9.5,DK,ED,LI,F,(0,7)).parts()
if __name__=='__main__':
    e=''
    for v in(1,-1):
        y=lambda d:140+v*d
        e+=P(f'M65.5 {y(71)}L66 {y(140)}H134L134.5 {y(71)}Z',LI,2)+P(f'M65.5 {y(71)}L65.6 {y(83)}H134.4L134.5 {y(71)}Z',DK,1.4)+P(f'M69 {y(90)}L70.5 {y(97)}M131 {y(90)}L129.5 {y(97)}','none',1.8,'#efe6d6','stroke-linecap="round"')
    a=C(71,SL,1.8)+C(67.6,ST,1)
    for i in range(5):a+=f'<rect x="-4.6" y="-67.4" width="9.2" height="3.4" fill="#7d838a" stroke="{INK}" stroke-width=".9" transform="translate(100 140) rotate({72*i})"/>'
    a+=C(64.4,SW,1.2)+C(46,ST,.9)+P('M87 161H113','none',3,SD,'stroke-linecap="round"')
    back(60,'0 4 8-24 26 28 30',e+a);sheet(60,parts)
