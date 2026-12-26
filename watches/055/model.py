# Breguet Type XX, 1950s, 38 mm. Case 140 units = 38 mm, so 1 mm = 3.7 units. 14.3 mm = 53 units thick with the domed glass (dealer listing of a naval watch).
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
F=Front('055/front.svg');lg=lin([(26,64.2),(50,54.5),(70,46.5),(85,42.5)])
out=lambda y:lg(y) if abs(y)>=26 else 0
R=lambda y:max(out(y),(68.6**2-y*y)**.5 if abs(y)<27 else 0)
top=lin([(0,28.5),(30,28.5),(48,25),(68,14),(85,3)]);bot=lin([(0,9),(38,9),(58,4),(74,-2),(85,-5)])
parts=[body(circle(66),[(-22,0),(-6,4),(-1,6),(0,9.2)],SL,bottom=SL,bias=-24),body(circle(68.6),[(0,9),(0,28.5)],SL,bias=-22),
 flank(1,85,37,R,top,bot,ST,SL,SD,(79.5,-.4,1.9)),flank(-1,85,37,R,top,bot,ST,SL,SD,(79.5,-.4,1.9)),
 body(circle(70),[(-1,28.5),(0,29.3),(0,36),(-1,36.8)],SL,layer=1,knurl=132),
 body(circle(67),[(0,36.6),(-1.4,38.6),(-5,39.8)],SW,cap=ST,layer=1),
 flat(F,(24,74),39.9),
 body(circle(61),[(0,39.6),(-.4,44),(-3,48.6),(-12,51.8),(-28,53)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(61,[(0,39.6),(-.4,44),(-3,48.6),(-10,51.4)]),
 turned_part(90,[(66,5),(72.6,5),(73,10.8),(76.5,13),(82,12.8),(87,10),(90.4,4.5)],18.5,SL,SW,ridges=20,rr=(74,85,12.4),bias=-3)]
for a in(56.6,123.4):parts.append(turned_part(a,[(64,3),(78,3),(78,5.4),(87,5.4),(88,4.6)],18.5,SL,SL,bias=-3))
DARK,EDGE,LIN_='#26272b','#191a1d','#c49a6c'
curve=smooth([(77.9,-2.6),(78.1,.8),(79.6,3.3),(83,4),(89,2),(99,-3.8),(110,-12.6),(124,-24.5),(140,-40)])
parts+=Band(curve,plin([(78,35.5),(140,34.5)]),8.5,DARK,EDGE,LIN_,F,[0,1,2]).parts()
if __name__=='__main__':
    e=''
    for v in(1,-1):
        y=lambda d:140+v*d
        e+=P(f'M65 {y(78)}L65.8 {y(140)}H134.2L135 {y(78)}Z',LIN_,2)+P(f'M65 {y(78)}L65.2 {y(88)}H134.8L135 {y(78)}Z',DARK,1.4)
        for h in(-1,1):e+=P(f'M{100+h*37.6} {y(84.4)}L{100+h*41.8} {y(84.4)}L{100+h*45.6} {y(73)}H{100+h*37.6}Z',SD,0)
    a=C(70,SL,1.8)+C(66.5,ST,1.2)
    n=12;a+=P('M'+'L'.join(f'{f(100+60*sin(D(30*i+15)))} {f(140-60*cos(D(30*i+15)))}' for i in range(n))+'Z',SW,1.2)
    a+=P('M'+'L'.join(f'{f(100+56*sin(D(30*i+15)))} {f(140-56*cos(D(30*i+15)))}' for i in range(n))+'Z',SL,.8)
    # engraving as on a naval watch (dealer photo): small service marks between four larger lines. Maker name and number are bars.
    a+=P('M80 105H120M81 125H119M83 141H117M79 159H121M80 175H120','none',1.3,SD,'stroke-linecap="round"')
    a+=P('M73 115.5H127M83 167H117','none',4.2,SD,'stroke-linecap="round"')
    for y,t,ls in((136.2,'MARINE NATIONALE',.5),(152.7,'AERONAUTIQUE-NAVALE',0)):a+=f'<text x="100" y="{y}" font-size="7.6" font-weight="normal" letter-spacing="{ls}" fill="#7d838a" stroke="none">{t}</text>\n'
    back(55,'0 3 6-12 13 15 17 19',e+a);sheet(55,parts)
