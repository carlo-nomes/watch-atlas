# Numbers are in spec.yaml. Here only what the builder has no part for: the bent case in three layers (front plate, narrower middle, back plate), the wedge-shaped buttons and the opening through which you look down on the dial.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
import zlib,body as B_
S=load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'spec.yaml'));K=S['colours'];W=plin([(float(a),float(b)) for a,b in S['case']['sides']]);L=75.5
top=lambda y:50-18*(y/L)**2;low=lambda y:11-11*(y/L)**2
def layer(inset,z0,z1,face,side,at,bias,end=L):                                    # one layer of the case, bent from 12 to 6
    ys=sorted({*[-end+2*end*i/30 for i in range(31)],*[v*d for v in(-1,1) for d in(74.8,) if end>74.8]});T_,U,E=[],[],[];w=lambda y:max(4,W(abs(y))-inset)
    turn=lambda f,k,s:f if normal(f)[k]*s>0 else f[::-1]
    for a,b in zip(ys,ys[1:]):
        p,q=w(a),w(b);T_.append(turn([(-p,a,z1(a)),(p,a,z1(a)),(q,b,z1(b)),(-q,b,z1(b))],2,1));U.append(turn([(-p,a,z0(a)),(p,a,z0(a)),(q,b,z0(b)),(-q,b,z0(b))],2,-1))
        for h in(-1,1):E.append(turn([(h*p,a,z0(a)),(h*q,b,z0(b)),(h*q,b,z1(b)),(h*p,a,z1(a))],0,h))
    for v in(-1,1):y=v*end;E.append(turn([(-w(y),y,z0(y)),(w(y),y,z0(y)),(w(y),y,z1(y)),(-w(y),y,z1(y))],1,v))
    return Part([(U,side,1.4),(E,side,1.5),(T_,face,1.6)],at,None,None,bias)
B_.bridge=lambda *a,**k:layer(0,lambda y:top(y)-10,top,K['case'],K['light'],(0,0,40),6)
made=make(__file__);dial=next(p for p in made if p.bias==400);parts=[p for p in made if p.bias not in(-22,400)]
parts+=[layer(0,low,lambda y:low(y)+8,K['case'],K['light'],(0,0,8),-16),layer(5,lambda y:low(y)+7,lambda y:top(y)-9,K['middle'],K['middle'],(0,0,20),-10,end=74)]
BUTTONS={-1:[(52, -54), (55.4, -55.4), (58.2, -55), (71.8, -32.5), (71.3, -29.4), (65.6, -21.4), (60, -21.4)],1:[(52, 53), (55.6, 54.6), (58.8, 54.6), (72.4, 28), (71.9, 25), (65.4, 18.6), (60, 18.6)]}
for v,Q in BUTTONS.items():
    b=solid([(Q,17),(Q,31),([(x-(1.6 if x>57 else 0),y) for x,y in Q],33.4)],K['light'],K['bright'],1.3,at=(12,0,25),bias=-3)
    def fan(V,v=v):                                                                 # fanned grooves in the outer face of the button
        if V.v[0]<.01:return ''
        o=''
        for k in range(5):
            (a,b_),(c,d)=[p for p in BUTTONS[v] if p[0]>58][:2];P0,P1=(a+(c-a)*.12,b_+(d-b_)*.12),(a+(c-a)*.94,b_+(d-b_)*.94)
            o+=path(pd([V.pr(*P0,24+(k-2)*.9),V.pr(*P1,24+(k-2)*2.7)],False),s=.9)
        return o
    b.extra=fan;parts.append(b)
F=kit.Front('139/front.svg');parts.append(lay(F,[i for i,e in enumerate(F.kids) if e.get('data-z')=='case'],lambda x,y:top(y),(0,0,30),layer=1,bias=300))
H1=[(33.8, -51.3), (37.0, -49.1), (39.7, -43.0), (42.1, -36.8), (44.0, -30.7), (45.6, -24.5), (46.9, -18.4), (47.8, -12.3), (48.3, -6.1), (48.5, 0.0), (48.3, 6.1), (47.8, 12.3), (46.9, 18.4), (45.6, 24.5), (44.0, 30.7), (42.1, 36.8), (39.7, 43.0), (37.0, 49.1), (33.8, 51.3), (-33.8, 51.3), (-37.0, 49.1), (-39.7, 43.0), (-42.1, 36.8), (-44.0, 30.7), (-45.6, 24.5), (-46.9, 18.4), (-47.8, 12.3), (-48.3, 6.1), (-48.5, 0.0), (-48.3, -6.1), (-47.8, -12.3), (-46.9, -18.4), (-45.6, -24.5), (-44.0, -30.7), (-42.1, -36.8), (-39.7, -43.0), (-37.0, -49.1), (-33.8, -51.3)]
def look(V,draw=dial.extra):                                                        # the plate stands above the dial and cuts it off
    P=[]
    for (a,b),(c,d) in zip(H1,H1[1:]+H1[:1]):P+=[(a+(c-a)*i/6,b+(d-b)*i/6) for i in range(6)]
    hole=pd([V.pr(x,y,top(y)) for x,y in P]);k='o'+format(zlib.crc32(hole.encode()),'x')
    return f'<clipPath id="{k}"><path d="{hole}"/></clipPath>'+path(hole,K['rim'],0)+f'<g clip-path="url(#{k})">{draw(V)}</g>'+path(hole,s=1.1)
dial.extra=look;parts.append(dial)
if __name__=='__main__':finish(__file__,parts)
