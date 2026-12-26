# F.P. Journe Chronometre a Resonance 38 mm. Case 150 units = 38 mm, so 1 mm = 3.95 units. 8.8 mm = 35 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"061"))
from parts61 import *
from math import sqrt
G,GL_,GD='#d3a77c','#ecd0ae','#a97c55';DARK,EDGE,LIN_='#5e2226','#451619','#3a2a26'
F=Front('069/front.svg')
def crown(a):return turned_part(a,[(66,5),(76.5,5),(76.5,13.5),(79.5,13.5),(83,11),(84,8.5)],16,G,GL_,ridges=26,rr=(76.8,80.5,13.3),bias=-2)
parts=[body(circle(71),[(-1.5,0),(0,1.5),(0,6)],GL_,bottom=GL_,bias=-20,s=1.1),
 body(circle(69.5),[(0,5),(0,19)],G,s=1.1,bias=-18),
 body(circle(75),[(-5,17.5),(-1.5,18.8),(0,21.5),(0,24.5),(-1.5,28),(-5,30.6),(-9.5,31.2)],GL_,cap=GL_,layer=1),
 flat(F,(11,33),31.2),flat(F,[0],31),
 body(circle(64),[(0,31),(-1,33.4),(-5,34.7)],GL,s=1.2,layer=1,views=SIDES,bias=5),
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
    a+=C(75,GL_,1.8)+C(72,G,.9)+C(60.5,GD,1)+C(59,MV,1)
    for t in(36,90,144,216,270,324):
        x,y=pol(70,t);a+=screw(x,y,3,t+20,'#77797d',.9)
    for s,e in((48,82),(98,136),(156,204),(224,262)):a+=arcbar(66.3,s,e,3,GD)
    a+='<clipPath id="w69b"><circle cx="100" cy="140" r="58.4"/></clipPath><g clip-path="url(#w69b)">'
    a+=P(''.join(f'M40 {y}H160' for y in range(88,200,7)),'none',.6,'#b2b5b8')
    # balances at the bottom, in their dark opening
    a+=P('M44 165Q60 150 100 158Q140 150 156 165V205H44Z','#8b8d91',1)
    for h in(-1,1):
        cx=100+h*19.6
        a+=P(f'M{100+h*58} 128H{f(100+h*44)}Q{f(100+h*36)} 143 {f(100+h*22)} 134L{f(100+h*14)} 146','none',3,MD)
        a+=C(19.5,'none',2.6,'#c79a45',x=cx,y=177)+P(''.join(f'M{f(cx)} 177L{f(cx+18.6*sin(D(t)))} {f(177-18.6*cos(D(t)))}' for t in(h*70,h*160,h*250)),'none',1.6,'#c79a45')
        a+=P(f'M{f(100+h*2.6)} 146L{f(100+h*2.6)} 166L{f(100+h*12)} 184Q{f(100+h*22)} 187 {f(100+h*27)} 178L{f(100+h*14)} 146Z',ML_,1.1)+C(5.5,ML_,.9,x=cx,y=177)+C(2.3,'#a8386b',.6,x=cx,y=177)
        a+=screw(100+h*7,157,3.2,40,'#33363b',.8)+screw(100+h*17,143,3.2,-20,'#33363b',.8)
    a+='</g>'
    for h in(-1,1):
        a+=C(16.3,'#aeb1b5',1.2,x=100+h*25,y=109)+C(14.6,'none',1.6,'#8a8d92',x=100+h*25,y=109,more='stroke-dasharray="1 1"')+screw(100+h*25,109,4.2,30,'#33363b',.9)
        for x,y in((31.5,132),(40,145),(31.5,156.5),(41,164)):a+=C(2.2,'#a8386b',.8,x=100+h*x,y=y)
        for x,y in((53,122),(55,136),(54,153),(21,89)):a+=screw(100+h*x,y,2.9,35,'#33363b',.8)
    a+=C(11.5,'#b9bcc0',1.1,y=98)+C(10,'none',1.4,'#8a8d92',y=98,more='stroke-dasharray="1 1"')+C(1.8,'#33363b',.5,x=96,y=98)+C(1.8,'#33363b',.5,x=104,y=98)
    a+=P('M95.5 120H104.5L101.8 136V166L100 169L98.2 166V136Z','#33363b',.9)+C(4,'#8a8d92',.9,y=139)
    a+=C(59,'none',1)
    back(69,'',a)
    info(69,basis=dict(back='research',side='research'),thickness_mm=8.8,width_mm=40,
     back='A gold rim with six screws and raised lettering, shown as bars, around a large window. The movement is a mirror image left and right: two big toothed wheels at the top and two golden balance wheels side by side at the bottom. This is the silver-coloured brass movement of the first watches. The 2006 watch drawn on the front has a rose gold movement with one large plate at the top.',
     side='Slim, with a rounded polished gold ring that sticks out over a straight case side. The lugs curve down below the back. One crown stands at 12 between the lugs, the other at about 4. Drawn from an earlier rose gold watch with the same case design.',
     sources=[dict(title='European Watch Company, Chronometre a Resonance 38 mm rose gold',url='https://www.europeanwatch.com/watch/fp-journe-resonance-brass-chronometre-resonance-18k-rose-38mm-bra-51191')],
     front_corrected='Lugs shortened, because a photo of the whole watch shows them about 12% shorter.')
    sheet(69,parts)
