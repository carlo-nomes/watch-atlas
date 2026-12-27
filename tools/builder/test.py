"""python3 tools/builder/test.py   Builds the test watches and measures them against the drawings that were checked against photos.
For every part: the largest distance between the two sets of outlines, in drawing units, both ways. Limit 1 unit (about 0.27 mm).
Writes tests/out/NNN.svg: the old drawing with these parts replaced."""
import os,sys;H=os.path.dirname(os.path.abspath(__file__));W=os.path.join(H,'..','..','watches');sys.path[:0]=[H,W]
import xml.etree.ElementTree as ET
from shapely.geometry import LineString,Point
from shapely.ops import unary_union
from build import load,build,svg
import kit
LIMIT=1.0
# element numbers of the old drawing that each part replaces
OLD={'119':dict(ring=(11,27),track=(30,32),markers=(33,44),hands=(53,59)),
     '085':dict(ring=(31,38),track=(41,43),markers=(44,55),hands=(64,69)),
     '107':dict(ring=(7,25),track=(30,30),markers=(31,54),hands=(63,70)),
     '102':dict(markers=(16,27),hands=(35,38))}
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
def far(A,B):
    """largest distance from a point on A to the nearest outline of B, and where"""
    U=unary_union(B);w=(0,None)
    for a in A:
        for x,y in a.segmentize(1.5).coords:
            d=U.distance(Point(x,y))
            if d>w[0]:w=(d,(round(x,1),round(y,1)))
    return w
if __name__=='__main__':
    bad=0;os.makedirs(H+'/tests/out',exist_ok=True)
    for t,parts in OLD.items():
        F=kit.Front(f'{t}/front.svg');B=build(load(f'{H}/tests/{t}.yaml'));out=[];new={}
        assert set(B)==set(parts),t
        for k,r in parts.items():
            N=Text(svg(B[k]));a,b=outlines(N.shapes((0,len(N.kids)-1))),outlines(F.shapes(r));d1,d2=far(a,b),far(b,a);d=max(d1,d2,key=lambda q:q[0]);ok=d[0]<=LIMIT;bad+=not ok
            print(f'{t} {k:8} {d[0]:.2f} {"ok" if ok else "TOO FAR"} at {d[1]}  ({len(a)} shapes, was {len(b)})')
        raw=open(f'{W}/{t}/front.svg').read();head=raw[:raw.index('>')+1];done=set()
        import re
        for i,e in enumerate(F.kids):
            k=next((k for k,(a,b) in parts.items() if a<=i<=b),None)
            if k is None:out.append(re.sub(r' xmlns(:\w+)?="[^"]*"','',ET.tostring(e,encoding='unicode')))
            elif k not in done:done.add(k);out+=[f'<g data-part="{n}">{s}</g>' for n,s in B[k]]
        open(f'{H}/tests/out/{t}.svg','w').write(head+''.join(out)+'</svg>')
    print('all within',LIMIT if not bad else f'{LIMIT}: NO, {bad} too far');sys.exit(bool(bad))
