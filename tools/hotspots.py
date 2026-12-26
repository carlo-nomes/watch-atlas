"""python3 tools/hotspots.py 29  -> watches/029/hotspots.png : the front drawing with a numbered dot on every part position."""
import json,os,sys,io,cairosvg
from PIL import Image,ImageDraw
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for a in sys.argv[1:]:
    d=f'{R}/watches/{int(a):03d}';w=json.load(open(f'{d}/watch.json'));k=5
    im=Image.open(io.BytesIO(cairosvg.svg2png(url=f'{d}/front.svg',output_width=200*k,output_height=280*k,background_color='white'))).convert('RGB');D=ImageDraw.Draw(im)
    for i,p in enumerate(w['parts'],1):
        if p.get('at'):
            x,y=p['at'][0]*k,p['at'][1]*k;D.ellipse((x-15,y-15,x+15,y+15),fill=(215,30,30),outline='white',width=2);D.text((x,y),str(i),fill='white',anchor='mm',font_size=17)
    side=Image.new('RGB',(420,280*k),'white');S=ImageDraw.Draw(side)
    for i,p in enumerate(w['parts'],1):S.text((10,10+i*30),f'{i}. {p["name"]}'+('' if p.get('at') else '  (no position)'),fill='black',font_size=20)
    o=Image.new('RGB',(200*k+420,280*k),'white');o.paste(im,(0,0));o.paste(side,(200*k,0));o.save(f'{d}/hotspots.png');print(f'{d}/hotspots.png')
