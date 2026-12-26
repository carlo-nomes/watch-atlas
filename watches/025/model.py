# Rolex Explorer 1016. Ring radius 71 units = 18 mm, so 1 mm = 3.94 units. Thickness 12.8 mm = 50 units.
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
def joints(B,ds,w=1.2):
    """link joints on the edge of the bracelet"""
    def one(v):
        def fn(V):
            h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0;o=''
            if h:
                for d in ds:
                    dz=(B.z(d+1)-B.z(d-1))/2;l=hypot(1,dz);n=(dz/l,-1/l);x=h*B.half(d)
                    o+=path(pd([V.pr(x,v*d,B.z(d)),V.pr(x,v*(d+n[0]*B.t),B.z(d)+n[1]*B.t)],False),s=w)
            return o
        m=(B.C[0][0]+B.end)/2;return free(fn,(0,v*m,B.z(m)),bias=.01)
    return [one(-1),one(1)]
M,ML,MD='#cccdca','#e6e7e4','#a2a4a2'
F=Front('025/front.svg')
parts=[
 body(circle(63),[(-24,0),(-12,1),(-4,3.6),(-1,6)],ML,bottom=ML),                        # rounded middle of the screwed back
 body(circle(63),[(0,6),(0,9)],M,knurl=100),                                              # fine teeth for the case key
 body(circle(70.5),[(0,9),(0,31)],M,bias=-1),
 body(circle(71),[(0,31),(0,34),(-2,37),(-6,39),(-10.5,39.6)],M,cap=M,layer=1),            # smooth polished ring
 body(circle(60.5),sm([(0,39.6),(-.3,44),(-2.5,47.5),(-10,49.6),(-26,50.2)]),'#dfe9ec',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,(7,38),39.6),
 rod(90,70,77,5,20,MD,MD),rod(90,75.5,86.5,10.8,20,M,ML,ridges=26,cap_ring=.78),
]
SV=('left','right','turned30','turned50')
W=[(0,74),(12,73.2),(29,71.6),(40,68.5),(52,64.2),(85,53.6),(88,51)]
def wid(y):
    y=abs(y)
    for (a,p),(b,q) in zip(W,W[1:]):
        if y<=b:return p+(q-p)*(y-a)/(b-a)
    return 51
SH=[-52,-46,-40,-34,-29,-20,-12,-6,0,6,12,20,29,34,40,46,52]
OC=[(wid(y),y) for y in SH]+[(-wid(y),y) for y in SH[::-1]]
parts.append(loft(OC,10.3,OC,29.8,M,bias=-.5,views=('top','bottom')))                         # widest part of the case
t=[(0,31),(12,31),(29,30.6),(40,30),(52,28.5),(62,26),(72,21.8),(80,17),(85,13),(88,9)];b=[(87,3.5),(83,1.6),(76,2.6),(66,5.2),(52,8.4),(40,9.4),(29,9.8),(12,10),(0,10)]
prof=[(-y,z) for y,z in t[::-1]]+t[1:]+b+[(-y,z) for y,z in b[::-1][1:]]
for h in(-1,1):
    parts.append(prism(prof,h*41,lambda y,h=h:h*wid(y),ML,M,MD,s=1.6,crease=(0,18)))        # case side and lugs in one long curve
    for v in(-1,1):parts.append(rod(h*90,50,54.5,1.8,9,MD,MD,at_xy=(0,v*83),views=SV))                 # lug holes
half=lambda d:41-4*max(0,d-74)/66
B=band(F,[0,1],41.2,smooth([(60,24.5),(70,21),(80,16),(88,11.4),(98,4.6),(110,-5),(124,-17.5),(140,-33)]),half,11,M,MD)
parts+=B.parts()+joints(B,(88,113))
if __name__=='__main__':
    # sheet.png only: cairosvg keeps the last round line end, which closes fine dashed scales; start each element with a straight end
    import cairocffi;from cairosvg.surface import Surface as _S;_d=_S.draw
    def draw(self,node):self.context.set_line_cap(cairocffi.LINE_CAP_BUTT);return _d(self,node)
    _S.draw=draw
    sheet(25,parts)
