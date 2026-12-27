# All numbers are in spec.yaml, except the curved plate behind the crown at 4: the builder only has straight blocks.
import sys,os;HERE_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE_,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians
parts=make(__file__)
# front photo 49349: the plate follows the ring from 101 to 128 degrees, its outside at 78.4 units; height from photo 49349proR
A0,A1,R0,R1,Z0,Z1=101.5,128,66,78.4,10.8,26.6
def pt(r,a,z):return (r*sin(radians(a)),-r*cos(radians(a)),z)
def out(q,n):return q if dot(normal(q),n)>0 else q[::-1]
S_=[A0+(A1-A0)*i/10 for i in range(11)]
wall=[out([pt(R1,a,Z0),pt(R1,b,Z0),pt(R1,b,Z1),pt(R1,a,Z1)],pt(1,(a+b)/2,0)) for a,b in zip(S_,S_[1:])]
flat_=lambda z,n:[out([pt(R0,a,z),pt(R1,a,z),pt(R1,b,z),pt(R0,b,z)],n) for a,b in zip(S_,S_[1:])]
end=lambda a,n:[out([pt(R0,a,Z0),pt(R1,a,Z0),pt(R1,a,Z1),pt(R0,a,Z1)],n)]
C_='#8b8785'
parts.append(Part([(wall,C_,1.4),(flat_(Z1,(0,0,1)),C_,1.4),(flat_(Z0,(0,0,-1)),C_,1.4),(end(A0,pt(1,A0-90,0)),C_,1.4),(end(A1,pt(1,A1+90,0)),C_,1.4)],pt(72,114.7,18.7)))
if __name__=='__main__':finish(__file__,parts)
