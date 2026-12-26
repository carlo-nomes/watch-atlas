# Hublot Big Bang Unico 45 mm. Case 148 units = 45 mm, so 1 mm = 3.29 units. About 15.5 mm = 51 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"061"))
from parts61 import *
from math import sqrt
K1,K2,K3,K4='#46484e','#33353a','#1d1e21','#2a2b2f';GO,GOL,GOD='#c9a55a','#dcbf7c','#a8863f'
F=Front('066/front.svg')
B=lambda k=0:[(-47-k*0+k,-62),(47-k,-62),(58-k,-40),(58-k,40),(47-k,62),(-47+k,62),(-58+k,40),(-58+k,-40)]
xo=plin([(0,58),(40,58),(72,42),(76,37.5)])
def earhole(V):
    if V.v[0]>-.05:return ''
    g=lambda y0,y1,z0,z1,c:path(pd([V.pr(-74.2,y,z) for y,z in((y0,z0),(y1,z0),(y1,z1),(y0,z1))]),c,1.1)
    return g(-15,15,14,25,K3)
def scr(V):
    o=''
    for h in(-1,1):
        for v in(-1,1):o+=spot((h*xo(66),v*66,17),2.7,h,V,20,'#8b8d92')
    return o
parts=[body(circle(60),[(-10,0),(-4,1),(0,3.5)],K2,bottom=K2,bias=-24),
 solid([(B(),3),(B(),13)],K1,None,1.4,bias=-3),solid([(B(1.5),13),(B(1.5),22)],K3,None,1.2,bias=-2),solid([(B(),22),(B(),33)],K1,K2,1.4,bias=-1),
 body(circle(63),[(0,32),(0,38)],K3,layer=1,s=1.2),
 body(circle(67),[(-1.2,37),(0,38),(0,45.5),(-1.6,47)],GO,cap=GO,layer=1),
 flat(F,[0]+list(range(19,len(F.kids))),47),
 body(circle(56),[(0,46.8),(-.8,50.4),(-4,51)],GL,s=1.1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(68,6),(77,6),(77,12.5),(88,12.5),(89.4,11)],19.5,K1,K1,ridges=12,rr=(77,88,12.5),bias=6,lw=1.2,ring=.75),
 free(scr,(0,0,60),SIDES+('turned30','turned50'),2)]
for a in(62,118):parts.append(turned_part(a,[(58,5.5),(78,5.5),(78,9.5),(86.6,9.5),(88,8.2)],19.5,K1,K1,bias=4,ring=.7))
for h in(-1,1):
    E_=[(h*56,-41.4),(h*74,-29),(h*74,29),(h*56,41.4)]
    parts.append(solid([(E_,9),(E_,29)],K4,K1,1.4,bias=1,extra=earhole if h<0 else None))
for z0,z1,c,dx in((3,13,K1,0),(13,22,K3,1.5),(22,33,K1,0)):
    s0=lambda d,z:z-max(0,d-60)*.26
    pr=[(56,z1),(62,s0(62,z1)),(76-dx,s0(76,z1)),(76-dx,s0(76,z0)*1),(62,z0),(56,z0)]
    parts+=lugs(pr,31,lambda d,dx=dx:xo(d)-dx,K2 if z1==33 else c,c,K3,s=1.3)
curve=smooth([(60,31.5),(70,30.5),(80,27.5),(89,22.5),(98,16),(107,8),(116,-1.6),(126,-14)])
parts+=Band(curve,31,13,'#222326','#17181a','#3a3b3f',F,[1,2]).parts()
if __name__=='__main__':
    a=''
    for v in(1,-1):a+=P(f'M69 {f(140+v*74)}H131V{f(140+v*144)}H69Z','#2c2d31',1.8)
    a+='<g transform="translate(200 0) scale(-1 1)"></g>'
    case='M58 68Q59 64 63 64H137Q141 64 142 68L158 100V180L142 212Q141 216 137 216H63Q59 216 58 212L42 180V100Z'
    for v in(1,-1):
        a+=f'<g transform="translate(100 140) scale(-1 {v}) rotate(62)"><rect x="-5.5" y="-80" width="11" height="14" fill="#222326" stroke="{INK}" stroke-width="1"/><rect x="-9.5" y="-88" width="19" height="11" rx="3" fill="{K1}" stroke="{INK}" stroke-width="1.8"/></g>'
    a+=f'<rect x="22" y="134" width="8" height="12" fill="#222326" stroke="{INK}" stroke-width="1.2"/><rect x="11" y="127.5" width="12" height="25" rx="2" fill="{K1}" stroke="{INK}" stroke-width="1.8"/>'+P('M12 132H22M12 137H22M12 143H22M12 148H22','none',1.3)
    a+=P('M42 98.5L26 111V169L42 181.5ZM158 98.5L174 111V169L158 181.5Z',K1,1.6)+P(case,'#26272b',2)
    a+=P('M61 78H139M61 202H139','none',1,'#5b5d64')+bars_([(90,110,71),(90,110,209)],'#6d6f76',2)
    for x in(31,169):
        for y in(116.5,163.5):a+=screw(x,y,2.8,60,'#8b8d92',.9)
    a+=C(63.5,'#1f2023',1.3)
    for i in range(6):
        x,y=pol(56.5,60*i);a+=screw(x,y,4.4,35+30*i,'#8b8d92',1)
    for s,e in((15,46),(75,105),(135,166),(194,225),(255,285),(314,345)):a+=arcbar(56.5,s,e,3,'#6d6f76')
    a+=C(48,'#77797e',1.2)+C(45.8,'#4c4d51',1)
    wx,wy=100,115.5
    a+=C(16.4,'#b9bbbf',1,x=wx,y=wy)+C(15.2,'none',1.4,'#77797e',x=wx,y=wy,more='stroke-dasharray="1 1"')+P(''.join(f'M{f(wx+4*sin(D(k)))} {f(wy-4*cos(D(k)))}L{f(wx+12.6*sin(D(k+18)))} {f(wy-12.6*cos(D(k+18)))}A12.6 12.6 0 0 1 {f(wx+12.6*sin(D(k+42)))} {f(wy-12.6*cos(D(k+42)))}Z' for k in range(0,360,60)),'#5a4438',.7)
    for x,y,r in((74,130,6.6),(68.5,141,6.6)):a+=C(r,'#b9bbbf',.9,x=x,y=y)+C(r-1.2,'none',1.2,'#77797e',x=x,y=y,more='stroke-dasharray="1 .9"')+screw(x,y,3,30,'#8b8d92',.7)
    a+=C(8.6,'#8b8d92',.9,x=132,y=141)+P('M132 141L125.5 135M132 141L139.6 137M132 141L133 149.4','none',1.6,'#33353a')+C(9,'#6b6d72',.9,x=117,y=165)+C(5.4,'none',1.4,'#c79a45',x=117,y=165)
    for x,y in((85.6,129.6),(82.6,158.6),(126,140),(121,150)):a+=C(1.7,'#a8386b',.6,x=x,y=y)
    # winding weight: a frame with open windows
    a+=P('M56.8 156.5A46 46 0 0 0 143 124.5L118 122.5A25 25 0 0 0 82 128ZM70.4 161L82.5 147A17.6 17.6 0 0 0 96 157.2L100 176.8A37 37 0 0 1 70.4 161ZM108 157A17.6 17.6 0 0 0 117.8 141L136.8 141A37 37 0 0 1 112 175Z','#5d5f64',1.1,INK,'fill-rule="evenodd" fill-opacity=".96"')
    a+=C(16.6,'#c9cbce',1.2)+C(13.4,'none',.8,'#77797e')+C(8.6,'#dcdee0',.9)+C(2.4,'#33353a',.7)
    for i in range(6):
        x,y=pol(14.8,30+60*i);a+=C(1.1,'#4c4d51',.3,x=x,y=y)
    a+=C(45.8,'none',1)
    back(66,'',a)
    info(66,basis=dict(back='photo',side='photo'),thickness_mm=15.5,width_mm=45,
     back='A black ring with six slotted screws around a large window. It shows a dark movement with a wide open winding weight, a bright round hub and a big spoked wheel at the top. Lettering is shown as bars.',
     side='Thick and built in layers, like a sandwich: black ceramic, a darker middle, black ceramic, then the gold ring. Two round pushers and a thick ridged crown stick out on the right. The ear on the left has a sunken panel. About 15.5 mm thick, as listed for a sister version with the same case.',
     sources=[dict(title='European Watch Company, Big Bang Unico 45 mm ceramic 411.CX.1189',url='https://www.europeanwatch.com/watch/hublot-411cx1189vrusb16-unico-usain-bolt-ceramic-black-skeleton-l-66936')],front_corrected='')
    sheet(66,parts)
