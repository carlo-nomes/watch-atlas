# All numbers are in spec.yaml, except the lip around the middle and the flat piece at 9 (date corrector) as seen from the sides.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
parts=make(__file__)
LIP=[(62.43, -50.21), (67.23, -43.12), (73.01, -31.36), (73.01, 31.36), (67.23, 43.12), (62.43, 50.21)]
def lip(sx,y0,y1):
    q=[(sx*x,y) for x,y in LIP if y0<y<y1];x_=lambda y:sx*min(LIP,key=lambda p:abs(p[1]-y))[0]
    q=[(x_(y0),y0)]+q+[(x_(y1),y1)]
    return lambda V:'' if V.v[0]*sx<=.05 else path(pd([V.pr(x,y,25.4) for x,y in q]+[V.pr(x,y,19.4) for x,y in q[::-1]]),'#ecd096',1.1)
for y0,y1 in((-53,-12.6),(13,53)):
    parts.append(free(lip(1,y0,y1),(0,0,290),('right',),bias=15));parts.append(free(lip(1,y0,y1),(66,(y0+y1)/2,22),TURN,bias=12))
for y0,y1 in((-53,.8),(8.8,53)):parts.append(free(lip(-1,y0,y1),(0,0,290),('left',),bias=15))
parts.append(free(lambda V:path(pd([V.pr(-71,1.8,19.8),V.pr(-71,7.8,19.8),V.pr(-71,7.8,25),V.pr(-71,1.8,25)]),'#dcb36a',1.1),(-71,5,300),('left',),bias=20))
if __name__=='__main__':finish(__file__,parts)
