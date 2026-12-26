# Corrects the front of 031 after the photos: wide six-sided middle links, ring and dial slightly larger.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from extra import *
src=os.path.join(HERE,'031/front.orig.svg')
if not os.path.exists(src):open(src,'w').write(open(os.path.join(HERE,'031/front.svg')).read())
t=open(src).read()
F=Front('031/front.orig.svg')
half=lambda d:50-(d-90)*.05
G,GL,GD,LN='#d9ae62','#ecc985','#b98a43','#94692e'
o=''
for k in range(3):
    a,b=90+25*k,90+25*(k+1);o+=poly([(100-half(a),140-a),(100+half(a),140-a),(100+half(b),140-b),(100-half(b),140-b)],G,1.6)
hexa=lambda d:[(100-34,140-d),(100-25,140-d-8),(125,140-d-8),(134,140-d),(125,140-d+8),(75,140-d+8)]
for k in(1,2):o+=poly(hexa(90+25*k),GL,1.3)
band=f'<g>{o}</g>';h0=poly(hexa(90),GL,1.3)
def x(i):return re.sub(r' xmlns(:\w+)?="[^"]*"','',ET.tostring(F.kids[i],encoding='unicode'))
g=lambda s,a,b:f'<g transform="translate({f(100*(1-s))} {f(140*(1-s))}) scale({s})">'+''.join(x(i) for i in range(a,b+1))+'</g>'
flip='matrix(1 0 0 -1 0 280)'
K=[band,f'<g transform="{flip}">{band}</g>']+[f'<g transform="translate(0 {f(140*(1-.77))}) scale(1 .77)">{x(i)}</g>' for i in(2,3,4)]+[x(i) for i in range(5,11)]+[f'<g>{h0}<g transform="{flip}">{h0}</g></g>',g(1.035,11,13),g(1.06,14,46),x(47)+x(48),g(1.06,49,54)]
K[-2]='<g>'+K[-2]+'</g>'
open(os.path.join(HERE,'031/front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280">'+'\n'.join(K)+'</svg>')
