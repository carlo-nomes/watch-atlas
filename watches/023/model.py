# Casio F-91W. 146 units over the button guards = 35.2 mm, so 1 mm = 4.15 units. Thickness 8.5 mm = 35 units.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import *
sm=lambda P:smooth(P,3)   # rounded profile
def band(F,ids,hw,*a,dash=None,**k):
    """Band with only the strap pattern of the front group: lugs in the same group and the plain strap outline are left out. dash = {colour: (length, gap)} for stitches"""
    B=Band(*a,**k);B.sh=[]
    for q in F.shapes(ids):
        if max(abs(x) for x,_ in q[0])>hw+.6 or (q[2] and q[4]>=1.9):continue
        if dash and q[3] in dash:
            L=LineString(q[0]);on,off=dash[q[3]];t=0
            while t<L.length:
                e=min(t+on,L.length);B.sh.append(([L.interpolate(t+(e-t)*i/3).coords[0] for i in range(4)],False,None,q[3],q[4]));t+=on+off
        else:B.sh.append(q)
    return B
C,CL,CD,EDGE='#2a2c30','#3a3d42','#212327','#202226'
F=Front('023/front.svg')
KX=[(-80.7,43.8),(-69.8,49.1),(-44.2,66.5),(-35.3,69.8),(31.2,69.8),(35.7,66.5),(58.4,52.7),(80.7,47.5)]
def hw(y):
    for (a,p),(b,q) in zip(KX,KX[1:]):
        if a<=y<=b:return p+(q-p)*(y-a)/(b-a)
    return KX[0][1] if y<0 else KX[-1][1]
P=[]
for (a,_),(b,_) in zip(KX,KX[1:]):P+=[(a+(b-a)*i/4,0) for i in range(4)]
def zt(y):  # top edge of the resin case, sloping down over the strap at both ends
    y0,y1=-69.8,58.4
    if y<y0:return 20-8*(y0-y)/10.9
    if y>y1:return 20-11*(y-y1)/22.3
    return 20
def zb(y):
    d=abs(y);return 1.5 if d<62 else 1.5-4.5*min(1,(d-62)/8) if d<74 else -3+3*min(1,(d-74)/6.7)
ys=[y for y,_ in P]+[80.7]
prof=[(y,zt(y)) for y in ys]+[(y,zb(y)) for y in ys[::-1]]
n=len(ys);i1=min(range(n),key=lambda i:abs(ys[i]+69.8));i2=min(range(n),key=lambda i:abs(ys[i]-58.4))
f14=[(-49.1,-69.8),(49.1,-69.8),(66.5,-44.2),(69.8,-35.3),(69.8,31.2),(66.5,35.7),(52.7,58.4),(-52.7,58.4),(-66.5,35.7),(-69.8,31.2),(-69.8,-35.3),(-66.5,-44.2)]
f15=[(-49.1,-58.8),(49.1,-58.8),(62.4,-41.4),(62.4,27.2),(49.1,44.6),(-49.1,44.6),(-62.4,27.2),(-62.4,-41.4)]
f16=[(-47.5,-56.3),(47.5,-56.3),(59.9,-40.2),(59.9,25.6),(47.5,41.6),(-47.5,41.6),(-59.9,25.6),(-59.9,-40.2)]
def dense(Q,k=40):
    return resample(Q,8*k)
plate=[(-51,-63),(51,-63),(66.5,-34),(66.5,30),(51,62),(-51,62),(-66.5,30),(-66.5,-34)]
parts=[
 loft(plate,-1,plate,1.5,'#8d9093',bottom='#8d9093',bias=-40),                         # steel plate
 loft(circle(56),-2.6,circle(58),-1,'#a9acae',bottom='#a9acae',bias=-41),
 loft(f14,1.5,f14,20,C,s=1.4,bias=-20),                                             # middle of the case
 prism(prof,lambda y:-hw(y),hw,C,C,C,crease=(0,i1,i2,n-1,n)),                     # one resin case that also covers the strap ends
 loft(dense(f14),20,dense(f15),29,CL,cap='#1b1d21',s=1.4,layer=1),                       # sloping edge
 loft(f16,29,f16,33,'#0d0e11',cap='#0d0e11',s=1.3,layer=1,at=(0,0,34)),                      # raised flat front panel
 flat(F,(16,53),33),
]
# two guards on each side
for h in(-1,1):
    for g in ([(-44.2,65),(-40.2,72.2),(-12.6,73),(-7.7,69)],[(.4,69),(5.3,73),(32,73),(37.7,67.3),(41,61)]):
        q=[(y,18.5) for y,_ in g]+[(y,3) for y,_ in g[::-1]];d=dict(g)
        parts.append(prism(q,h*58,lambda y,d=d,h=h:h*d[y],CL,C,C,at=(h*70,g[1][0],11)))
R,RL='#b9bab8','#d6d7d5'
parts+=[rod(90,71,78,4.6,11,R,RL,at_xy=(0,15.4)),rod(270,71,79.5,4.6,11,R,RL,at_xy=(0,15.4)),rod(270,71,79.5,4.6,11,R,RL,at_xy=(0,-21.5))]
SV=('left','right','turned30','turned50')
for h in(-1,1):                                                                       # end of the pin
    for v in(-1,1):parts.append(rod(h*90,43,45.3 if v<0 else 48.6,1.9,2.2,'#0d0e11','#0d0e11',at_xy=(0,v*75.5),views=SV))
B=band(F,[0,1],46,smooth([(79,7),(84,7.4),(92,5),(102,0),(112,-6.5),(124,-15.5),(140,-30)]),lambda d:46-1.5*(d-81)/59,9.5,C,EDGE)
parts+=B.parts()
if __name__=='__main__':
    # sheet.png only: cairosvg keeps the last round line end, which closes fine dashed scales; start each element with a straight end
    import cairocffi;from cairosvg.surface import Surface as _S;_d=_S.draw
    def draw(self,node):self.context.set_line_cap(cairocffi.LINE_CAP_BUTT);return _d(self,node)
    _S.draw=draw
    sheet(23,parts)
