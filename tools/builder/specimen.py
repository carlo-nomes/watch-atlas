"""python3 tools/builder/specimen.py out.png   One sample of every hand shape and figure style, to look at."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build import build,svg
import cairosvg,io
from PIL import Image
C=dict(k='#26272c',l='#f1e9cc',s='#d6d9db');ln=['ink',.6]
base=dict(watch=0,mm=3.7,colours=C)
def H(**k):
    h=dict(fill='s',line=ln,tail=0);h.update(k);a=dict(h,length=32);b=dict(h,length=48)
    if 'widest_at' in k:a['widest_at']=k['widest_at']*.67
    if k['shape']=='pencil':a['shoulder'],b['shoulder']=27,43
    return dict({'from':'sample'},time='10:09',seconds='none',order=['hour','minute'],hour=a,minute=b,hub=[dict(r=3,fill='s',line=ln)])
def N(style,face,**k):
    m=dict(shape='numeral',style=style,facing=face,at=47,height=9,fill='k');m.update(dict(four='IIII',thick=1.6,thin=.5,serif=2.8) if style=='roman' else dict(width=10,weight='normal',stroke=0));m.update(k)
    return {'from':'sample','each':m,'except':'none'}
strip=lambda **k:dict(fill='l',ends='square',**k)
T=[(H(shape='baton',ends='square',width=3,tail=8),N('sans','upright')),(H(shape='baton',ends='round',start=4,width=3.4,neck=dict(to=6,width=1.2)),N('sans','out')),
 (H(shape='pencil',width=4,base_width=4),N('sans','readable')),(H(shape='dauphine',width=6,widest_at=9,base_width=2,tip_width=.2,tail=7,tail_width=.6),N('serif','upright',weight='bold')),
 (H(shape='sword',width=5,widest_at=38,base_width=2,tip_width=.2),N('roman','out')),(H(shape='leaf',start=2,width=4,widest_at=22,base_width=1,tip_width=.3),N('roman','upright',four='IV'))]
im=Image.new('RGB',(1500,1040),'white')
for i,(h,m) in enumerate(T):
    B=build(dict(base,hands=h,markers=m));p=cairosvg.svg2png(svg([(None,'<circle cx="100" cy="140" r="58" fill="#fff" stroke="#15171c"/>')]+B['markers']+B['hands']).encode(),output_width=860)
    q=Image.open(io.BytesIO(p)).convert('RGBA').crop((170,340,690,860));im.paste(q.resize((500,500)),(i%3*500,i//3*520),q.resize((500,500)))
im.save(sys.argv[1])
