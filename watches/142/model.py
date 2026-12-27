# All numbers are in spec.yaml. Added here: the block of glass in the turned views, which the builder has no part for.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
import watch as watchfile
# The glass is a thick block with sloping sides. In the turned views its cut faces are laid on the slope and the black middle on its flat top. Hands and lettering lie deeper: drawn at half the depth, because glass makes things look nearer.
BASE,FLAT,INSET=30,41,11.6                                                 # as in heights.glass in spec.yaml
def deep(F,ids,z,o=0,plain=watchfile.fl):
    if o!=1:return plain(F,ids,z,o)
    kind=lambda i:F.kids[i].get('data-part') or '';cut=[i for i in ids if kind(i)=='custom'];black=[i for i in ids if kind(i)=='dial'];rest=[i for i in ids if i not in cut+black]
    inset=lambda x,y:min(43.4-abs(x),60-abs(y),(90.3-abs(x)-abs(y))/2**.5);high=lambda x,y:BASE+(FLAT-BASE)*min(1,max(0,inset(x,y)/INSET))
    f_=[plain(F,black[:1],BASE+1),None,plain(F,black[1:],FLAT),plain(F,rest,FLAT-(FLAT-z)/2)];win=[(25.9,-48.4),(31.8,-42.2),(31.8,42.2),(25.9,48.4)];win+=[(-x,-y) for x,y in win]
    area_=lambda P:sum(a*d-c*b for (a,b),(c,d) in zip(P,P[1:]+P[:1]))
    def facets(V):                                                         # only the cut faces that are turned towards you
        r=''
        for P,_,c,l,w in F.shapes(cut):
            Q=[V.pr(x,y,high(x,y)) for x,y in P]
            if area_(Q)*area_(P)>0:r+=path(pd(Q),c,w,l)
        return r
    def fn(V):
        k=f'glass{V.name}{V.t}'.replace('-','m');d=pd([V.pr(x,y,FLAT) for x,y in win])
        return f_[0].svg(V)+facets(V)+f_[2].svg(V)+f'<clipPath id="{k}"><path d="{d}"/></clipPath><g clip-path="url(#{k})">'+f_[3].svg(V)+'</g>'
    p=free(fn,(0,0,z),TURN,300+100*o);p.layer=2;return p
watchfile.fl=deep
parts=make(__file__)
if __name__=='__main__':finish(__file__,parts)
