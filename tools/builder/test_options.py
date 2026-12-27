"""python3 tools/builder/test_options.py out.png   Draws the sample watches with options that no real watch uses yet, in every view, to look at."""
import os,sys,shutil,tempfile,io;H=os.path.dirname(os.path.abspath(__file__));W=os.path.join(H,'..','..','watches');sys.path[:0]=[H,W]
import watch,kit,cairosvg
from PIL import Image
os.makedirs(W+'/998',exist_ok=True)
try:
    ims=[]
    for t in('options','options2','options3'):
        P=watch.make(W+'/998/model.py',f'{H}/tests/{t}.yaml');shutil.copy(f'{H}/tests/{t}.yaml',W+'/998/spec.yaml');watch.finish(W+'/998/model.py',P)
        ims.append(Image.open(io.BytesIO(cairosvg.svg2png(url=W+'/998/sheet.svg',output_width=1000,background_color='white'))).convert('RGB'))
finally:shutil.rmtree(W+'/998')
o=Image.new('RGB',(1000*len(ims),max(i.height for i in ims)),'white')
for i,m in enumerate(ims):o.paste(m,(1000*i,0))
o.save(sys.argv[1])
