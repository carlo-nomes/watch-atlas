# Numbers are in spec.yaml. Here only what the builder has no part for: the stepped case side, the ribs and lugs as solids, the raised rims of the six windows and the flat crown wheel.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
made=make(__file__);S=load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'spec.yaml'));C=[(float(a),float(b)) for a,b in S['case']['points']]
parts=[p for p in made if p.at!=(0,0,21.5)]                                                         # without the plain block of the builder
low,gold,light,bright='#bd8a58','#dfb78c','#e9c79f','#f0d6b4'
sc=lambda a,b:[(x*a,y*b) for x,y in C]
def seam(V):                                                                                         # the front is two plates on each other
    if V.v[2]>.9:return ''
    P=[(x,y) for x,y in C if x>0] if V.name in('right',)+TURN else [(x,y) for x,y in C if x<0] if V.name=='left' else [(x,y) for x,y in C if y*V.v[1]>0]
    P=sorted(P,key=lambda p:p[0]) if V.name in('top','bottom') else sorted(P,key=lambda p:(p[1],p[0]*(-1 if p[1]>0 else 1)))
    return path(pd([V.pr(x,y,27) for x,y in P],False),s=.8)
parts+=[solid([(sc(.9,.97),8),(sc(.9,.97),21)],low,None,1.3,at=(0,0,14),bias=-2),solid([(sc(.975,.975),20),(C,21),(C,32),(sc(.985,.985),33)],light,gold,1.6,at=(0,0,27),bias=0,extra=seam)]
GEAR=[(57.71, -1.43), (59.91, -1.49), (59.91, 1.49), (57.71, 1.43), (57.44, 2.78), (59.5, 3.56), (58.36, 6.32), (56.34, 5.42), (55.58, 6.56), (57.19, 8.07), (55.07, 10.19), (53.56, 8.58), (52.42, 9.34), (53.32, 11.36), (50.56, 12.5), (49.78, 10.44), (48.43, 10.71), (48.49, 12.91), (45.51, 12.91), (45.57, 10.71), (44.22, 10.44), (43.44, 12.5), (40.68, 11.36), (41.58, 9.34), (40.44, 8.58), (38.93, 10.19), (36.81, 8.07), (38.42, 6.56), (37.66, 5.42), (35.64, 6.32), (34.5, 3.56), (36.56, 2.78), (36.29, 1.43), (34.09, 1.49), (34.09, -1.49), (36.29, -1.43), (36.56, -2.78), (34.5, -3.56), (35.64, -6.32), (37.66, -5.42), (38.42, -6.56), (36.81, -8.07), (38.93, -10.19), (40.44, -8.58), (41.58, -9.34), (40.68, -11.36), (43.44, -12.5), (44.22, -10.44), (45.57, -10.71), (45.51, -12.91), (48.49, -12.91), (48.43, -10.71), (49.78, -10.44), (50.56, -12.5), (53.32, -11.36), (52.42, -9.34), (53.56, -8.58), (55.07, -10.19), (57.19, -8.07), (55.58, -6.56), (56.34, -5.42), (58.36, -6.32), (59.5, -3.56), (57.44, -2.78)]
g=loft(GEAR,12,GEAR,16,light,bright,s=.8,at=(0,0,14),bias=0,views=('right','top','bottom')+TURN);parts.append(g)
RIB=[(38,30),(38,33.8),(60,33.8),(65,32.4),(69,28.6),(71.2,23),(71,16),(66,12),(56,12),(56,30)]
for v in(-1,1):
    for x in(-13.75,0,13.75):
        p=prism([(v*a,b) for a,b in RIB],x-6.4,x+6.4,bright,light,light,1.3,at=(0,v*70,30),bias=60);parts.append(p)
LUG=[(57.6,11),(57.6,21),(60,25.4),(65,26.6),(74,25),(81,20.6),(81.4,8),(76,4),(66,5)]
parts+=lugs(LUG,20.9,33.3,bright,light,low,1.4,at=(0,0,15))[:0]
for h in(-1,1):
    for v in(-1,1):
        k=lambda c:c if h*v>0 else c
        q=prism([(v*a,b) for a,b in LUG],h*20.9,h*33.3,light,gold,low,1.4,at=(h*30,v*72,16),bias=4)
        def top(V,h=h,v=v):                                                                          # the polished middle and the pin hole
            o=''
            z=lin([(57.6,21),(60,25.4),(65,26.6),(74,25),(81,20.6)])
            if V.v[2]>.01:o+=path(pd([V.pr(h*x,v*y,z(y)) for x,y in [(23, 81), (23, 66), (23.24726025477778, 64.32410129770422), (23.959217783212193, 62.85034071253596), (25.05, 61.75647552145625), (26.388042471565587, 61.17444201024018), (27.811957528434416, 61.17444201024018), (29.15, 61.75647552145625), (30.24078221678781, 62.85034071253595), (30.952739745222225, 64.32410129770422), (31.2, 66), (31.2, 81)]]),bright,.7)
            if h*V.v[0]>.01:o+=path(pd([V.pr(h*33.3,v*(74+1.3*cos(i*pi/6)),13+1.3*sin(i*pi/6)) for i in range(12)]),'#2b2d33',.5)
            return o
        q.extra=top;parts.append(q)
for v in(-1,1):parts.append(solid([([(-20,v*50),(20,v*50),(20,v*62),(-20,v*62)],4),([(-20,v*50),(20,v*50),(20,v*62),(-20,v*62)],14)],gold,low,1.2,at=(0,v*56,2),bias=-10))      # holder of the lugs, under the strap
for x in(-29.9,0,30.1):
    for y in(-18,18.2):
        k=lambda r:[(x+a,y+b) for a,b in circle(r,48)];r=solid([(k(12.9),33),(k(12.9),39.4),(k(12.2),40.4)],light,bright,1.1,layer=1,at=(x,y,37),bias=60);parts.append(r)
F=kit.Front('152/front.svg');pn=flat(F,[i for i,e in enumerate(F.kids) if e.get('data-z')=='case'],33);pn.layer=0;pn.bias=40;parts.append(pn)         # the panel on the front plate
if __name__=='__main__':finish(__file__,parts)
