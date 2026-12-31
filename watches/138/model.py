# Numbers are in spec.yaml. Here only what the builder has no part for: the figure-eight case in its layers, the posts in its wall, the four lugs and the opening through which you look down on the dials.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
from math import asin,degrees,sqrt
import zlib
made=make(__file__);S=load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'spec.yaml'));K=S['colours'];C=27.3
def fig(r,notch,n=24,m=14):                                                      # two circles that bend to a sharp V in the middle
    g=lambda x:notch+(r-notch)*(1-(1-x/C)**2.4)
    q=[(C*(i/m)**1.3,-g(C*(i/m)**1.3)) for i in range(m)]+[(C+r*sin(pi*i/n),-r*cos(pi*i/n)) for i in range(n+1)]
    q+=[(x,-y) for x,y in q[:m][::-1]];return q+[(-x,y) for x,y in q[-2:0:-1]]
dial=next(p for p in made if p.bias==400);parts=[p for p in made if p.at!=(0,0,21.5) and p.bias not in(-22,400)]
parts+=[solid([(fig(36.6,33.4),0),(fig(38,34),1.6),(fig(41.4,35.4),5),(fig(43,36.6),11),(fig(43.2,36.8),23.4)],K['light'],None,1.6,at=(0,0,11),bias=-14),
 solid([(fig(45,38.8),22.6),(fig(45,38.8),25)],K['mid'],None,1.4,at=(0,0,24),bias=2),
 solid([(fig(45.7,39.4),25),(fig(45.7,39.4),31),(fig(44.8,38.6),32)],K['light'],K['case'],1.6,at=(0,0,28),bias=6)]
for x,y in((59.4,-26.6),(59.4,26.6),(-59.4,-26.6),(-59.4,26.6),(15.6,-40),(15.6,40),(-15.6,-40),(-15.6,40)):       # posts in the wall
    c=lambda r:[(x+a,y+b) for a,b in circle(r,20)]
    parts.append(solid([(c(2.4),7),(c(2.4),22.6)],K['bright'],K['bright'],1,at=(x*.2,y*.2,15),bias=-6,bottom=K['bright']))
LUG=[(36,20),(44,19.6),(49,17.4),(53,15),(54.6,11),(54,7.4),(51.4,5.6),(48,6.4),(45,9.6),(40,11),(36,11)]
for h in(-1,1):
    for v in(-1,1):
        q=prism([(v*a,b) for a,b in LUG],h*27.4,h*37.6,K['light'],K['case'],K['mid'],1.4,at=(h*10,v*50,12),bias=-4)
        def eye(V,h=h,v=v):                                                      # round eye with a six-sided screw
            if h*V.v[0]<=.01:return ''
            r=lambda q,n,c,w:path(pd([V.pr(h*38,v*50.6+q*cos(2*pi*i/n),10.4+q*sin(2*pi*i/n)) for i in range(n)]),c,w)
            return r(3.6,20,K['bright'],1)+r(1.7,6,K['dark'],.7)
        q.extra=eye;parts.append(q)
H1,H2=fig(38.2,31.2),fig(36.4,28.8)
def look(V,draw=dial.extra):                                                     # the frame stands above the dials and cuts them off
    hole=pd([V.pr(x,y,32) for x,y in H1]);k='o'+format(zlib.crc32(hole.encode()),'x')
    return f'<clipPath id="{k}"><path d="{hole}"/></clipPath>'+path(hole,K['wall'],0)+f'<g clip-path="url(#{k})">{draw(V)}</g>'+path(hole,s=1.1)
dial.extra=look;parts.append(dial)
if __name__=='__main__':finish(__file__,parts)
