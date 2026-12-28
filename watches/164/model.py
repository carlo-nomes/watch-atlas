# All numbers are in spec.yaml. Here only the bend from 12 to 6, which the builder has no part for: the closed top of the case, the dial and the glass follow the height of the case.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
parts=make(__file__);S=load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'spec.yaml'));zt=lin([(float(a),float(b)) for a,b in S['case']['top']]);h=lambda y:zt(abs(y))
F=kit.Front('164/front.svg');parts=[p for p in parts if p.bias!=400]                                   # without the flat dial
faces=[i for i,e in enumerate(F.kids) if e.get('data-z') not in('band','case') and (e.get('data-part') or '').split('-')[0] not in('band','case','crown')]
parts.append(lay(F,faces,lambda x,y:h(y)+.4,(0,0,38),layer=2,bias=400))
top=[(float(a),float(b)) for a,b in S['case']['middle']['corners']]
parts.append(free(lambda V:path(pd([V.pr(x,y,h(y)) for x,y in top]),'#dad6d2',0),(0,0,38),TURN,bias=200))      # the closed top of the case
def ends(V):                                    # its short straight ends
    return ''.join(path(pd([V.pr(x,v*90.4,h(90.4)) for x in(-42.3,42.3)],False),'none',1.4) for v in(-1,1))
parts.append(free(ends,(0,0,38),TURN,bias=201))
parts.append(free(lambda V:path(pd([V.pr(x,0,z) for x,z in((-44.4,20),(44.4,20),(44.4,h(80)),(61,h(0)),(-61,h(0)),(-44.4,h(80)))]),'#dad6d2',1.4),(0,0,0),('top','bottom'),bias=-15))
def glass(V):                                   # the glass follows the bend and hardly rises above it
    Y=[-79.6+159.2*i/30 for i in range(31)]
    return path(pd([V.pr(0,y,h(y)-.4) for y in Y]+[V.pr(0,y,h(y)+1.9*min(1,(79.6-abs(y))/5)) for y in Y[::-1]]),'#d9e6ec',1.1)
parts.append(free(glass,(0,0,30),('left','right'),bias=-90))
if __name__=='__main__':finish(__file__,parts)
