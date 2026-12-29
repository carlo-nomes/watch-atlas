"""Start a new watch folder.  python3 tools/new_watch.py "Maker" "Model" [year] [type]"""
import json,os,re,sys,unicodedata
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
brand,model=sys.argv[1],sys.argv[2];year=sys.argv[3] if len(sys.argv)>3 else '';typ=sys.argv[4] if len(sys.argv)>4 else 'everyday'
ids=sorted(int(d) for d in os.listdir(f'{R}/watches') if d.isdigit());n=int(sys.argv[5]) if len(sys.argv)>5 else ids[-1]+1   # optional fifth argument: a fixed number from backlog/candidates.csv
slug=re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',f'{brand} {model}').encode('ascii','ignore').decode().lower()).strip('-')
for i in ids:
    if json.load(open(f'{R}/watches/{i:03d}/watch.json'))['slug']==slug:sys.exit(f'{slug} already exists as {i:03d}. A second version needs its own model name, for example "Submariner Date".')
d=f'{R}/watches/{n:03d}';os.makedirs(d)
w=dict(id=n,status='draft',slug=slug,brand=brand,model=model,year=year,type=typ,tagline='',family='',collections=[],version='',drawn=dict(what='',when=''),real=dict(label='',source=1),summary='',identify=[],
 facts=dict(ring='',markers='',hands='',small_dials='',date='',crown_buttons=''),parts=[dict(name=r,text='',at=None) for _,g in json.load(open(f'{R}/vocab.json'))['parts'] for r in g],views=dict(back='',side='',basis=dict(back='',side='')),
 traits={},specs={},story='',note='The drawing shows ',lookalikes=[],also_similar=[],price=dict(low=0,high=0,state='',covers='',estimate=True,date='',link=''),photo=None,sources=[],
 review=dict(front='',views='',facts='',by='',date='',open=[]))
json.dump(w,open(f'{d}/watch.json','w'),ensure_ascii=False,indent=1)
open(f'{d}/front.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">\n<!-- dial centre at 100,140; case about 140 to 152 wide; band runs off the top and bottom -->\n</svg>\n')
print(f'Created watches/{n:03d} ({slug}). Next: tools/ADD_WATCH.md')
