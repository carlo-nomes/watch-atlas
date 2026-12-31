# All numbers are in spec.yaml, except the ridges on both gold bands and the lug screws as seen from the sides.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians
parts=make(__file__)
def ridges(r,lo,hi):
    def draw(V):
        d=''
        for i in range(86):
            a=radians(360/86*i);x,y=sin(a),-cos(a)
            if dot((x,y,0),V.v)>.12:d+=pd([V.pr(r*x,r*y,lo),V.pr(r*x,r*y,hi)],False)
        return path(d,s=.8,c='#6d4d1a')
    return draw
for r,lo,hi,at in((72.8,23,28.4,27),(72.3,3.6,9,5)):
    parts.append(free(ridges(r,lo,hi),(0,0,300),('left','right','top','bottom'),bias=40))
    t_=free(ridges(r,lo,hi),(0,0,at),TURN,bias=200 if at>20 else 0);t_.layer=1 if at>20 else 0;parts.append(t_)
def screw_(sx,sy):
    def draw(V):
        if sx*V.v[0]<=.05:return ''
        c=lambda x:[V.pr(sx*x,sy*77.8+4.6*sin(radians(t)),5.4+4.6*cos(radians(t))) for t in range(0,360,20)]
        return path(pd(c(47.4)),'#a87f34',1.2)+path(pd(c(50)),'#eccb7e',1.2)+path(pd([V.pr(sx*50,sy*77.8-2.8,3.2),V.pr(sx*50,sy*77.8+2.8,7.6)],False),s=1)
    return draw
for sx in(-1,1):
    for sy in(-1,1):parts.append(free(screw_(sx,sy),(sx*50,sy*77.8,5.4),('left','right')+tuple(TURN),bias=60))
R=[(73.8,7.6),(75.6,9.6),(78,10.3),(80.8,9.6),(83.2,7.4),(85,4.2)]
def ribs(V):
    d=''
    for i in range(20):
        a=radians(18*i+9);o=(sin(a),cos(a))
        if dot((.12,o[0],o[1]),V.v)>.1:d+=pd([V.pr(x,r*o[0],16+r*o[1]) for x,r in R],False)
    return path(d,s=.8,c='#6d4d1a') if d else ''
parts.append(free(ribs,(78,0,16),bias=60))
if __name__=='__main__':finish(__file__,parts)
