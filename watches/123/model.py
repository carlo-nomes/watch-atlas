# Swatch GB001. 151 units = 34 mm, so 1 mm = 4.44 units. Thickness 8.75 mm = 39 units.
# The front comes from draw.py. Shell, side and back follow the Gent case of watch 15 (same mould); no back or side photo of a GB001 itself was found, but the back was checked against photos of a GN400 of 1983.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(os.path.dirname(H_),'015'),os.path.dirname(H_)]
from kit import *
from extra import *
K,KD,KS='#2a2b2e','#1f2022','#242528'
F=Front('123/front.svg');w=edge(F,[4]);N=len(F.kids)-1
low=curve_((0,0),(50,0),(68,-1.5),(86,-6));top=curve_((0,29),(44,29),(60,23.5),(74,13.5),(86,5.5))
notch=lambda V,v:path(pd([V.pr(x,v*y,top(y)+.1) for x,y in((-44,86),(-27,86),(-27,81),(-15,81),(-15,86),(15,86),(15,81),(27,81),(27,86),(44,86))],False),s=1.6)+''.join(path(pd([V.pr(x,v*86.1,top(86)) for x in q],False),s=2.6,c=K) for q in((-25.4,-16.6),(16.6,25.4)))
parts=[
 hull(w,86,[(-4,85.5,low),(0,86,lambda y:low(y)+3),(0,86,lambda y:top(y)-4),(-1.5,86,lambda y:top(y)-1.2),(-4,86,top)],[KD,K,K,K],K,bottom=KD,n=44),
 *[free(lambda V,v=v:notch(V,v) if V.v[2]>.1 or V.v[1]*v>.5 else '',(0,v*80,10),TURN+('top','bottom'),12) for v in(-1,1)],
 body(circle(72),[(0,25),(0,34),(-1.5,37.5),(-3.5,39)],'#d9dcda',cap='#c9cac8',layer=1),               # clear glass with a thick edge
 art(F,[6,7],39),art(F,(8,N),38,1),
 rod(90,68,81.4,8.6,13,'#9a9c9e','#bfc1c2',ridges=16),
]
B=Band([(80,8.5),(86,5.5),(100,-1.5),(112,-9),(124,-18.5),(140,-35)],line((80,42.5),(86,42.5),(104,38),(141,36.5)),9.5,KS,'#1c1d1f',None,close=False)
parts+=B.parts()
if __name__=='__main__':
    a=' '.join(f'{k}="{v}"' for k,v in F.attrs.items())
    m=F.xml([0,1,2,3,4])
    b='<circle cx="22.5" cy="40" r="31" fill="#1f2022" stroke="#15171c" stroke-width="1.4"/><circle cx="22.5" cy="40" r="28.8" fill="#c3c6c8" stroke="#15171c" stroke-width="1.3"/><path d="M20 21.5Q17 40 20 58.5H25Q28 40 25 21.5Z" fill="#8d9296" stroke="#15171c" stroke-width="1.2"/>'
    b+='<rect x="-19" y="-63.5" width="38" height="3" rx="1.5" fill="#55575c"/><rect x="-15" y="-56" width="30" height="2" rx="1" fill="#55575c"/><rect x="-49" y="-31" width="30" height="2" rx="1" fill="#55575c"/><rect x="-49" y="-25" width="26" height="2" rx="1" fill="#55575c"/>'
    b+='<text x="-34" y="8" font-family="Arial, Helvetica, sans-serif" font-size="5.4" text-anchor="middle" fill="#6a6c71" font-weight="700">SWISS</text>'
    b+=''.join(f'<circle cx="{x}" cy="{y}" r="3.8" fill="{K}" stroke="#15171c" stroke-width="1.1"/>' for x in(-31,31) for y in(-93.5,93.5))
    open(f'{HERE}/123/back.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" stroke-linejoin="round"><g transform="translate(100 140)"><g transform="scale(-1 1)">{m}</g>{b}</g></svg>')
    sheet(123,parts)
