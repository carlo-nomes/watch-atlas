# Zodiac Sea Wolf. Ring 146 units = 35 mm, so 1 mm = 4.17 units. 7.5 mm up to the ring = 31 units, 11 mm with the domed glass = 46 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#c0c3c5','#dcdee0','#9b9fa2';BZ='#b8b0aa';BR='#8d8062'
F=Front('095/front.svg')
out=table([(33,64),(60,58.5),(78,53.5),(83,52),(87,48)])
top=lin([(33,17),(56,16.2),(66,13),(77,7),(87,.5)]);bot=lin([(33,3),(52,2.6),(62,.6),(74,-3.4),(87,-7.5)])
ds=[33+54*i/14 for i in range(15)]
prof=[(d,top(d)) for d in ds]+[(d,bot(d)) for d in ds[::-1]]
parts=[body(circle(66),[(-28,-.6),(-10,0),(-1,2),(0,4)],ML,bottom=ML,bias=-24),
 body(circle(70),[(0,3),(0,17.5)],ML,bias=-20),
 body(circle(73),[(-1.5,17.5),(0,18.5),(0,26.5)],BR,cap=BR,knurl=92,layer=1),
 body(circle(72.4),[(0,26.5),(0,28),(-2.4,31)],BZ,cap=BZ,layer=1,s=1.3,bias=1),
 flat(F,(39,48),31),lift(flat(F,(49,83),30.5),4),
 body(circle(56),[(0,31),(-.4,38),(-3,42.5),(-10,45),(-26,46)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 dome(55.5,[(0,31),(-.4,38),(-2.6,42)]),
 turned_part(90,[(68,8),(76,8),(76.2,12.6),(77.4,13.5),(88.8,13.5),(90,12.2)],13,M,ML,ridges=22,rr=(77.4,88.8,13.5),ring=.8,bias=3)]
parts+=lugs(prof,38,out,ML,M,MD,crease=(0,14,15,29))
curve=smooth([(61,13),(68,12),(77,8.6),(86,3.8),(98,-4.4),(110,-14.4),(119,-23.4),(126,-31.4),(142,-52)])
b=Bracelet(curve,37.6,11,M,M,None,F,list(range(0,13))+list(range(17,30)),joints=(86,113.5));parts+=b.parts()
if __name__=='__main__':
    a=''
    for v in(-1,1):
        R=lambda x,y0,y1,w,f_,s=1.6,r=1:(lambda p,q:f'<rect x="{x}" y="{p:g}" width="{w}" height="{q-p:g}" rx="{r}" fill="{f_}" stroke="{INK}" stroke-width="{s}"/>')(*sorted((v*y0,v*y1)))
        a+=R(-38,58,86,76,MD,2)
        for x in(-37,13):a+=R(x,86,113,24,M,1.8)+R(x,114,146,24,M,1.8)
        a+=R(-13,82,98,26,MD)+R(-13,99,127,26,MD)+R(-13,128,146,26,MD)
        a+=R(-8,103,122,16,M,1,1)
    b_=C_(73,BR,1.8)+ticks(70.5,72.6,92,.9,INK)+C_(70,M,1.4)+C_(66,ML,1.6)+C_(64,'none',.8,c=MD)+C_(37,'#aeb2b5',1.2)
    b_+=''.join(f'<path d="M{x} {-f_}V{f_}" stroke="#a0a4a7" stroke-width=".8"/>' for x,f_ in((-27,20),(-18,28),(-9,32),(0,33),(9,32),(18,28),(27,20)))
    b_+=arcbar(52,-20,22,5,MD)+arcbar(43.5,-14,16,2.8,MD)+arcbar(52,140,100,3.4,MD)+arcbar(52,205,162,3.4,MD)+arcbar(52,302,254,3.4,MD)
    write_back(95,list(range(13,17))+list(range(30,37)),b_,F,before=a);sheet(95,parts)
