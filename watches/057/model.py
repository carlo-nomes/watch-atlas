# Vacheron Constantin Overseas 42042. Case 142 units = 37 mm, so 1 mm = 3.83 units. 8.5 mm = 32.6 units thick.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
I=json.load(open(V+'/057/idx.json'));F=Front('057/front.svg')
S=smooth([(66,47.2),(53,52),(37,60.4),(19,68.4),(0,70.8),(-19,68.4)],6);S=sorted((a,b) for a,b in S if a>=0)+[(81.6,45.3)]
out=plin(S);top=plin([(0,20),(40,20),(66,17),(81.6,10)]);bot=plin([(0,3.6),(45,3.6),(66,1.4),(81.6,-3.5)])
def side(V):
    o=''
    for h in(-1,1):
        o+=lines([((h*out(66),v*66,1.4),(h*out(66),v*66,17),(h,0,0)) for v in(-1,1)],V,1)
        for v in(-1,1):o+=spot((h*46.2,v*74,5.5),2.8,h,V,50,SL)
    return o
def guard(v):return slab([(62,v*30.5),(71,v*30.5),(74.5,v*22),(75.5,v*13),(62,v*13)],6,18.5,SL,'#cfd3d7',SL,at=(74,v*22,12))
T=pts(F,I['ring'][0])
parts=[plate3(T,0,3.8,SL,None,1.4,(0,0,-30)),bridge(81.6,out,top,bot,ST,SL,side),drape(F,I['caseart'],lambda x,y:top(y),(0,0,20),bias=20),guard(-1),guard(1),
 body(circle(61),[(0,19.8),(0,22)],SD,layer=1),plate3(T,19.9,27.6,SW,'#dfe3e6',1.5,(0,0,24),1,edges=[i for i in range(len(T)) if i%14 in(0,1,6,7)]),
 body(circle(61),[(0,27.5),(-2,29.4),(-5,30)],SW,cap='#dfe3e6',s=1,layer=1,views=SIDES),
 flat(F,I['ring'][1:]+I['open']+I['dial'],27.8),
 body(circle(55.4),[(0,29.9),(-.6,32),(-3,32.6)],GL,s=1.1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(66,11),(80.4,11),(82.4,9)],12.4,SL,SL,ridges=16,rr=(70,80.4,11),bias=-3,ring=.76)]
curve=smooth([(81.6,10),(88,7),(96,1.6),(105,-5.6),(115,-14.6),(127,-27)])
parts+=Bracelet(curve,plin([(80,45.3),(140,41.3)]),11,ST,SL,None,F,I['band'],joints=(106.5,131.5),square=True).parts()
if __name__=='__main__':
    a=P('M'+'L'.join(f'{f(100-x)} {f(140+y)}' for x,y in T)+'Z',ST,1.5)
    for k in range(8):
        t=22.4+45*k;t=[22.4,67.6,112.4,157.6,202.4,247.6,292.4,337.6][k];a+=screw(100+59.6*sin(D(t)),140-59.6*cos(D(t)),3.7,[50,60,-30,-60,-55,-45,10,-40][k],SL,1.1)
    a+=C(49.5,SL,1)+arcbar(42.4,-58,-10,3,SD)+arcbar(42.4,10,58,3,SD)+arcbar(42.4,76,104,2.6,SD)+arcbar(42.4,-76,-104,2.6,SD)+arcbar(42.4,122,238,2.6,SD)+C(36.4,'#c3c8cc',1.1)+C(31,'none',1.4,SD)+P('M82 140H118','none',3.4,SD,'stroke-linecap="round"')
    back(57,' '.join(map(str,I['band']+I['guard']+I['crown']+I['case']+I['caseart'])),a);sheet(57,parts)
