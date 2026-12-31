# All numbers are in spec.yaml, except the heights of the four hollow arms, which the builder has no part for.
import sys,os,re;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from shapely.geometry import Polygon as Pg
from shapely.ops import unary_union
# right arms from above: outline and the two slots. The left arms are their mirror image.
OUT=[[43.76, -91.87], [43.34, -91.84], [42.87, -91.56], [42.67, -91.24], [42.6, -90.83], [42.6, -62.02], [42.49, -54.89], [42.55, -54.5], [42.88, -54.04], [46.2, -51.25], [49.65, -47.9], [52.84, -44.38], [55.8, -40.59], [58.54, -36.53], [60.94, -32.36], [63.02, -28.09], [64.85, -23.57], [66.32, -19.05], [67.48, -14.38], [68.33, -9.56], [68.83, -4.78], [69.0, 0.04], [68.83, 4.84], [68.33, 9.56], [67.48, 14.38], [66.32, 19.05], [64.85, 23.57], [63.02, 28.09], [60.94, 32.36], [58.54, 36.53], [55.8, 40.59], [52.84, 44.38], [49.65, 47.9], [46.2, 51.25], [42.88, 54.04], [42.55, 54.5], [42.49, 54.89], [42.6, 62.0], [42.6, 90.83], [42.67, 91.24], [42.87, 91.56], [43.17, 91.78], [43.53, 91.87], [49.16, 91.24], [49.57, 91.12], [54.59, 86.99], [56.74, 84.03], [59.07, 80.37], [61.24, 76.59], [63.11, 72.89], [64.83, 69.06], [66.47, 65.06], [68.05, 60.84], [69.56, 56.45], [71.01, 51.96], [72.44, 47.38], [73.8, 42.69], [75.01, 37.92], [76.04, 33.01], [76.91, 28.0], [77.59, 23.08], [78.02, 18.46], [78.26, 13.92], [78.4, 8.96], [78.49, 3.13], [78.49, -3.13], [78.4, -8.96], [78.26, -13.92], [78.02, -18.46], [77.59, -23.08], [76.91, -28.0], [76.04, -33.0], [75.01, -37.92], [73.79, -42.73], [72.42, -47.45], [70.99, -52.04], [69.56, -56.48], [68.08, -60.79], [66.52, -64.94], [64.9, -68.9], [63.2, -72.71], [61.34, -76.4], [54.71, -86.83], [54.45, -87.13], [49.57, -91.12], [49.16, -91.24]]
SLOTS=[[[47.41, -82.27], [47.15, -82.01], [47.02, -81.51], [47.59, -64.68], [47.67, -64.34], [51.11, -59.51], [53.33, -57.48], [56.0, -55.26], [58.62, -52.98], [65.73, -45.87], [66.01, -45.68], [66.3, -45.61], [66.77, -45.74], [67.79, -46.37], [68.02, -46.75], [68.05, -47.05], [65.99, -54.02], [64.44, -58.79], [62.51, -64.54], [60.52, -69.93], [54.46, -82.48], [52.68, -84.79], [52.43, -85.01], [52.01, -85.13], [51.56, -84.98]], [[51.56, 84.98], [52.01, 85.13], [52.43, 85.01], [52.68, 84.79], [54.46, 82.48], [60.52, 69.93], [62.51, 64.54], [64.44, 58.79], [65.99, 54.02], [68.05, 47.05], [68.02, 46.75], [67.79, 46.37], [66.77, 45.74], [66.3, 45.61], [66.01, 45.68], [65.73, 45.87], [58.62, 52.98], [56.0, 55.26], [53.33, 57.48], [51.11, 59.51], [47.67, 64.34], [47.59, 64.68], [47.02, 81.51], [47.15, 82.01], [47.41, 82.27]]]
# height of the upper side and thickness at each distance from the pivot (profile photo of the arms, debethune.ch)
TOP=[(0,20.5),(20,19.4),(36,16),(50,11),(62,5.4),(74,-.6),(84,-5),(93,-8.6)];THICK=[(0,14),(30,11.6),(50,9),(70,6.4),(93,4)]
def at(L,y):
    y=abs(y)
    for (a,p),(b,q) in zip(L,L[1:]):
        if y<=b:return p+(q-p)*(y-a)/(b-a)
    return L[-1][1]
def dense(P,step=3):
    o=[]
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]):
        k=max(1,int(((c-a)**2+(d-b)**2)**.5/step));o+=[(a+(c-a)*i/k,b+(d-b)*i/k) for i in range(k)]
    return o
up=lambda y:at(TOP,y);low=lambda y:up(y)-at(THICK,y)
def arm(s):
    O=dense([(s*x,y) for x,y in OUT]);HH=[dense([(s*x,y) for x,y in h]) for h in SLOTS]
    def fn(V):
        P=lambda L,z:[V.pr(x,y,z(y)) for x,y in L];w=[]
        for L in [O]+HH:
            for a,b in zip(L,L[1:]+L[:1]):
                q=Pg([V.pr(*a,up(a[1])),V.pr(*b,up(b[1])),V.pr(*b,low(b[1])),V.pr(*a,low(a[1]))])
                if q.area>.001:w.append(q.buffer(.03))
        g=unary_union(w)
        if V.v[2]>.01:                                                    # turned: walls first, then the upper side with its slots
            f=Pg(P(O,up)).buffer(0)
            for h in HH:f=f.difference(Pg(P(h,up)).buffer(0))
            return kit.geom(g,'#a3a5aa',1.5)+kit.geom(f,'#e4e5e7',1.4)
        o=kit.geom(unary_union([g,*[Pg(p.exterior) for p in getattr(g,'geoms',[g])]]),'#b9bbbf',1.5)
        if s*V.v[0]>.5:                                                   # from the side each arm shows one long slot
            for v in(1,-1):
                c=lambda y:(up(y)+low(y))/2;Y=[22+4*i for i in range(14)];t=lambda y:min(2.6,(y-22)*.35+.5,(74-y)*.35+.5)
                o+=kit.path(kit.pd([V.pr(s*78,v*y,c(y)+t(y)) for y in Y]+[V.pr(s*78,v*y,c(y)-t(y)) for y in reversed(Y)]),'#3c3d41',.9)
        return o
    return kit.free(fn,(s*77,0,8),None,-14)
parts=make(__file__)
# the drum is round: the flat end that the builder gives this case kind gets the colour of the wall and no upright edges
def round_end(p):
    old=p.svg
    def svg(V):
        def flat(m):
            a,b=sorted((float(m[1]),float(m[2])));return f'<path d="M-9.5 {a}H9.5V{b}H-9.5Z" fill="#b9bbbf"/><path d="M-9.5 {a+.8}V{b-.8}M9.5 {a+.8}V{b-.8}" stroke="#b9bbbf" stroke-width="2.6" stroke-linecap="butt"/><path d="M-11 {a}H11M-11 {b}H11" stroke="#15171c" stroke-width="1.7"/>'
        return re.sub(r'<path d="M-9\.5 (6|-21)L-9\.5 (21|-6)L[^"]*Z" fill="#e4e5e7"[^>]*>',flat,old(V))
    p.svg=svg
for p in parts:round_end(p)
parts+=[arm(1),arm(-1)]
if __name__=='__main__':finish(__file__,parts)
