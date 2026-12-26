# Heuer Carrera 2447. Case radius 74 units = 18 mm, so 1 mm = 4.11 units. Thickness 12.4 mm = 51 units.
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
M,ML,MD,DARK,EDGE,LINING='#cfd0d1','#eceded','#96999c','#1c1c1e','#121214','#ddd0c4'
F=Front('022/front.svg')
R=74
parts=[
 body(circle(R),[(-13,0),(-9.5,1.2),(-9,3),(-5,4),(-4.5,8)],M,bottom=M,lines=(3,)),   # screwed caseback
 body(circle(R),[(-.8,8),(-.5,29)],M),                                              # plain case side
 body(circle(R),[(0,29),(0,33),(-2.5,35),(-3.5,37)],ML,cap=ML,lines=(33,),layer=1),  # polished rim
 body(circle(67.5),sm([(0,37),(-.5,40),(-4,45),(-14,49),(-30,51)]),'#dfe9ec',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5), # high domed glass
 flat(F,(17,72),37),
 rod(90,71,75,5,17,MD,MD),rod(90,74.5,86,13,17,M,ML,ridges=30,cap_ring=.86),
]
for a in (61,119):parts+=[rod(a,69,79,4.6,17,MD,MD),rod(a,78.5,90.5,6.9,17,ML,M)]   # round pushers at 2 and 4
top=[(33,29),(56,27.5),(66,24),(76,17),(87,7)];low=[(88,3),(85,-4.5),(78,-2.5),(66,2.5),(54,7),(33,9)]
parts+=lugs(top+low,36.5,lambda d:67.2-16.2*(d-30)/58,ML,M,MD,crease=(0,4,6))
curve=smooth([(80.6,-1),(81.1,1.8),(82.7,3.8),(86,4.6),(91,3.4),(100,-1.4),(112,-10),(124,-20.5),(140,-36)])
parts+=band(F,[0,1],35.5,curve,lambda d:35.5-1.5*(d-82)/58,8.5,DARK,EDGE,LINING).parts()
if __name__=='__main__':
    # sheet.png only: cairosvg keeps the last round line end, which closes fine dashed scales; start each element with a straight end
    import cairocffi;from cairosvg.surface import Surface as _S;_d=_S.draw
    def draw(self,node):self.context.set_line_cap(cairocffi.LINE_CAP_BUTT);return _d(self,node)
    _S.draw=draw
    sheet(22,parts)
