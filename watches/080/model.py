# Tissot PRX 40 mm quartz. Case 142 units, so 1 mm = 3.55 units. 10.4 mm = 37 units thick.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
F=Front('080/front.svg');n=len(F.kids);M,ML,MD='#b9b8b2','#dcdbd6','#8f8e88'
PO=F.shapes([9])[0][0];o_=edge_x(PO);out=lambda y:o_(max(-68.8,min(69.2,y)))
top=plin([(0,23),(56,23),(63,20.5),(69.2,17)]);bot=lin([(0,6),(45,6),(69.2,3)])
def side(V):
    o=''
    if V.v[2]>.01:o+=on(F,[10,11],lambda x,y:top(y),V)
    for h in(-1,1):  # polished bevel along the upper edge
        if V.v[0]*h>.1:o+=path(pd([V.pr(h*out(y),y,top(y)-3) for y in [-69+138*i/40 for i in range(41)]],False),s=.9,c='#6d6c67')
    return o
br=bridge(69.2,out,top,bot,M,M,side)
parts=[body(circle(57),[(-8,0),(-2,1),(0,3),(0,7)],ML,bottom=ML,bias=-22),br,
 body(circle(66.4),[(-2.4,22.6),(-1,24),(0,26),(0,29.4),(-3.8,34.6)],ML,cap=ML,layer=1),
 flat(F,(13,n-1),34.7),
 body(circle(60.6),[(0,34.5),(-.4,36.2),(-2,37)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 turned_part(90,[(66,6.4),(70.6,6.4),(70.6,8.6),(78.6,8.6)],14.5,M,ML,ridges=18,rr=(70.6,78.6,8.6),ring=.74,bias=10)]
curve=smooth([(68.4,16.6),(74,14.2),(82,9.6),(90,4),(98,-2.4),(106,-9.6),(114,-17.6),(126,-31),(140,-48)])
parts+=Bracelet(curve,plin([(66,49),(142,38)]),10,M,M,None,F,[0,1,2,3,4,5],joints=(75.5,86.1,96.7,107.3,117.9),close=False).parts()
if __name__=='__main__':
    a=''
    for v in(1,-1):
        g='<path d="M-48.6 69H48.6L38 142H-38Z" fill="%s" stroke="%s" stroke-width="2"/>'%(M,INK)
        g+=P('M-47.6 75.5H-20.5V80H20.5V75.5H47.6M-46.1 86.1H-20.1V90.6H20.1V86.1H46.1M-44.6 96.7H-19.6V101.2H19.6V96.7H44.6M-43 107.3H-19.1V111.8H19.1V107.3H43M-41.5 117.9H-18.7V122.4H18.7V117.9H41.5M-40 128.5H-18.2V133H18.2V128.5H40','none',1.2)
        a+=f'<g transform="translate(100 140) scale(1 {v})">{g}</g>'
    a+=P(pd([(100-x,140+y) for x,y in PO]),M,2)
    for v in(1,-1):
        g=P('M-21 69.6V58H21V69.6',ML,1.4)
        for h in(-1,1):g+=f'<rect x="{h*12-4}" y="59.6" width="8" height="5.6" rx="2.6" fill="#4d4d4a" stroke="{INK}" stroke-width="1"/>'+P(f'M{h*12} 59.4V65','none',2,ML)
        a+=f'<g transform="translate(100 140) scale(1 {v})">{g}</g>'
    a+=C(57,ML,1.8)+C(53.4,'#c9c8c2',1.1)
    for t in(45,135,225,315):a+=f'<path d="M0 0L{f(53*sin(D(t-9)))} {f(-53*cos(D(t-9)))}A53 53 0 0 1 {f(53*sin(D(t+9)))} {f(-53*cos(D(t+9)))}Z" fill="#d6d5d0" transform="translate(100 140)"/>'
    a+=arcbar(46.5,-12,14,4,MD)+arcbar(41.4,-7,9,2.6,MD)+arcbar(46.5,24,66,2.6,MD)+arcbar(46.5,82,112,2.6,MD)+arcbar(46.5,-26,-66,2.6,MD)+arcbar(46.5,-78,-104,2.6,MD)+arcbar(46.5,232,152,2.6,MD)
    back(80,'6-8',a);sheet(80,parts)
