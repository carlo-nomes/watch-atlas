"""Photo and drawing side by side, same scale, in one picture. So a reader sees at once what is off and only measures that.

python3 tools/builder/pair.py NNN pairs.json out.jpg
pairs.json, written by whoever drew the watch (sizes in photo pixels; `width` is the case without crown, `units` the same width in the drawing):
{"units": 146, "front": {"photo": "/path.jpg", "x": 512, "y": 498, "width": 640, "turn": 0},
 "back": {... x and y are the middle of the case ...}, "side": ["/path.jpg", ...], "turned": "/path of an angled photo that shows the crown side.jpg"}"""
import base64,json,os,sys
from io import BytesIO
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');n=f'{int(sys.argv[1]):03d}';P=json.load(open(sys.argv[2]));U=float(P['units']);S=640
def cut(q,half):
    """square of the photo, `half` drawing units to each side of the case centre"""
    im=Image.open(q['photo']).convert('RGB');k=float(q['width'])/U;x,y=float(q['x']),float(q['y'])
    if q.get('turn'):im=im.rotate(float(q['turn']),center=(x,y),resample=Image.BICUBIC,fillcolor='white')
    h=half*k;o=Image.new('RGB',(int(2*h),int(2*h)),'white');o.paste(im,(int(h-x),int(h-y)));return o.resize((S,S),Image.LANCZOS)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    def draw(f,x,y,w,h,W):
        d=base64.b64encode(open(f'{R}/watches/{n}/{f}','rb').read()).decode();vb=(200,280) if f!='sheet.svg' else None
        if vb is None:
            import re;vb=tuple(map(float,re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',open(f'{R}/watches/{n}/{f}').read()).groups()))
        k=W/w;pg.set_viewport_size({'width':int(W),'height':int(h*k)})
        pg.set_content(f'<body style="margin:0;background:#fff;overflow:hidden"><img style="position:absolute;left:{-x*k}px;top:{-y*k}px;width:{vb[0]*k}px;height:{vb[1]*k}px" src="data:image/svg+xml;base64,{d}">');pg.wait_for_timeout(120);return Image.open(BytesIO(pg.screenshot())).convert('RGB')
    rows=[]
    if P.get('front'):rows+=[[cut(P['front'],98),draw('front.svg',2,42,196,196,S)],[cut(P['front'],54),draw('front.svg',46,86,108,108,S)]]
    if P.get('back'):rows.append([cut(P['back'],98),draw('back.svg',2,42,196,196,S)])
    if P.get('side'):
        L=[]
        for f in P['side'][:1]:
            im=Image.open(f if isinstance(f,str) else f['photo']).convert('RGB');im.thumbnail((S,S));L.append(im)
        rows.append(L+[draw('sheet.svg',0,0,420,400,S)])
    if P.get('turned'):                       # angled photo next to both turned views (they are turned to show the crown side)
        t=P['turned'];im=Image.open(t if isinstance(t,str) else t['photo']).convert('RGB');im.thumbnail((S,S))
        rows.append([im,draw('sheet.svg',30,560,290,290,S),draw('sheet.svg',340,560,290,290,S)])
    b.close()
# two rows of pairs: front and dial above, back and sides below
W=S*4;H=[max(i.height for r in rows[k:k+2] for i in r) for k in range(0,len(rows),2)];o=Image.new('RGB',(W,sum(H)+8*len(H)),'#ff00ff');y=0
for k,h in zip(range(0,len(rows),2),H):
    x=0
    for r in rows[k:k+2]:
        for i in r:
            if x+i.width<=W:o.paste(i,(x,y));x+=S
    y+=h+8
o.save(sys.argv[3],quality=88);print(sys.argv[3],o.size)
