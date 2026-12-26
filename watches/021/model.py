# Pulsar P2. Case 152 units wide = 40.5 mm, so 1 mm = 3.75 units. Thickness about 13.5 mm = 50 units.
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
M,ML,MD='#c3c4c3','#dedfdd','#8f9191'
F=Front('021/front.svg')
O=F.outline(3,144)
parts=[
 body(circle(60),[(0,0),(1.5,1.5),(1.5,6)],ML,bottom=M),                       # round caseback
 body(O,sm([(-9,6),(-4,10),(-.6,16),(0,21),(0,27),(-2,33)]),M,bias=1),                       # lower half of the cushion
 body(O,sm([(-2,33),(-7,38),(-14,42),(-23,45)]),M,cap=M,layer=1,bias=1.1),         # sloping steel front
 body(F.outline(7,144),sm([(0,45),(-.4,46.5),(-6,49),(-18,50.4)]),'#3a0f16',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,(7,8),45),flat(F,(10,15),45.4),
 free(lambda V:f'<g transform="{V.m(42)}">'+F.xml([9])+'</g>',(0,0,60),('turned30','turned50'),bias=30),
 block(90,66,79.5,15,20,29,M,ML,at_xy=(0,4.5)),                                  # command button
]
half=lambda d:50-7.6*(d-62)/78
B=band(F,[0,1],50,smooth([(58,26),(66,25.5),(76,22),(88,15.5),(100,7),(112,-3.5),(124,-16)]),half,12,M,MD)
parts+=B.parts()+joints(B,(79.6,95.6,111.6))
if __name__=='__main__':
    # sheet.png only: cairosvg keeps the last round line end, which closes fine dashed scales; start each element with a straight end
    import cairocffi;from cairosvg.surface import Surface as _S;_d=_S.draw
    def draw(self,node):self.context.set_line_cap(cairocffi.LINE_CAP_BUTT);return _d(self,node)
    _S.draw=draw
    sheet(21,parts)
