# All numbers are in spec.yaml, except the polished rim round the glass, the pins in the lugs and the fine grooves of the back in the side views.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians
parts=make(__file__)
parts.append(body(circle(59.7),[(0,22.6),(0,23.6),(-.8,24.4)],'#e8e7e6',s=1.1,layer=1,views=SIDES,bias=4))
def pins_(V):
    h=1 if V.v[0]>.01 else -1;o=''
    for v in(-1,1):
        P=[V.pr(h*42.5,v*74.2+1.3*cos(radians(30*i)),6.4+1.3*sin(radians(30*i))) for i in range(12)];o+=path(pd(P),'#3a3a3c',.7)
    return o
parts.append(free(pins_,(0,0,300),('left','right')+TURN,bias=60))
def grooves_(V):
    d=''
    for i in range(100):
        a=radians(360*i/100);x,y=64.6*sin(a),-64.6*cos(a)
        if dot((x,y,0),V.v)>12:d+=pd([V.pr(x,y,.8),V.pr(x,y,3.2)],False)
    return path(d,s=.6)
parts.append(free(grooves_,(0,0,1),('left','right'),bias=-20))
if __name__=='__main__':finish(__file__,parts)
