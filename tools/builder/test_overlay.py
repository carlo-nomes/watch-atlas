"""python3 tools/builder/test_overlay.py   Makes a "photo" from a drawing (shifted, turned, stretched, blurred, noisy), then checks that the overlay
finds the watch, reports nothing on the same drawing, and finds two mistakes that were put in on purpose."""
import os,sys,re,subprocess,tempfile,numpy as np,cv2,cairosvg
H=os.path.dirname(os.path.abspath(__file__));F=os.path.join(H,'..','..','watches','119','front.svg');T=tempfile.mkdtemp();bad=0
def run(svg,photo):r=subprocess.run([sys.executable,H+'/overlay.py',svg,photo],capture_output=True,text=True);return r.stdout+r.stderr
def check(ok,what,out=''):
    global bad;bad+=not ok;print('ok ' if ok else 'BAD',what);print(out if not ok else '',end='')
# a real watch has no black outlines, so the photo is made without them
plain=re.sub(r'(fill="#[0-9a-f]{6}"[^>]*?) stroke="#15171c" stroke-width="[\d.]+"',r'\1',open(F).read())
im=cv2.imdecode(np.frombuffer(cairosvg.svg2png(bytestring=plain.encode(),output_width=900,background_color='#40464c'),np.uint8),1)
M=cv2.getRotationMatrix2D((450,630),1.5,1.05);M[:,2]+=(70,-35);im=cv2.warpAffine(im,M,(1100,1240),borderValue=(76,70,64));im=cv2.GaussianBlur(im,(0,0),1.2).astype(float)
cv2.imwrite(T+'/p.png',np.clip(im+np.random.default_rng(0).normal(0,4,im.shape),0,255).astype(np.uint8))
o=run(F,T+'/p.png');k=float(re.search(r'unit = ([\d.]+)',o)[1]);a=float(re.search(r'turned (-?[\d.]+)',o)[1])
check(abs(k-4.5*1.05)<.03 and abs(a+1.5)<.2,f'finds size and turn: {k} (4.73), {a} (-1.5)',o)
part=o[o.index('DRAWN EDGES'):o.index('PHOTO EDGES')];off=[l for l in part.split('\n') if '% off' in l]
check(not off,'reports no difference on the same drawing',part)
s=open(F).read();n=s.count('r="3.9"')
b=s.replace('r="55" ','r="53" ');assert b!=s;open(T+'/b.svg','w').write(b);o=run(T+'/b.svg',T+'/p.png');l=[l for l in o.split('\n') if '% off' in l and '(106 x 106)' in l]
check(bool(l) and 1.6<=float(re.search(r'most: \+([\d.]+)',l[0])[1])<=2.4,'finds a dial edge that is 2 units too small',o)
# the ring without its second bar, at 3
g=next(x for x in re.findall(r'<g data-part="ring-scale">.*?</g>',s) if 'stroke-width="2.8"' in x);c=re.sub(r'(d="M[^M]+)M[^M]+',r'\1',g);assert c!=g;b=s.replace(g,c)
open(T+'/c.svg','w').write(b);o=run(T+'/c.svg',T+'/p.png');miss=o[o.index('PHOTO EDGES'):]
check('towards 3' in miss,'finds a bar on the ring that was left out',miss)
sys.exit(bool(bad))
