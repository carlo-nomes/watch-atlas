# Tudor Black Bay Fifty-Eight (M79030N-0001). All numbers of the front and the sides are in spec.yaml; only the back is drawn here, after a dealer photo.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
M,ML,MD='#b7bbbe','#d6d9db','#8e9396'
parts=make(__file__)
if __name__=='__main__':
    b=''
    for v in(-1,1):b+=poly([(-37.5,v*56),(37.5,v*56),(37.5,v*86.5),(-37.5,v*86.5)],MD,1.4)   # underside of the end links
    b+=C_(71,M,1.4)+C_(64.5,ML,1.3)+C_(57.4,MD,1.1)+ticks(52.4,57.4,96,.9,INK)+C_(52.2,M,1.1)+C_(44.6,'#c3c7ca',.8)
    # engraved ring between the teeth and the middle, twice round: a bar for the maker name, then GENEVE, then CALIBRE MANUFACTURE, tops outwards
    G='#565b60'
    def word(t,a0,a1):
        n=len(t);return ''.join(f'<text x="0" y="-46.6" font-family="Georgia,\'Times New Roman\',serif" font-size="5" font-weight="bold" text-anchor="middle" fill="{G}" transform="rotate({f(a0+(a1-a0)*(i+.5)/n)})">{c}</text>' for i,c in enumerate(t))
    for q in(0,180):b+=arcbar(48.3,48+q,73+q,2.6,G)+word('GENEVE',78+q,107+q)+word('CALIBRE',119+q,156+q)+word('MANUFACTURE',163+q,222+q)
    finish(__file__,parts,b)
