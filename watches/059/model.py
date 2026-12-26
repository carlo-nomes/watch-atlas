# Piaget Polo 7661 C 701. Case 142 units = 34 mm, so 1 mm = 4.18 units. 6 mm = 25 units thick, bracelet 3 mm = 12.5 units.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
I=json.load(open(V+'/059/idx.json'));F=Front('059/front.svg');A,Y,K='#cf9f36','#f6df96','#dcae45'
def bump(i,z0,z1,side,cap,b):
    Q=max(F.shapes([i]),key=lambda q:abs(Polygon(q[0]).area))[0];Q=resample(Q,60);S=grow(Q,-1.8);cy=sum(p[1] for p in Q)/len(Q)
    return plate3(Q,z0,z1,side,cap,1.2,(0,cy*.02,(z0+z1)/2))
c=F.outline(I['caseunder'][0],96)
mid=[]
for k,i in enumerate(I['case']):mid.append(bump(i,6,20.6 if k in(0,4) else 21.6,A,A,0))
for i in I['caseridge'][::2]:mid.append(bump(i,6,20.4,K,Y,0))
dark=drape(F,I['caseridge'][1::2],lambda x,y:20.5,(0,0,21),bias=30)
def seam(V):  # line between the back plate and the ribbed body
    return ''
parts=[slab(circle(12,40,0,9),-3.4,0,K,A,K,at=(0,9,-60)),body(circle(63),[(-1.5,0),(0,.8),(0,2.6)],K,bottom=A,bias=-40),
 plate3(grow(c,-.4),2.4,6.4,A,None,1.1,(0,0,-26))]+mid+[dark,
 flat(F,I['glass']+I['dial'],22),
 body(circle(62),[(0,20.6),(0,22.4),(-3,24.2),(-14,25),(-20,25.2)],GL,s=1.1,layer=1,views=SIDES,bias=5)]
curve=smooth([(66,18.6),(68,18.5),(77,16),(86,11.8),(96,5.4),(106,-2.4),(116,-11.8),(128,-25)])
parts+=Bracelet(curve,plin([(60,46),(70,45.4),(140,37.8)]),12.5,'#7a5616',A,None,F,I['band'],joints=(75.8,94.2,104.2,122.6),jc='#5b3f0e').parts()
if __name__=='__main__':
    a=P('M'+'L'.join(f'{f(100+x*1.04)} {f(140+y*1.01)}' for x,y in [(-49,-65),(49,-65),(62,-38),(66.5,-14),(66.5,14),(62,38),(49,65),(-49,65),(-62,38),(-66.5,14),(-66.5,-14),(-62,-38)])+'Z',K,1.6)
    for v in(1,-1):
        for d,e in((66.5,75.5),(77,93.5),(95,103.5),(105,122),(123.5,138)):a+=P(f'M{100-46+(d-70)*.107} {140+v*d}H{100+46-(d-70)*.107}V{140+v*e}H{100-46+(d-70)*.107}Z',K,1.2)+P(f'M91 {140+v*d}V{140+v*e}M109 {140+v*d}V{140+v*e}','none',.8,'#8a6214')
        for d in(71,85,99,113.5,130):a+=screw(100,140+v*d,2.2,35,A,.8)
    for h in(-1,1):
        for v in(-1,1):a+=screw(100+h*51,140+v*46,3.4,60*h*v-10,A,1)
    a+=C(63,'#a57920',1.6)+C(60.5,K,1)+C(44,'none',.7,'#c0922f')+C(30,'none',.7,'#c0922f')
    a+=P('M82 96H118M86 104H114','none',2.8,'#8a6214','stroke-linecap="round"')+'<text x="100" y="114.5" font-family="Arial,Helvetica,sans-serif" font-size="5.4" font-weight="700" text-anchor="middle" fill="#5b3f0e" stroke="none">WATER RESISTANT</text>'
    a+=P('M'+'L'.join(f'{f(100+r*sin(pi*i/28))} {f(149-r*cos(pi*i/28))}' for i in range(56) for r in[13 if i%2 else 11.6])+'Z',Y,1.2)+C(10,K,.8,y=149)
    back(59,' '.join(map(str,I['band'][:1]+I['caseunder']+I['case']+I['caseridge'][::2])),a);sheet(59,parts)
