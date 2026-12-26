# Casio G-Shock DW-5600E. Case 151 units = 42.8 mm, so 1 mm = 3.5 units. 13.4 mm = 47 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'001'))
from parts import *
F=Front('007/front.svg');K,KL,KD,BR='#33343a','#48494f','#26272b','#a98f6c'
O=pts(F,8);O=[p for i,p in enumerate(O) if i==0 or hypot(p[0]-O[i-1][0],p[1]-O[i-1][1])>.3]
O=[(-41,-65),(41,-65),(69,-38),(71,0),(69,38),(41,65),(-41,65),(-69,38),(-71,0),(-69,-38)]
U=unary_union([Polygon(pts(F,6)).buffer(0),Polygon(pts(F,7)).buffer(0),Polygon(O)]).buffer(.01).simplify(.05);U=clockwise(list(U.exterior.coords)[:-1])
def feet(V):  # vertical edges of the bumper blocks and the four bumper screws
    o='';g=Polygon(U).exterior;m=len(U)
    for i,(x,y) in enumerate(U):
        a,b=U[i-1],U[(i+1)%m];d1=(x-a[0],y-a[1]);d2=(b[0]-x,b[1]-y);t=d1[0]*d2[1]-d1[1]*d2[0]
        if abs(x)<58 or abs(t)<.25*hypot(*d1)*hypot(*d2):continue
        nn=(d1[1]/hypot(*d1)+d2[1]/hypot(*d2),-d1[0]/hypot(*d1)-d2[0]/hypot(*d2));l=hypot(*nn) or 1;h=1 if nn[0]*x+nn[1]*y>0 else -1
        d=(h*nn[0]/l,h*nn[1]/l,0)
        if dot(d,V.v)>.35:o+=path(pd([V.pr(x,y,8),V.pr(x,y,29)],False),s=.9)
    for h in(-1,1):
        for v in(-1,1):o+=spot((h*61.5,v*53.5,17),3,h,V,30,SL)+(spot((h*61.5,v*53.5,17),2.2,h,V,120,'none',.1) if V.v[0]*h>.05 else '')
    return o
n=len(F.kids)
ins=lambda P,d:[(x-d*(1 if x>0 else -1)*(abs(x)>50),y-d*(1 if y>0 else -1)*(abs(y)>50)) for x,y in P]
pl=lambda v,q:[(-40+q,v*(63.5-q)),(40-q,v*(63.5-q)),(36-q,v*(48+q)),(-36+q,v*(48+q))]
parts=[body(circle(53),[(-4,0),(0,1.2),(0,8)],SL,bottom=SL,bias=-25),
 solid([(U,7),(U,28),(ins(U,1),30)],KD,KD,1.7,extra=feet,at=(0,0,14),bias=3),
 solid([(O,30),(O,42),([(x*.985,y*.985) for x,y in O],45)],K,K,1.7,layer=1,at=(0,0,10),extra=lambda V:lines([((x,y,30),(x*.985,y*.985,45),(x/hypot(x,y),y/hypot(x,y),0)) for x,y in O],V,.9)),
 flat(F,(8,n-1),45)]
for v in(-1,1):parts.append(solid([(pl(v,0),45),(pl(v,1.2),47.3)],KL,K,1.1,layer=1,at=(0,v*20,30),views=SIDES))
for h,a in((1,90),(-1,270)):
    for y in(-26,26):parts.append(rod(a,68,75.5,5.5,18,BR,'#c9b08c',at_xy=(0,y),bias=4))
curve=smooth([(50,29),(64,28),(76,25),(86,20.5),(98,12.5),(110,1.5),(119,-8.5),(127,-18.5)])
half=plin([(46,43),(74,47.5),(86,44),(86.1,41),(99,39.5),(99.1,39),(111,37),(111.1,37),(123,35.5),(144,33)])
b=Bracelet(curve,half,13,K,KD,None,F,[0,1],joints=(86,99,111,123))
S=[]
for p,c,fl,st,w in b.sh:      # small round screws and studs keep a round shape
    X=[q[0] for q in p];Y=[q[1] for q in p];r=(max(X)-min(X))/2
    S.append((circle(r,18,(max(X)+min(X))/2,(max(Y)+min(Y))/2) if c and r<5 else p,c,fl,st,w))
b.sh=S;parts+=b.parts()
if __name__=='__main__':
    a=P('M55 77L44 84L41 82L35 90L36.5 94L31 97L28.5 104L30 107.5V122L26.5 125L24.5 140L26.5 155L30 158V172.5L28.5 176L31 183L36.5 186L35 190L41 198L44 196L55 203H145L156 196L159 198L165 190L163.5 186L169 183L171.5 176L170 172.5V158L173.5 155L175.5 140L173.5 125L170 122V107.5L171.5 104L169 97L163.5 94L165 90L159 82L156 84L145 77Z',KD,1.8)
    a+=P('M61 81H139L163 105V175L139 199H61L37 175V105Z',K,1.2)
    for x in(-1,1):
        for y in(-1,1):a+=f'<g transform="translate(100 140) rotate({(45 if x*y<0 else 135)+(180 if y>0 else 0)+(0 if x*y<0 else 180)})"><path d="M-8 -48V-61Q-8 -65.5 0 -65.5Q8 -65.5 8 -61V-48Z" fill="{SL}" stroke="{INK}" stroke-width="1.3"/></g>'
    a+=C(54,SL,1.6)+C(50.5,'none',.8)
    for x in(-1,1):
        for y in(-1,1):a+=C(3.7,SD,1,x=100+x*42.2,y=140+y*42.2)+P(f'M{f(100+x*42.2-2.2)} {f(140+y*42.2)}h4.4m-2.2 -2.2v4.4','none',1.2)
    a+=arcbar(43.5,-52,-8,3,SD)+arcbar(43.5,2,26,3,SD)+arcbar(43.5,36,84,3,SD)+arcbar(43.5,96,168,3,SD)+arcbar(43.5,262,192,3,SD)+arcbar(43.5,272,298,3,SD)  # ring of lettering right round the rim
    a+=arcbar(34.5,228,132,2.6,SD)+P('M76 140L82 129H118L124 140L118 151H82Z','none',1.4,SD)+P('M87 136H113M87 144H113','none',2.8,SD,'stroke-linecap="round"')  # second line at the bottom, six-sided badge with two words
    back(7,'0-5',a);sheet(7,parts)
