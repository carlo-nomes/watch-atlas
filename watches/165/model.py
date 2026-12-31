# Numbers are in spec.yaml. Here only what the builder has no part for: a gold case whose upper half is clear glass between two sloping caps, and the crown on the back.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
made=make(__file__);F=kit.Front('165/front.svg');parts=[p for p in made if abs(p.at[1])>80]      # from the builder: the strap
z=lambda x,y:44-max(0,abs(x)-45)*.9-max(0,abs(y)-71.5)*.45                                        # the front slopes down to all four edges
zone=lambda i:F.kids[i].get('data-z') or '';part=lambda i:(F.kids[i].get('data-part') or '').split('-')[0]
glass=[i for i,_ in enumerate(F.kids) if zone(i)=='ring']
inner=[i for i,_ in enumerate(F.kids) if i not in glass and zone(i) not in('band','case') and part(i) not in('band','case','crown')]
parts+=[lay(F,glass,z,(0,0,40),layer=2,bias=300),lay(F,inner,lambda x,y:39.,(0,0,40),layer=2,bias=400)]
Q=[(56,71.5),(54.8,80.4),(51.6,84.2),(50,89.8),(44,92.2)]                                            # a corner: sloping cap, step, rounded end
O=Q+[(-x,y) for x,y in Q[::-1]]+[(-x,-y) for x,y in Q]+[(x,-y) for x,y in Q[::-1]]
def out(f):                                     # all faces look away from the middle of the case
    c=[sum(p[k] for p in f)/len(f)-(0,0,22)[k] for k in range(3)];return f if dot(normal(f),c)>0 else f[::-1]
def walls(P,lo,hi):return [out([(*a,lo),(*b,lo),(*b,hi(*b)),(*a,hi(*a))]) for a,b in zip(P,P[1:]+P[:1])]
low=walls(O,8,lambda x,y:15);mid=walls(O,15,lambda x,y:22);up=walls(O,22,z)
side=[w for w in up if max(abs(p[1]) for p in w)<72];caps=[w for w in up if w not in side]
B=[(52,71.5),(-52,71.5),(-52,-71.5),(52,-71.5)]
E=[[(x,y) for x,y in O if s*y>71] for s in(-1,1)]
back=[out([(x,y,3) for x,y in e]) for e in E]+[w for e in E for w in walls(e,3,lambda x,y:8)]
parts.append(Part([(low,'#d1a04a',.9),(mid,'#d1a04a',.9),(side,'#cfd8e0',1.4),(caps,'#dcae55',1),(back,'#dcae55',1.4),(walls(B,2,lambda x,y:8),'#cfd8e0',1.2)],(0,0,22)))
def beam(V):                                    # the bar with the wheels, seen through the glass from the side
    box=lambda y0,y1,a,b,c,w=.8:path(pd([V.pr(0,y,q) for y,q in((y0,a),(y1,a),(y1,b),(y0,b))]),c,w)
    return box(-67,-31,24,26,'#d6a753')+box(25,71,23,27,'#a9a9a4')+box(-8,38,25,28,'#cf9c55')+box(-71,71,29,32.6,'#dcb691')+box(-5,5,32.6,37,'#ecc9a4')+box(-17,42,35,36.6,'#d8b077',.6)
parts.append(free(beam,(0,0,30),('left','right'),bias=90))
def slopes(V):                                  # the sloping glass edge and caps above the side wall
    s=1 if V.name=='right' else -1
    o=path(pd([V.pr(s*56,-71.5,34.1),V.pr(s*56,71.5,34.1),V.pr(s*45,71.5,44),V.pr(s*45,-71.5,44)]),'#e6ebf0',1.2)
    for v in(-1,1):o+=path(pd([V.pr(s*56,v*71.5,z(56,71.5)),V.pr(s*45,v*71.5,44),V.pr(0,v*83.6,z(0,83.6)),V.pr(0,v*92.5,z(0,92.5)),V.pr(s*44,v*92.2,z(44,92.2)),V.pr(s*50,v*89.8,z(50,89.8)),V.pr(s*51.6,v*84.2,z(51.6,84.2)),V.pr(s*54.8,v*80.4,z(54.8,80.4))]),'#dcae55',1.2)
    return o
parts.append(free(slopes,(0,0,40),('left','right'),bias=95))
def ends(V):                                    # seen from 12 and 6: the sloping cap, with the clip that holds the strap in front of it
    s=-1 if V.name=='top' else 1
    q=[(-56,71.5),(-45,71.5),(45,71.5),(56,71.5),(51.6,84.2),(44,92.2),(-44,92.2),(-51.6,84.2)]
    return path(pd([V.pr(x,s*y,z(x,y)) for x,y in q]),'#dcae55',1.3)+path(pd([V.pr(x,s*83.6,z(x,83.6)) for x in(-51.5,-45,45,51.5)],False),'none',1)
parts.append(free(ends,(0,0,40),('top','bottom'),bias=-60))
def crown(V):                                   # the flat crown on the back
    x=(-24,24);end=V.name in('top','bottom');p=[(a,47,q) if end else (0,47+a,q) for a,q in((-24,2),(24,2),(24,-5),(21.4,-7),(-21.4,-7),(-24,-5))]
    return path(pd([V.pr(*c) for c in p]),'#d1a04a',1.4)
parts.append(free(crown,(0,47,-3),('left','right','top','bottom'),bias=-40))
if __name__=='__main__':finish(__file__,parts)
