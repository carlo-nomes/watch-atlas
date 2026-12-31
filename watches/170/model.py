# All numbers are in spec.yaml. Here only the bend from 12 to 6, which the builder has no part for: the closed top of the case, the dial and the glass follow the height of the case.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
parts=make(__file__);S=load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'spec.yaml'));zt=lin([(float(a),float(b)) for a,b in S['case']['top']]);h=lambda y:zt(abs(y))
F=kit.Front('170/front.svg');parts=[p for p in parts if p.bias!=400]                                   # without the flat dial
faces=[i for i,e in enumerate(F.kids) if e.get('data-z') not in('band','case') and (e.get('data-part') or '').split('-')[0] not in('band','case','crown')]
parts.append(lay(F,faces,lambda x,y:h(y)+.4,(0,0,29),layer=2,bias=400))
top=[(float(a),float(b)) for a,b in S['case']['middle']['corners']]
parts.append(free(lambda V:path(pd([V.pr(x,y,h(y)) for x,y in top]),'#dfb868',0),(0,0,29),TURN,bias=200))      # the closed top of the case
R=81.5;low=-16.4
def ends(V):                                    # seen from 12 and 6: the cross bar between the lugs, with the bent top behind it
    return path(pd([V.pr(x,0,z) for x,z in((-30.3,low),(30.3,low),(30.3,h(R)),(41.5,h(0)),(-41.5,h(0)),(-30.3,h(R)))]),'#dfb868',1.4)+path(pd([V.pr(x,0,h(R)) for x in(-30.3,30.3)],False),'none',1)
parts.append(free(ends,(0,0,0),('top','bottom'),bias=-15))
def glass(V):                                   # the glass follows the bend and stands a little above the gold
    Y=[-63+126*i/30 for i in range(31)]
    return path(pd([V.pr(0,y,h(y)-.4) for y in Y]+[V.pr(0,y,h(y)+3.4*min(1,(63.6-abs(y))/2)) for y in Y[::-1]]),'#d9e6ec',1.1)
parts.append(free(glass,(0,0,30),('left','right'),bias=-90))
if __name__=='__main__':finish(__file__,parts)
