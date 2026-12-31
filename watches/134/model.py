# All numbers are in spec.yaml, except the ridges of the ring as seen from the sides and the number plate on the left side.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians
parts=make(__file__)
def ridges(V):
    d=''
    for i in range(112):
        a=radians(360/112*i);x,y=sin(a),-cos(a)
        if dot((x,y,0),V.v)>.1:d+=pd([V.pr(73*x,73*y,23.6),V.pr(73*x,73*y,31.4)],False)
    return path(d,s=1,c='#4c4e4f')
parts.append(free(ridges,(0,0,300),('left','right','top','bottom'),bias=40))
t_=free(ridges,(0,0,28),TURN,bias=200);t_.layer=1;parts.append(t_)
def plate(V):
    X=lambda y,z:V.pr(-69,y,z);o=[]
    for y,z in((-29,8),(-27.6,7),(27.6,7),(29,8),(29,15.4),(27.6,16.6),(-27.6,16.6),(-29,15.4)):o.append(X(y,z))
    s=path(pd(o),'#d9dad9',1)
    for y in(-24.4,24.4):
        s+=path(pd([X(y+1.9*sin(radians(t)),11.8+1.9*cos(radians(t))) for t in range(0,360,24)]),'#7c7873',.8)+path(pd([X(y-1.2,10.6),X(y+1.2,13)],False),s=.8)
    x,y=X(0,11.8)
    return s+f'<text transform="translate({x:.1f} {y:.1f}) rotate(90)" x="0" y="2" font-family="Georgia,serif" font-style="italic" font-size="6.6" textLength="33" lengthAdjust="spacingAndGlyphs" text-anchor="middle" fill="#1d2738">No 4479</text>'
parts.append(free(plate,(-69,0,300),('left',),bias=50))
if __name__=='__main__':finish(__file__,parts)
