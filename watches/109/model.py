# Casio Casiotron of 1974, case 02-501, green dial 02-511, steel bracelet. Case 39.0 mm wide = 138 units, so 1 mm = 3.54 units.
# The front comes from draw.py. Side after the side photos of auction s1249069272 (pictures 3, 4 and 7) and c1252562449 (picture 3);
# back after s1249069272 picture 9, c1252562449 picture 8 and webChronos hcq5. Total height 12.4 mm: Casio's 2024 copy is 12.3 mm and "almost the same".
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD,BR='#c1c5c9','#e2e4e6','#8b9196','#abb0b4'
F=Front('109/front.svg');out=contour(pts(F,3));N=len(F.kids)-1;L=75.2;CR=65.6
top=plin([(0,33.5),(CR,33.5),(L,23)]);bot=plin([(0,14.5),(56,14.5),(L,9.5)])
def folds(V):
    """line where each hood folds down, and the outline of the brushed top"""
    if V.v[2]>.01:return on(F,[4,5],lambda x,y:top(y),V)
    if V.v[1]:return path(pd([V.pr(-40.3,V.v[1]*CR,33.5),V.pr(40.3,V.v[1]*CR,33.5)],False),s=1.1)
    return ''
parts=[body(circle(56.5),[(-3.5,0),(0,3),(0,8.5)],ML,bottom=ML,bias=-24),                    # screwed back
 body(circle(60),[(0,8.5),(0,14.5)],M,bias=-22),                                              # round step under the case
 bridge(L,out,top,bot,ML,M,extra=folds,n=78),                                                 # body and both hoods in one piece
 rod(90,65.8,72.4,5.7,24,ML,ML,at_xy=(0,18),bias=8),                                            # one button, a little below 3
 body(circle(61.5),[(0,33.5),(0,39.5),(-5,43)],M,cap=ML,layer=1),                             # ring with a sloped inner edge
 flat(F,(6,N),43),
 body(circle(55),[(0,43),(-1.2,44)],GL,s=1,layer=1,views=SIDES,bias=5)]                       # flat glass, almost level with the ring
curve=[(L-.5,17.5),(80,16.8),(86,14),(93,10),(103,3.5),(114,-5),(126,-16),(141,-31)]
B=lambda p:Bracelet(curve,lambda y:35-max(0,y-L)*.06,7,'#ffffff',M,None,F,p,joints=tuple(L+2.4+13.2*k for k in range(5)),close=False)
parts+=[B([0]).parts()[0],B([1]).parts()[1]]
if __name__=='__main__':
    b=C_(60,M,1.3)+C_(56.5,ML,1.5)+C_(50.5,'#d3d6d9',.9,c=MD)
    for i in range(6):b+=f'<g transform="rotate({30+60*i})"><rect x="-3.6" y="-54.6" width="7.2" height="6.6" fill="{MD}" stroke="{INK}" stroke-width="1"/></g>'
    # the maker's three-sided emblem is left out: a plain plate with cut corners and a bar for the names stand in its place
    b+=poly([(-7,-31),(7,-31),(31,10.6),(24,22.7),(-24,22.7),(-31,10.6)],BR,1)+bar(0,4,30,4.4,'#dfe2e4')
    # one line of lettering along each long side of the plate: the case number at the foot, STAINLESS STEEL on the right, a bar for the model name on the left
    line=lambda t,a,ls:f'<text transform="rotate({a})" x="0" y="28.6" font-family="Arial, Helvetica, sans-serif" font-size="5" font-weight="bold" letter-spacing="{ls}" text-anchor="middle" fill="#4c5258">{t}</text>'
    b+=line('02-501 JAPAN',0,.4)+line('STAINLESS STEEL',-120,.1)+f'<g transform="rotate(120)">{bar(0,26.8,34,2.8,MD)}</g>'+bar(0,35.5,22,2.6,MD)
    write_back(109,[0,1,2,3],b,F);sheet(109,parts)
