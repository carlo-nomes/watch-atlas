# Apple Watch Sport 42 mm. Case 134 units wide = 35.9 mm, so 1 mm = 3.73 units. Thickness 10.5 mm = 39 units.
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
M,ML,MD,S,EDGE='#8d9094','#a6a9ad','#74777b','#45494e','#383c40'
F=Front('024/front.svg')
O=F.outline(5,160);G=F.outline(7,160)
parts=[
 body(circle(50.5),sm([(-24,0),(-10,.9),(-2,2.6),(0,4.5)]),'#1c1d22',bottom='#1c1d22',bias=-30),    # domed sensor cover
 body(O,sm([(-14,4.5),(-6,6),(-2,9.5),(0,15),(0,21),(-.8,27),(-3,31),(-5.5,33)]),M,bottom=M,cap=M,bias=1),    # rounded aluminium case
 body(G,sm([(0,33),(-.8,35.5),(-3.5,37.6),(-9,38.8),(-18,39)]),'#0c0d10',cap='#0c0d10',layer=1,bias=1.1),       # glass curving down at the edge
 flat(F,(8,17),39),
 rod(90,60,74,13.5,18,MD,M,ridges=44,cap_ring=.74,at_xy=(0,-36.5)),                       # digital crown
 block(90,62,70.5,33,13,23,M,ML,at_xy=(0,17.5)),                                          # flat side button
]
def ports(V):  # two speaker slots and the microphone, opposite the crown
    o=''
    for z in(13,21):o+=path(pd([V.pr(-67,-43,z),V.pr(-67,-29,z)],False),s=3.2)
    x,y=V.pr(-67,34,17);return o+f'<circle cx="{f(x)}" cy="{f(y)}" r="1.7" fill="{INK}"/>'
parts.append(free(ports,(-67,0,17),('left',),bias=5))
K=smooth([(68,50),(77,49.6),(84,46.8),(91,45.6),(98,45),(112,44),(140,43)])
def half(d):
    for (a,p),(b,q) in zip(K,K[1:]):
        if d<=b:return p if d<=a else p+(q-p)*(d-a)/(b-a)
    return 43
parts+=band(F,[0,1],50,smooth([(70,27.5),(78,27),(84,25),(91,21),(98,15.6),(110,4.5),(124,-10),(140,-28)]),half,11,S,EDGE).parts()
if __name__=='__main__':
    # sheet.png only: cairosvg keeps the last round line end, which closes fine dashed scales; start each element with a straight end
    import cairocffi;from cairosvg.surface import Surface as _S;_d=_S.draw
    def draw(self,node):self.context.set_line_cap(cairocffi.LINE_CAP_BUTT);return _d(self,node)
    _S.draw=draw
    sheet(24,parts)
