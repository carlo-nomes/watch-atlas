# F.P. Journe Chronometre a Resonance, 40 mm watch of 2006. Case 150 units = 40 mm, so 1 mm = 3.75 units. 9.1 mm = 34 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"061"))
from parts61 import *
from math import sqrt
G,GL_,GD='#d3a77c','#ecd0ae','#a97c55';DARK,EDGE,LIN_='#5e2226','#451619','#3a2a26'
F=Front('069/front.svg')
def crown(a):return turned_part(a,[(66,5),(76.5,5),(76.5,13.5),(79.5,13.5),(83,11),(84,8.5)],16,G,GL_,ridges=26,rr=(76.8,80.5,13.3),bias=-2)
parts=[body(circle(71),[(-1.5,0),(0,1.5),(0,6)],GL_,bottom=GL_,bias=-20,s=1.1),
 body(circle(69.5),[(0,5),(0,19)],G,s=1.1,bias=-18),
 body(circle(75),[(-5,16.9),(-1.5,18.2),(0,20.9),(0,23.9),(-1.5,27.4),(-5,30),(-9.5,30.6)],GL_,cap=GL_,layer=1),
 flat(F,(11,33),30.6),flat(F,[0],30.4),
 body(circle(64),[(0,30.4),(-1,32.8),(-5,34.1)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 crown(0),crown(117)]
top=[(48,19),(58,19)]+smooth([(60,19),(67,17.4),(74,13),(81,6),(88,-1.6)]);low=smooth([(86.6,-7.4),(80,-6),(73,-1.2),(66,3),(58,5)])+[(48,5)]
parts+=lugs(top+low,39,plin([(0,60),(48,60),(63,54.5),(83,52),(88,48.5)]),GL_,G,GD,crease=(0,len(top)-1,len(top)))
curve=smooth([(77.4,-2.4),(77.8,.4),(79.3,2.3),(82,2.8),(86,2),(94,-2.6),(104,-9.5),(114,-18),(124,-28),(134,-39)])
parts+=Band(curve,37,8,DARK,EDGE,LIN_,F,[1,2]).parts()
if __name__=='__main__':
    MV,ML_,MD='#c6c8ca','#dfe1e3','#77797d'
    a=''
    for v in(1,-1):
        y=lambda d:f(140+v*d)
        a+=P(f'M63 {y(87)}H137V{y(144)}H63Z',LIN_,1.8)+P(f'M63 {y(78)}Q100 {y(88)} 137 {y(78)}V{y(93)}Q100 {y(98)} 63 {y(93)}Z',DARK,1.4)
    def cr(a_):return f'<g transform="translate(100 140) rotate({a_})"><rect x="-6" y="-79" width="12" height="9" fill="{GD}" stroke="{INK}" stroke-width="1"/><path d="M-15 -77Q-14 -83 -9 -84H9Q14 -83 15 -77Q0 -73 -15 -77Z" fill="{G}" stroke="{INK}" stroke-width="1.6"/><path d="M-13 -76.5L-10 -83M-10 -76.5L-7 -83M-7 -76.5L-4 -83M-4 -76.5L-1 -83M-1 -76.5L2 -83M2 -76.5L5 -83M5 -76.5L8 -83M8 -76.5L11 -83M11 -76.5L14 -83" fill="none" stroke="{INK}" stroke-width=".8"/></g>'
    for h in(1,-1):
        for v in(1,-1):
            X=lambda x:f(100+h*x);Y=lambda y:f(140+v*y)
            a+=P(f'M{X(39)} {Y(56)}V{Y(85)}Q{X(39)} {Y(88)} {X(42)} {Y(88)}H{X(47)}Q{X(51)} {Y(88)} {X(52)} {Y(83)}L{X(54.5)} {Y(63)}Q{X(57)} {Y(51)} {X(65)} {Y(36)}Z',G,1.8)+P(f'M{X(39)} {Y(73)}H{X(53.3)}','none',.9)
    a+=cr(0)+cr(-117)
    # caseback and movement of the 2006 watch, measured on a straightened Phillips photo of the back
    PL,PS,RC,TX,ST,SD_='#e6c796','#d3b07f','#7d5f3c','#b08a57','#b9bcc0','#6d7075'
    a+=C(75,GL_,1.8)+C(72,G,.9)+C(57.6,GD,1)+C(56,PL,1)
    for t in range(30,360,60):
        x,y=pol(66,t);a+=C(3.9,GD,.7,x=x,y=y)+screw(x,y,2.9,t+20,'#77797d',.9)
    for s_ in(40,100,160,220,280):a+=arcbar(65,s_,s_+40,3,GD)
    a+='<clipPath id="w69b"><circle cx="100" cy="140" r="55.4"/></clipPath><g clip-path="url(#w69b)">'
    a+=P(''.join(f'M40 {y}H160' for y in range(86,200,5)),'none',.6,PS)
    X=lambda h,x:f(100+h*x);Y=lambda y:f(140+y)
    # open lower part with the two balance wheels
    a+=P(f'M{X(1,-12)} {Y(9)}L{X(1,-33)} {Y(25)}Q{X(1,-38)} {Y(28)} {X(1,-41)} {Y(25)}Q{X(1,-43)} {Y(17)} {X(1,-47)} {Y(16.5)}H{X(1,-60)}V{Y(60)}H{X(1,60)}V{Y(16.5)}H{X(1,47)}Q{X(1,43)} {Y(17)} {X(1,41)} {Y(25)}Q{X(1,38)} {Y(28)} {X(1,33)} {Y(25)}L{X(1,12)} {Y(9)}Z',RC,1)
    for h in(-1,1):
        cx=100+h*18
        a+=C(16.5,'none',4,INK,x=cx,y=174.5)+C(16.5,'none',2.6,'#c79a45',x=cx,y=174.5)+P(''.join(f'M{f(cx)} 174.5L{f(cx+15.5*sin(D(t)))} {f(174.5-15.5*cos(D(t)))}' for t in(h*70,h*190,h*310)),'none',1.6,'#c79a45')
    # the bridge that holds both balance wheels, shaped like an upside-down V
    a+=P(f'M{X(1,-11)} {Y(6)}H{X(1,11)}L{X(1,27)} {Y(30)}Q{X(1,29)} {Y(41)} {X(1,19)} {Y(42)}Q{X(1,12)} {Y(42)} {X(1,10)} {Y(36)}L100 {Y(22)}L{X(1,-10)} {Y(36)}Q{X(1,-12)} {Y(42)} {X(1,-19)} {Y(42)}Q{X(1,-29)} {Y(41)} {X(1,-27)} {Y(30)}Z',PL,1.1)
    a+=P(''.join(f'M{X(1,-9-(y-9)*.62)} {Y(y)}H{X(1,9+(y-9)*.62)}' for y in(11,16,21)),'none',.6,PS)
    for h in(-1,1):
        a+=C(6,ST,.9,x=100+h*18,y=174.5)+C(3.2,'none',.6,SD_,x=100+h*18,y=174.5)+C(1.9,'#a8386b',.6,x=100+h*18,y=174.5)
        a+=screw(100+h*7,155,2.6,35,'#8a8d92',.8)
        # wavy channel between the top plate and the side bridges
        d=f'M{X(h,60)} {Y(-11)}H{X(h,41)}Q{X(h,37)} {Y(-11)} {X(h,36.5)} {Y(-6)}Q{X(h,36)} {Y(-1.500)} {X(h,31)} {Y(-1.500)}Q{X(h,25)} {Y(-1.500)} {X(h,23)} {Y(-6)}Q{X(h,20)} {Y(-11)} {X(h,16.5)} {Y(-6)}Q{X(h,13.5)} {Y(-1)} {X(h,4)} {Y(0)}'
        a+=P(d,'none',3,INK)+P(d,'none',1.5,RC)
        for x,y in((23,-28.5),(29.5,-8),(37,5),(30,14.5),(39.5,21)):a+=C(3.1,'#d9b57f',.7,x=100+h*x,y=140+y)+C(1.8,'#a8386b',.5,x=100+h*x,y=140+y)
        for x,y in((48.5,-16),(51,-3.500),(50,10.5),(18+h,5.5+h*2.5)):a+=screw(100+h*x,140+y,2.7,35+h*20,'#8a8d92',.8)
        a+=C(7,'none',1.1,TX,x=100+h*23,y=111.5,more='stroke-dasharray="9 3"')
    # winding wheel in its opening at the top, with the curved steel click spring
    a+=C(11.8,RC,1,x=101,y=100)+C(9,'#8a8d92',1,x=101,y=100)+C(8,'none',1.6,SD_,x=101,y=100,more='stroke-dasharray="1 1"')+screw(101,100,3,90,ST,.8)
    cl=f'M{f(101+11.2*sin(D(40)))} {f(100-11.2*cos(D(40)))}A11.2 11.2 0 1 0 {f(101+11.2*sin(D(215)))} {f(100-11.2*cos(D(215)))}'
    a+=P(cl,'none',2.6,INK)+P(cl,'none',1.3,ST)+screw(113.5,90.5,2.4,60,'#8a8d92',.8)+C(1.5,'#8a8d92',.6,x=94.5,y=87)
    # lettering as bars
    a+=arcbar(50,-58,-24,1.9,TX)+arcbar(50,24,58,1.9,TX)+bars_([(57,83,124.5),(112,135,124.5)],TX,1.8)
    # steel pointer and ring on the centre line, small wheel and steel plate beside it
    a+=C(4.2,'#c79a45',.8,x=109.5,y=137.5)+C(3.4,'none',1,INK,x=109.5,y=137.5,more='stroke-dasharray=".8 .8"')
    a+=P('M103 141.5L111.5 139L115.5 144.5L109.5 150.5L103 147.500Z','#8a8d92',.9)+screw(108.5,144.5,2.3,20,ST,.7)
    a+=P('M96.800 122H103.2L101.3 135.5H98.700Z',SD_,.9)+C(3.5,ST,.9,y=138.5)+C(1.7,PL,.7,y=138.5)
    a+='</g>'+C(56,'none',1)
    back(69,'',a)
    info(69,basis=dict(back='photo',side='research'),thickness_mm=9.1,width_mm=40,
     back='A gold rim with six evenly spaced screws around a large window. Engraved lettering on the rim is shown as bars between the screws. The movement is rose gold with fine stripes. One large plate covers the top half, with a steel winding wheel in a round opening near 12. A wavy channel separates it from two side bridges. Below, a bridge shaped like an upside-down V holds two golden balance wheels side by side. Pink jewels and steel screws are spread in a mirror image left and right.',
     side='Slim, with a rounded polished gold ring that sticks out over a straight case side. The lugs curve down below the back. One crown stands at 12 between the lugs, the other at about 4. The shape follows dealer photos of other rose gold watches of this model, not this exact watch.',
     sources=[dict(title='Phillips, F.P. Journe Chronomètre à Résonance, black mother-of-pearl, Geneva 2022',url='https://www.phillips.com/detail/f.p.-journe/164546'),dict(title='Phillips, F.P. Journe Chronomètre à Résonance, black mother-of-pearl, New York 2025',url='https://www.phillips.com/detail/fp-journe/226437'),dict(title='European Watch Company, Chronometre a Resonance 40 mm rose gold',url='https://europeanwatch.com/watch/f-p-journe-chronometre-resonance-chronometre-resonance-18k-rose-g-35044'),dict(title='Master Horologer, Chronomètre à Résonance 40 mm in platinum and red gold',url='https://masterhorologer.com/2008/08/02/f-p-journe-chronometre-a-resonance-40mm-versions-in-platinum-and-red-gold/')],
     front_corrected='Lugs shortened, because a photo of the whole watch shows them about 12% shorter.')
    sheet(69,parts)
