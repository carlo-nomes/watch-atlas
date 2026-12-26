# Panerai Luminor Submersible PAM 24. Case 140 units wide = 44 mm, so 1 mm = 3.18 units. Thickness 15.5 mm = 49 units.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import *
sm=lambda P:smooth(P,3)   # rounded profile
def band(F,ids,hw,*a,dash=None,**k):
    """Band with only the strap pattern of the front group: lugs in the same group and the plain strap outline are left out. dash = {colour: (length, gap)} for stitches"""
    B=Band(*a,**k);B.sh=[]
    for q in F.shapes(ids):
        if max(abs(x) for x,_ in q[0])>hw+.6 or (q[2] and q[4]>=1.9):continue
        if dash and q[3] in dash:
            L=LineString(q[0]);on,off=dash[q[3]];t=0
            while t<L.length:
                e=min(t+on,L.length);B.sh.append(([L.interpolate(t+(e-t)*i/3).coords[0] for i in range(4)],False,None,q[3],q[4]));t+=on+off
        else:B.sh.append(q)
    return B
M,ML,MD,L,EDGE,LINING='#c2c4c7','#e2e4e6','#8f9296','#8d4a2c','#6a3520','#d2b08c'
F=Front('026/front.svg')
O=F.outline(10,144);GU=resample(list(max(getattr(g:=Polygon(F.outline(2,200)).difference(Polygon(O).buffer(-.6)),'geoms',[g]),key=lambda q:q.area).exterior.coords)[:-1],144)   # half-moon guard, cut where it meets the case
gx=lambda y:max(x+(u-x)*(y-q)/(w-q) for (x,q),(u,w) in zip(GU,GU[1:]+GU[:1]) if min(q,w)<=y<=max(q,w) and abs(q-w)>1e-6)   # outer edge of the guard at this height
deca=[(64*sin(radians(15+30*i)),-64*cos(radians(15+30*i))) for i in range(12)]
parts=[
 loft([(x*.97,y*.97) for x,y in deca],0,deca,3,M,bottom=M),loft(deca,3,deca,8,M),              # twelve-sided screwed back
 body(O,[(-1.5,8),(0,10),(0,27),(-2,30)],M,cap=M),                                        # cushion case
 body(circle(68),[(0,30),(0,37)],MD,knurl=130,layer=1),                                  # milled edge of the ring
 body(circle(68),[(-1,37),(-2,41),(-3.5,43)],M,cap=M,layer=1,at=(0,0,41)),                   # turning ring
 body(circle(50),[(0,43),(-2,45),(-6,46)],'#dfe9ec',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,(16,42),43),flat(F,(43,66),43),
 body(GU,[(0,7),(0,28)],M,cap=M,at=(82,0,18)),                                         # half-moon crown guard
 flat(F,(4,9),28),
]
parts[-1].layer=0;parts[-1].at=(84,0,29)
for i in range(12):                                                                       # studs on the ring
    r=3.9 if i%3==0 else 2.4;parts.append(body(circle(r,24,58.5*sin(radians(30*i)),-58.5*cos(radians(30*i))),[(0,43),(0,45.4 if i%3 else 45)],ML,cap=ML,s=1.1,layer=1,views=('left','right','top','bottom'),at=(58.5*sin(radians(30*i)),-58.5*cos(radians(30*i)),44),bias=6))
def lever(V):
    if V.v[0]<.01:return ''
    ys=[-37+i*2 for i in range(23)];up=[V.pr(gx(y)+.6,y,21) for y in ys];dn=[V.pr(gx(y)+.6,y,12.5) for y in ys]
    s=path(pd(up+dn[::-1]),ML,1.3)
    q=[(29.5+3.6*sin(2*pi*i/24),16.5+3.6*cos(2*pi*i/24)) for i in range(24)]
    return s+path(pd([V.pr(gx(y)+.2,y,z) for y,z in q]),'#3a3c40',1.1)
parts.append(free(lever,(96,0,18),('right','turned30','turned50')))
top=[(50,28),(66,26.5),(74,21.5),(82,13),(87.5,5)];low=[(89,1),(88,-4),(84,-6.5),(79,-5),(72,.5),(64,7),(50,9)]
parts+=lugs(top+low,38.5,51,ML,M,MD,crease=(0,4,8))
for h in(-1,1):
    for v in(-1,1):parts.append(rod(h*90,49,51.5,2.2,-.6,MD,MD,at_xy=(0,v*83.5),views=('left','right','turned30','turned50')))  # strap screws
curve=smooth([(71.5,-3),(72,2),(74.5,5.6),(80,7.4),(86,6.6),(93,3.4),(103,-3),(113,-11),(124,-21),(140,-38)])
parts+=band(F,[0,1],38,curve,lambda d:38-2*max(0,d-82)/58,11.5,L,EDGE,LINING,dash={'#d3b07c':(4,2.6)}).parts()
if __name__=='__main__':
    # sheet.png only: cairosvg keeps the last round line end, which closes fine dashed scales; start each element with a straight end
    import cairocffi;from cairosvg.surface import Surface as _S;_d=_S.draw
    def draw(self,node):self.context.set_line_cap(cairocffi.LINE_CAP_BUTT);return _d(self,node)
    _S.draw=draw
    sheet(26,parts)
