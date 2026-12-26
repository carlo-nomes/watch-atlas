# Breguet No. 160, pocket watch. Case radius 75 units = 31.5 mm, so 1 mm = 2.38 units. Thickness is an estimate: about 26 mm = 62 units.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import *
sm=lambda P:smooth(P,3)   # rounded profile
M,ML,MD='#d9a441','#f0cd78','#a87422'
F=Front('030/front.svg')
R=75;Z=31;S=('left','right','top','bottom')
parts=[
 body(circle(68),sm([(-38,0),(-20,1.8),(-7,5),(0,9)]),'#dfe9ec',s=1.2,views=S,bias=-20),             # domed crystal at the back
 body(circle(R),[(-7,9),(-2.5,12.5),(-1,18),(-1,20),(0,21.5),(0,40.5),(-1,42),(-1,44),(-2.5,49.5),(-6,53)],M,cap=M,lines=(20,42)), # smooth gold case
 body(circle(69),sm([(0,53),(-7,57),(-20,60.2),(-38,62)]),'#dfe9ec',s=1.2,layer=1,views=S,bias=20),    # domed crystal at the front
 flat(F,(7,len(F.kids)-1),53),
 rod(0,68,88,8,Z,MD,MD,bias=-1),                                                              # neck
 rod(0,103,108.6,8.5,Z,ML,ML,bias=3),                                            # flat knob above the ball
]
# loop: a round gold wire in the plane of the watch
a=[(0,-122),(20,-122),(27,-110),(23,-99),(20,-91),(12,-88),(0,-88)]
import re as _r
q=max((s for s in F.shapes([0])),key=lambda s:Polygon(s[0]).area)[0];g=Polygon(q).buffer(-3);W=resample(list(g.exterior.coords)[:-1],72)
def bow(V):
    P=[V.pr(x,y,Z) for x,y in W];d=pd(P)
    return path(d,s=8.4)+path(d,s=5,c=M)
def ball(V):
    x,y=V.pr(0,-93.5,Z);return f'<circle cx="{f(x)}" cy="{f(y)}" r="12" fill="{M}" stroke="{INK}" stroke-width="2"/>'
parts+=[free(bow,(0,-93,Z),bias=-.5),free(ball,(0,-93.5,Z),bias=.5)]
if __name__=='__main__':
    # sheet.png only: cairosvg keeps the last round line end, which closes fine dashed scales; start each element with a straight end
    import cairocffi;from cairosvg.surface import Surface as _S;_d=_S.draw
    def draw(self,node):self.context.set_line_cap(cairocffi.LINE_CAP_BUTT);return _d(self,node)
    _S.draw=draw
    sheet(30,parts)
