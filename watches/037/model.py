# First Oyster, eight-sided. Case 148 units = 33 mm, so 1 mm = 4.48 units. Thickness about 9.5 mm = 43 units (estimate).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'031'))
from extra import *
G,GL,GD,LN='#d3a276','#e9c5a0','#ab7a50','#7c5030'
Y,YL,YD='#d9a446','#ecc169','#9a6c22'
L,LD,LI='#22242a','#17181d','#d8b98c'
F=Front('037/front.svg')
O=[(-38,-72),(38,-72),(74,-20),(74,20),(38,72),(-38,72),(-74,20),(-74,-20)]
def octa(d):
    return list(Polygon(O).buffer(-d,join_style=2).exterior.coords)[:-1]
def facets(a,z0,b,z1,cap=None,col=G,at=None): # eight flat faces with their edges
    A,B=clockwise(octa(a)),clockwise(octa(b));k=lambda P:P[min(range(8),key=lambda i:hypot(P[i][0]+38,P[i][1]+72)):]+P[:min(range(8),key=lambda i:hypot(P[i][0]+38,P[i][1]+72))]
    A,B=k(A),k(B);gr=[]
    for i in range(8):
        j=(i+1)%8;q=[(*A[i],z0),(*A[j],z0),(*B[j],z1),(*B[i],z1)];q=q if dot(normal(q),(A[i][0]+A[j][0],A[i][1]+A[j][1],0))>=0 else q[::-1];gr.append(([q],col if not isinstance(col,(list,tuple)) else col[i],1.5))
    if cap:gr.append(([[(*p,z1) for p in B]],cap,1.5))
    return Part(gr,at or (0,0,(z0+z1)/2))
parts=[body(circle(64),[(-3,-8),(-1,-7),(0,-5),(0,0)],GL,bottom=G,knurl=110,line=LN),
 facets(4,0,0,3),facets(0,3,0,15),facets(0,15,5,19,GL,(GL,G,GD,GD,GD,G,GL,GL)),
 body(circle(65),[(0,19),(0,26),(-2,28.5),(-4,29)],GL,cap=GL,layer=1,s=1.5,knurl=110,line=LN),
 body(circle(56),[(0,29),(-1,31),(-7,33),(-20,34)],'#cfe3ee',s=1.1,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,(13,14),29),dial(F,(15,51),27.4),
 turned_part([(70,6.5),(78,6.5),(78.4,11),(81,13.3),(85.5,13.7),(90,13.3),(92.6,11)],9.5,side=Y,cap=YL,ridges=22,cap_r=.7,line=YD)]
WZ=7
def wire(V,v): # wire loop, soldered to the case
    Q=smooth([(38,68,WZ),(38,78,WZ),(38,85,WZ-1),(36.8,89.4,WZ-1.6),(33.6,90.6,WZ-1.8)],5);o=''
    for h in(-1,1):
        p=pd([V.pr(h*x,v*y,z) for x,y,z in Q],False);o+=path(p,s=5)+path(p,s=2.8,c=GL)
    return o
for v in(-1,1):parts.append(Part([],(0,v*70,WZ-14),None,lambda V,v=v:wire(V,v)))
half=table([(83,34.5),(143,34)])
tongue=Band([(74.4,1.5),(75,4),(77,5.6),(80,6.2),(86,6.2)],25,5.5,L,LD,None,s_=1.4,end=86);parts+=tongue.parts()
curve=[(83,3),(83.2,6.4),(84.4,8.4),(87,9.2)]+[(87+d,9.2-.2*d-.0066*d*d) for d in range(4,64,4)]
b=Band(curve,half,7.5,L,LD,LI,F,[0,1],s_=1.6);b.sh=[q for q in b.sh if q[3]=='#4a4e57'];parts+=b.parts()
if __name__=='__main__':
    B=''
    for v in(-1,1):
        B+=poly([(-34,v*83),(34,v*83),(33.5,v*146),(-33.5,v*146)],LI,2)
        B+=poly([(-25,v*74),(25,v*74),(25,v*83),(34.5,v*83),(34.2,v*112),(-34.2,v*112),(-34.5,v*83),(-25,v*83)],L,1.6)
        for h in(-1,1):
            p=pd([(h*x,v*y) for x,y in((38,70),(38,84),(36.8,89),(34.4,90.4))],False);B+=path(p,s=4.6)+path(p,s=2.4,c=G)
    o=poly(O,G,2)+poly(octa(5),'none',.9,LN)+C_(65,GL,1.6)+ticks(58.6,64.4,110,1,LN)+C_(58,G,1.2)+C_(55.5,'none',.8,c=GL)
    write_back(37,[],B+'<g transform="scale(-1 1)">'+F.xml([2,3,4])+'</g>'+o,F)
    sheet(37,parts)
