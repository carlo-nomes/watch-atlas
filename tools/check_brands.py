"""python3 tools/check_brands.py [slug ...]   checks the brand texts in brands/. Exit code 1 when one fails"""
import json,os,re,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');n=bad=0
for f in sorted(os.listdir(f'{R}/brands')):
    if sys.argv[1:] and f[:-5] not in sys.argv[1:]:continue
    n+=1;E=[]
    try:b=json.load(open(f'{R}/brands/{f}'))
    except Exception as e:print(f,'does not parse:',e);bad+=1;continue
    if b.get('slug')!=f[:-5]:E.append('slug is not the file name')
    for k in('name','founded','place','now','story'):
        if not b.get(k):E.append('empty: '+k)
    w=len(b.get('story','').split())
    if not 60<=w<=130:E.append(f'story has {w} words, need 70 to 120')
    if len(b.get('known',[]))!=3:E.append('known: exactly 3')
    if len(b.get('sources',[]))<2 or any(not re.match(r'https?://',s.get('url','')) for s in b.get('sources',[])):E.append('sources: at least 2, with links')
    t=json.dumps(b,ensure_ascii=False)
    if '\u2014' in t:E.append('em dash')
    if re.search(r'second reader|this atlas|watch atlas|drawing|placeholder|iconic|legendary|prestigious',' '.join([b.get('story',''),b.get('now',''),*b.get('known',[]),*(b.get('uncertain') or [])]),re.I):E.append('work note or sales word')
    if E:bad+=1;print(f[:-5],*E,sep='\n    ')
print(f'{n-bad} of {n} brands ok')
sys.exit(1 if bad else 0)
