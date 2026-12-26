# IWC Portugieser Automatic 5001. Case radius 74 units = 21.15 mm, so 1 mm = 3.5 units. Thickness 14 mm = 49 units.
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
M,ML,MD,L,EDGE,LINING='#cfd0d0','#ececeb','#96989a','#4b332c','#38251f','#2b2522'
F=Front('027/front.svg')
R=74
parts=[
 body(circle(R),sm([(-13,0),(-9.5,1),(-6,5),(-4.5,9)]),ML,bottom=ML,lines=(5,)),                 # sloping back with window
 body(circle(R),[(-.8,9),(-.5,29)],M),                                                   # brushed case side
 body(circle(R),[(-.3,29),(0,32),(-1.6,36),(-1.8,39),(-3.4,42.5)],ML,cap=ML,lines=(32,),layer=1), # polished stepped rim
 body(circle(69.5),sm([(0,42.5),(-.6,45),(-4,47),(-16,48.6),(-34,49)]),'#dfe9ec',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,(8,69),42.5),
 rod(90,70,77,4.5,19,MD,MD),rod(90,75.8,87.3,11.2,19,M,ML,ridges=22,cap_ring=.8),
]
W=[(28,67.4),(34,66.2),(44,63.4),(56,59),(64,55),(71,52.3),(77,51.3),(90,50.6)]
def out(d):
    for (a,p),(b,q) in zip(W,W[1:]):
        if d<=b:return p if d<a else p+(q-p)*(d-a)/(b-a)
    return 48
top=[(28,29)]+smooth([(40,29),(52,28),(63,24),(72,17),(80,7.5),(87,-1.5),(90,-6)],3);low=smooth([(88.5,-10),(82,-10),(76,-5.5),(70,1),(62,6),(50,8.6),(40,9)],3)+[(28,9)]
parts+=lugs(top+low,41.2,out,ML,M,MD,crease=(0,len(top)-1,len(top)+3))
curve=smooth([(79.6,-7.4),(80.2,-4.4),(82,-2.4),(85.5,-1.8),(91,-3.2),(101,-8.6),(112,-16.5),(124,-26.5),(140,-42)])
parts+=band(F,[1,2],40,curve,lambda d:40-2*max(0,d-81)/59,9.5,L,EDGE,LINING,dash={'#7a5a4f':(2.2,1.7)}).parts()
if __name__=='__main__':
    # sheet.png only: cairosvg keeps the last round line end, which closes fine dashed scales; start each element with a straight end
    import cairocffi;from cairosvg.surface import Surface as _S;_d=_S.draw
    def draw(self,node):self.context.set_line_cap(cairocffi.LINE_CAP_BUTT);return _d(self,node)
    _S.draw=draw
    sheet(27,parts)
