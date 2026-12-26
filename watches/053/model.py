# Cartier Ballon Bleu 42 mm. Case 145 units = 42.1 mm, so 1 mm = 3.44 units. 13 mm = 44.7 units thick with the domed glass.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
I=json.load(open(V+'/053/idx.json'));F=Front('053/front.svg')
def bez(a,b,c,n=10):return [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in [i/n for i in range(1,n)]]
O=[(72.5*sin(D(a)),-72.5*cos(D(a))) for a in [102.3+i*(335.4/150) for i in range(151)]]+bez((70.8,-15.4),(80.6,-11),(80.6,0))+[(80.6,0)]+bez((80.6,0),(80.6,11),(70.8,15.4))
def arch(V):  # the bar in front of the crown, and the opening behind it
    o=''
    if V.v[0]>.05:
        for v in(-1,1):
            L=[(67,v*15.4,4.5),(69.8,v*15.4,9.5),(70.8,v*15.4,16),(69.4,v*15.4,22),(66.6,v*15.4,26.8),(62.6,v*15.4,30.6)]
            o+=mark(L,V,False,s=1.2)
        if V.v[2]<.01:
            o+=mark([(70,-9,30.5),(72,-10,27),(72,10,27),(70,9,30.5)],V,True,'#5b6067',1)+mark([(70,-8,4.5),(72,-8.8,7.4),(72,8.8,7.4),(70,8,4.5)],V,True,'#5b6067',1)
    return o
top=lin([(48,24),(62,18.5),(74,12),(81.5,5)]);bot=lin([(48,6),(62,3),(74,-1),(81.5,-3)])
L=[(d,top(d)) for d in(48,56,64,70,76,80,81.5)]+[(d,bot(d)) for d in(81.5,79,72,62,48)]
parts=[body(O,[(-13,0),(-7.6,1.6),(-3.4,5.4),(-.8,10.6),(0,16),(-1.2,21.6),(-3.8,26.4),(-8,30.6),(-12.5,33.6)],SL,cap=SL,bottom=SL,s=1.7,layer=1),
 layer_free(arch,(0,0,60),None,40,1)]+lugs(L,24,lambda y:48-(y-52)*.32 if y<74 else 41-(y-74)*.45,ST,SL,SD,crease=(0,6))+[
 prism([(v*58,17),(v*70,11.5),(v*84.5,3.5),(v*83.5,-3),(v*70,1),(v*58,5)],-22.5,22.5,SW,SL,SL,1.3) for v in(-1,1)]+[
 flat(F,I['open'][2:],30.5),flat(F,I['open'][:2]+I['dial'],33.8),
 body(circle(57),[(0,33.4),(-2,37),(-9,40.8),(-22,43.6),(-36,44.7)],GL,s=1.2,layer=1,views=SIDES,bias=5)]
curve=smooth([(80.8,4.8),(90,.4),(100,-6),(110,-14),(120,-23),(128,-31)])
parts+=Bracelet(curve,plin([(80,38),(142,35)]),10,ST,SL,None,F,I['band'],joints=(109,),square=True).parts()
if __name__=='__main__':
    a=C(64,ST,1.5)
    for i in range(8):
        t=22.5+45*i;a+=screw(100+59*sin(D(t)),140-59*cos(D(t)),3.1,20+37*i,SL,1)
    a+=f'<path d="M36.6 131A64 64 0 0 0 36.6 149Q52.5 151 52.5 140Q52.5 129 36.6 131Z" fill="#5b6067" stroke="{INK}" stroke-width="1.3"/><path d="M35 131.5H43V148.5H35Q29.5 146 29.5 140Q29.5 134 35 131.5Z" fill="{SL}" stroke="{INK}" stroke-width="1.1"/><path d="M36.5 134.5h6M36.5 138.2h6M36.5 141.8h6M36.5 145.5h6" stroke="{INK}" stroke-width=".7"/>'
    a+=arcbar(42,-32,32,4.4,SD)+P('M85 171H115M80 178H120M85 185H115','none',2.4,SD,'stroke-linecap="round"')
    back(53,' '.join(map(str,I['band']+I['mid']+I['lugs']+I['case'][:1])),a);sheet(53,parts)
