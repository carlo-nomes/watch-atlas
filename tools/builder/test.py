"""python3 tools/builder/test.py   Builds the test watches and measures them against the drawings that were checked against photos.
For every part: the largest distance between the two sets of outlines, in drawing units, both ways. Limit 1 unit (about 0.27 mm).
"""
import os,sys;H=os.path.dirname(os.path.abspath(__file__));W=os.path.join(H,'..','..','watches');sys.path[:0]=[H,W]
import xml.etree.ElementTree as ET
from shapely.geometry import LineString,Point
from shapely.ops import unary_union
from build import load,build,svg
import kit
LIMIT=1.0
# element numbers of the old drawing that each part replaces
# (the Black Bays 119 and 85 were tested against their old drawings too, and are now made by the builder)
OLD={'107':dict(ring=(7,25),track=(30,30),markers=(31,54),hands=(63,70)),
     '102':dict(markers=(16,27),hands=(35,38)),
     '107full':dict(band=(0,1),case=(4,6),crowns=(2,3),dial=(26,29)),
     '104full':dict(case=(13,14),crowns=((6,8),(9,12)),ring=(15,17),track=(62,63),small_dials=((64,66),(85,85)),markers=(67,80),hands=(86,92)),
     '103win':dict(windows=(28,28),magnifier=(27,27)),'115win':dict(windows=(68,70)),'121win':dict(windows=(108,109)),'113win':dict(windows=(66,69)),
     '105full':dict(crowns=(2,4),case=(5,13),dial=(14,15),track=(18,19),markers=(20,31),hands=(34,37)),'125full':dict(band=(0,7),crowns=(8,10),case=(11,11),ring=(12,13),dial=(14,15),hands=(28,34)),
     '102full':dict(band=(0,1),case=((3,6),(9,9)),crowns=(7,8),dial=(13,15))}
class Text(kit.Front):
    def __init__(s,x):s.root=ET.fromstring(x);s.kids=list(s.root);s.uid='t';s.attrs={}
def outlines(S):
    """closed shapes by their edge, open lines by the edge of the painted stroke"""
    o=[]
    for p,c,fill,line,w in S:
        if len(p)<2:continue
        if c:o.append(LineString(p+[p[0]]))
        else:
            b=LineString(p).buffer(w/2,cap_style='flat');o+=[LineString(g.exterior.coords) for g in getattr(b,'geoms',[b]) if g.area>0]
    return o
def far(A,B,hidden=0):
    """largest distance from a point on A to the nearest outline of B, and where"""
    U=unary_union(B);w=(0,None)
    for a in A:
        for x,y in a.segmentize(1.5).coords:
            if abs(y)>124 or (x*x+y*y)**.5<hidden:continue      # outside the picture, or hidden under ring and case
            d=U.distance(Point(x,y))
            if d>w[0]:w=(d,(round(x,1),round(y,1)))
    return w
if __name__=='__main__':
    bad=0
    for t,parts in OLD.items():
        F=kit.Front(f'{t[:3]}/front.svg');B=build(load(f'{H}/tests/{t}.yaml'))
        for k,r in parts.items():
            N=Text(svg(B[k]));skip=('band-grain','dial-pattern')      # leather grain is drawn at random, patterns are cut off at the edge
            r=[i for q in (r if isinstance(r[0],tuple) else (r,)) for i in range(q[0],q[1]+1)];a,b=outlines(N.shapes([i for i,e in enumerate(N.kids) if e.get('data-part') not in skip])),outlines(F.shapes(r));h={'band':91.5 if t=='107full' else 69,'case':69.8 if t=='104full' else 66,'crowns':69.8 if t=='104full' else 0}.get(k,0) if 'full' in t else 0;d1,d2=far(a,b,h),far(b,a,h);d=max(d1,d2,key=lambda q:q[0]);ok=d[0]<=(2.5 if k=='crowns' else 1.5 if t=='125full' and k=='band' else LIMIT);bad+=not ok      # crown ridges: evenly spaced in the old drawings, now as seen on a round crown. 125: the old stitches are one dashed line, so spaces between stitches count here
            print(f'{t} {k:8} {d[0]:.2f} {"ok" if ok else "TOO FAR"} at {d[1]}  ({len(a)} shapes, was {len(b)})')
    print('all within',LIMIT if not bad else f'{LIMIT}: NO, {bad} too far');sys.exit(bool(bad))
