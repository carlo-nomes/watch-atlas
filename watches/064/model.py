# Chanel J12 38 mm, H0970. Ring 150 units = 38 mm, so 1 mm = 3.95 units. 11 mm = 43 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"061"))
from parts61 import *
from math import sqrt
W,WS,WD='#f3f1ec','#e2dfd8','#c9c6be'
F=Front('064/front.svg')
out=plin([(0,65),(37,65),(80,42),(83,40)])
top=lin([(0,22),(40,22),(62,20.5),(83,16)]);bot=lin([(0,3),(45,3),(66,2),(83,-1)])
T=pts(F,12);T=T[:-1] if T[0]==T[-1] else T
R0=max(hypot(x,y) for x,y in T)
def notch(V):
    o=''
    for i in range(24):
        a=2*pi*i/24;x,y=74.5*sin(a),-74.5*cos(a);o+=lines([((x*cos(q)-y*sin(q),x*sin(q)+y*cos(q),23.4),(x*cos(q)-y*sin(q),x*sin(q)+y*cos(q),31),(x/75,y/75,0)) for q in(-.05,.05)],V,.8)
    return o
hx=lambda k,z:([(x*k,y*k) for x,y in((-37,-75),(37,-75),(61,-34),(61,34),(37,75),(-37,75),(-61,34),(-61,-34))],z)
parts=[solid([hx(.97,0),hx(1,1.2),hx(1,4)],SL,None,1.4,bias=-20,bottom=SL),bridge(83,out,top,bot,W,WS),
 ring(0,0,[(68,20.5),(68,23)],SD,None,1.2),
 solid([(T,23),(T,31),([(x*.96,y*.96) for x,y in T],33.5)],SL,SL,1.4,layer=1,extra=notch),
 flat(F,(12,59),33.6),
 body(circle(70.5),[(0,33.4),(-1.5,35.4),(-11,38)],W,W,s=1.2,layer=1,views=SIDES,bias=4),
 body(circle(58),[(0,37.6),(-.5,40.5),(-3,42.6),(-8,43)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 turned_part(90,[(62,5),(76,5),(76,11.5),(88,11.5),(89,10.5)],14.5,SL,SL,ridges=16,rr=(76,88,11.5),bias=6),
 turned_part(90,[(89,8.6),(91,7),(92.8,1.2)],14.5,W,W,bias=9)]
for v in(-1,1):parts.append(solid([([(60,v*24),(68,v*21),(76,v*20.6),(80,v*15.5),(76,v*8),(60,v*8)],6),([(60,v*24),(68,v*21),(76,v*20.6),(80,v*15.5),(76,v*8),(60,v*8)],21)],WS,W,1.5,bias=2))
curve=smooth([(83.6,13.6),(88,13),(95,10),(104,4),(113,-4),(121,-13),(127,-21)])
parts+=Bracelet(curve,33,12,W,WS,None,F,[0,1,2,3,4],joints=(84,106,117)).parts()
if __name__=='__main__':
    a=''
    for v in(1,-1):
        for x in(-1,1):a+=f'<rect x="{100+x*23-10}" y="{f(140+(v*62 if v>0 else -84))}" width="20" height="22" fill="{WS}" stroke="{INK}" stroke-width="1.2"/>'
        a+=f'<rect x="87" y="{f(140+(v*70 if v>0 else -92))}" width="26" height="22" fill="{W}" stroke="{INK}" stroke-width="1.2"/>'
    a+=P('M63 80H137L161 107V173L137 200H63L39 173V107Z',ST,1.6)+P('M67 84V80M133 84V80','none',.8,LIN)
    a+=C(46,'#cfd2d5',1)+bars_([(82,118,120)],SD,4)+bars_([(91,109,128)],SD,2)+bars_([(90,110,152)],SD,4)
    a+=arcbar(52,-28,28,2,SD)+arcbar(52,-72,-108,2,SD)+arcbar(52,72,108,2,SD)+arcbar(52,152,208,2,SD)
    for x,y,t in((47,34,20),(34.5,47,60)):
        for h in(-1,1):
            for v in(-1,1):a+=screw(100+h*x,140+v*y,3.6,t*h*v+20,SD,1)
    for v in(-1,1):a=P(f'M37 {f(140+v*27)}L31 {f(140+v*22)}Q21 {f(140+v*21)} 20.5 {f(140+v*15)}L25 {f(140+v*9)}H37Z',W,1.6)+a
    back(64,'0-4 8-11 5',a)
    info(64,basis=dict(back='photo',side='photo'),thickness_mm=11.0,width_mm=38,
     back='Flat brushed steel plate set in the white ceramic case. Eight slotted screws hold it, two near each corner. A thin circle is engraved in the middle, with short lines of lettering, shown here as bars.',
     side='A white ceramic side with a smooth, curved surface that runs into the bracelet. Above it sits a steel ring with wide notches and a white sloped scale. The crown at 3 is steel with a rounded white stone, between two small white guards.',
     sources=[dict(title='European Watch Company, Chanel J12 H0970',url='https://www.europeanwatch.com/watch/chanel-h0970-j12-white-ceramic-automatic-38mm-17083')],front_corrected='Care pass: hour numerals and date window set upright, as on dealer photos. Later pass: the numerals lean to the right, as on the real watch.')
    sheet(64,parts)
