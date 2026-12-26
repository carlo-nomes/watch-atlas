# Patek Philippe 1518. Case radius 74 units = 17.5 mm, so 1 mm = 4.23 units. Thickness about 12.5 mm = 53 units, measured on a side photo.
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
M,ML,MD,L,EDGE,LINING='#e3b594','#f3d3ba','#b98464','#6a2f27','#4a1f19','#a5623c'
F=Front('028/front.svg')
R=74
parts=[
 body(circle(R),sm([(-20,0),(-10,1),(-6,3.5),(-4.5,7),(-4,10)]),ML,bottom=ML,lines=(7,)),        # rounded snap-on back
 body(circle(R),[(-.6,10),(-.5,27)],M),                                                # brushed case side
 body(circle(R),[(0,27),(0,30),(-1.2,34),(-1.6,38),(-3,41),(-5.5,43)],ML,cap=ML,layer=1),     # polished hollow rim
 body(circle(68.5),sm([(0,43),(-1,46),(-4.5,49.5),(-14,52),(-32,53)]),'#dfe9ec',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,(13,104),43),
 rod(90,70,78,6,14.5,MD,MD),rod(90,76.5,90.5,14.5,14.5,M,ML,ridges=30,cap_ring=.84),
]
for a in(61,119):parts+=[block(a,69,78,10,12,19,MD,MD),block(a,77,84.5,15.5,11,20,M,ML)]    # flat block pushers
W=[(26,68.2),(32,66.8),(44,63.4),(56,58.5),(64,54.5),(74,52),(90,50.8)]
def out(d):
    for (a,p),(b,q) in zip(W,W[1:]):
        if d<=b:return p if d<a else p+(q-p)*(d-a)/(b-a)
    return 48
top=[(26,27)]+smooth([(40,27),(56,27.6),(68,27),(78,24),(85,19.5),(89.5,13)],3);low=smooth([(90,9),(87.5,5),(83,4.5),(77,8.4),(70,11),(58,11),(44,10)],3)+[(26,10)]
parts+=lugs(top+low,41,out,ML,M,MD,crease=(0,len(top)-1,len(top)+3))
for h in(-1,1):
    for v in(-1,1):parts.append(rod(h*90,48,52.2,1.7,11.5,'#5a3a28','#5a3a28',at_xy=(0,v*84.5),views=('left','right','turned30','turned50')))  # lug holes
curve=smooth([(79,9),(79.5,12.2),(81.2,14.4),(84.5,15.2),(90,14),(100,9),(112,.6),(124,-9.6),(140,-26)])
parts+=band(F,[0,1],40,curve,lambda d:40-3*max(0,d-80)/60,8.5,L,EDGE,LINING).parts()
if __name__=='__main__':
    # sheet.png only: cairosvg keeps the last round line end, which closes fine dashed scales; start each element with a straight end
    import cairocffi;from cairosvg.surface import Surface as _S;_d=_S.draw
    def draw(self,node):self.context.set_line_cap(cairocffi.LINE_CAP_BUTT);return _d(self,node)
    _S.draw=draw
    sheet(28,parts)
