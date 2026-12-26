# Hermes Cape Cod CC1.710. Case 112 units = 29 mm, so 1 mm = 3.86 units. 8.5 mm = 33 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"061"))
from parts61 import *
from math import sqrt
S1,S2,S3='#c9ccd0','#e2e4e6','#a4a8ad';DARK,EDGE,LIN_='#7b4a2c','#64391f','#c08a5c'
F=Front('065/front.svg');n=len(F.kids)
inn=lin([(0,43),(48,43),(58,41.6),(66,39.4),(74,37),(78,37.4)])
out=plin([(0,56),(53,56),(60,55.3),(66,53),(71,49),(75,43.6),(78,38.6)])
top=lin([(0,25.5),(30,24.5),(52,20),(66,14),(74,8.5),(78,4)]);bot=lin([(0,5),(30,4.4),(52,1),(66,-3),(74,-4.2),(78,-2)])
sq=lambda a,b:[(-a,-b),(a,-b),(a,b),(-a,b)]
i0=next(i for i,k in enumerate(F.kids) if k.get('width')=='86.4')
parts=[solid([(sq(40,49),0),(sq(43,54),4)],S1,None,1.4,bias=-14,bottom=S1),solid([(sq(43.4,56),3.5),(sq(43.4,56),25),(sq(43.2,54),28.6)],S1,S2,1.6),
 flank2(1,78,inn,out,top,bot,S2,S1,S3),flank2(-1,78,inn,out,top,bot,S2,S1,S3),
 flat(F,(i0,n-1),28.7),
 solid([(sq(42,42),28.5),(sq(41,41),32.6)],GL,GL,1.1,layer=1,views=SIDES,bias=6),
 turned_part(90,[(50,4),(57,4),(57,7.4),(62.4,7.4),(63.4,6.4)],13,S1,S1,ridges=24,rr=(57,62.4,7.4),bias=6,ring=.7)]
for v in(-1,1):parts.append(solid([([(-6.6,v*54),(6.6,v*54),(6.6,v*65),(-6.6,v*65)],3),([(-6.6,v*54),(6.6,v*54),(6.6,v*65),(-6.6,v*65)],12)],S3,S1,1.4,at=(0,v*58,5)))
curve=smooth([(64.8,2.6),(65.4,5.2),(67.6,7),(71,7.4),(76,6.2),(86,.8),(97,-7),(108,-16.4),(118,-27),(127,-38)])
parts+=Band(curve,36.8,8.5,DARK,EDGE,LIN_,F,[0,1]).parts()
if __name__=='__main__':
    a=''
    for v in(1,-1):
        y=lambda d:f(140+v*d)
        a+=P(f'M63 {y(82)}H137V{y(144)}H63Z',LIN_,1.8)+P(f'M69 {y(84)}V{y(143)}M131 {y(143)}V{y(84)}','none',1.2,'#ecdcc6','stroke-dasharray="3.4 2"')+P(f'M63 {y(65)}H137V{y(82)}H63Z',DARK,1.8)
    a+='<path d="M58.5 86H141.5Q143.5 86 143.5 88V192Q143.5 194 141.5 194H58.5Q56.5 194 56.5 192V88Q56.5 86 58.5 86Z" fill="%s" stroke="%s" stroke-width="1.6"/>'%(S1,INK)
    a+=P('M65 99Q100 94 135 99V181Q100 186 65 181Z','#d6d8db',1)
    for x in(61.6,138.4):
        for y in(91.6,188.4):a+=screw(x,y,3,35,S3,.9)
    a+=C(29,S3,1.1)+C(27.4,'none',2.4,'#c9ccd0',more='stroke-dasharray="1.1 1"')+C(25,'#c3bfb4',.9)+C(10,'none',1.6,'#8f8b80')+bars_([(94,106,140)],'#8f8b80',2.6)+bars_([(84,116,103.5),(86,114,176.5)],S3,1.8)
    back(65,'2-6 9-12',a)
    p=HERE+'/065/back.svg';s=open(p).read()
    # strap lining first, then the mirrored case
    k=s.index('<g transform="translate(200 0) scale(-1 1)">');e=a.index('<path d="M58.5 86H141.5');st=a[:e];s=s.replace(st,'');s=s[:k]+st+s[k:];open(p,'w').write(s)
    info(65,basis=dict(back='photo',side='photo'),thickness_mm=8.5,width_mm=29,
     back='Solid square steel plate with sloped edges, held by four small screws in the corners. In the middle is a round raised medal with a ribbed rim. Its picture is left out, and lettering is shown as bars.',
     side='Slim and gently curved to follow the wrist. The rounded side bars run past the square case and bend down to hold the strap. A small ridged crown sits at 3.',
     sources=[dict(title='My Eastern Watch Collection, Cape Cod CC1.710',url='https://easternwatch.blogspot.com/2026/07/hermes-cape-cod-cc1710-automatic-double.html'),dict(title='Collector Square, Cape Cod CC1.710',url='https://www.collectorsquare.com/en/watches/hermes/cape-cod/hermes-cape-cod-watch-in-stainless-steel-ref-cc1-710-circa-2010-349946.html')],
     front_corrected='Drawn again from a front photo: rounded side bars, centre tabs, straight frame, open outlined numerals, round minute track and steel hands.')
    json.dump({"facts":{"ring":"Square steel frame between two rounded side bars","markers":"Outlined Arabic numerals, 3 replaced by date","hands":"Slim steel sticks, thin steel seconds"},
     "description":"A square dial between two rounded steel bars that bend inwards at both ends, like half links of an anchor chain. A small steel tab sits in the middle above and below the square. The pale silver dial has large outlined numerals around a round dotted minute track. It is worn on a brown leather strap with pale stitching.",
     "parts":[dict(name=x,text=y) for x,y in (("Case","Polished steel. A square of 29 mm between two long side bars, about 40 mm tall, with well rounded outer corners."),("Lugs","The ends of the side bars. They curve inwards, like the half links of an anchor chain. A small tab stands in the middle above and below the square."),("Crown and buttons","Small ridged steel crown at 3. No buttons."),("Ring","No round ring. The square dial has a thin dark frame, with wider steel edges above and below."),("Glass","Flat square clear glass."),("Dial","Square, pale silver. A faint rounded square in the middle stands in for the fine chain pattern of the real dial."),("Lettering","Two dark bars above the centre stand in for the name. The word Automatic is kept below the centre."),("Minute track","A round ring of short lines in the middle of the dial, thicker at the hours."),("Hour markers","Large upright Arabic numerals placed in a square, drawn as open outlines. The 3 makes room for the date. The letter style is simplified."),("Hour hand","Slim steel stick with rounded ends."),("Minute hand","Same steel stick, longer."),("Seconds hand","Thin steel hand in the centre."),("Date","White window at 3 with rounded corners and a black frame, showing 25."),("Small dials","None."),("Band","Smooth brown leather strap, about two thirds of the case width, with pale stitching along the sides."),("Join","The strap sits between the bent bar ends on a pin. A gap shows on both sides of the centre tab."))],
     "identify":["A square dial with two rounded side bars like half chain links, and a small tab above and below.","The Cartier Tank is also rectangular, but has straight side bars and Roman numerals.","Often seen with a long strap that goes around the wrist twice."]},open(HERE+'/065/text_fix.json','w'),indent=1)
    sheet(65,parts)
