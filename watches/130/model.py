# All numbers are in spec.yaml, except the rope pattern and the dots of the crown as seen from the sides.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians
parts=make(__file__)
def rope(V):
    d=''
    for i in range(34):
        a,b=radians(360/34*i),radians(360/34*i+28);o=(sin(a),cos(a))
        if dot((.1,o[0],o[1]),V.v)>.1:d+=pd([V.pr(74.4,11.4*sin(a),13.4+11.4*cos(a)),V.pr(78.4,11.4*sin(b),13.4+11.4*cos(b))],False)
    if V.v[0]>.3:                                                       # three dots on the end
        for t in(90,210,330):x,y=V.pr(80.4,4.6*sin(radians(t)),13.4+4.6*cos(radians(t)));d+=f'M{x-.3:.1f} {y:.1f}h.6'
    return path(d,s=.7,c='#7d5f4d') if d else ''
parts.append(free(rope,(76,0,13.4),bias=60))
if __name__=='__main__':finish(__file__,parts)
