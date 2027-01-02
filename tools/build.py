"""Builds the website into docs/ from watches/, groups/, vocab.json and site/.  python3 tools/build.py"""
import collections,json,os,re,shutil,sys,unicodedata
from placeholder import placeholder
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=f'{R}/docs' if '--pack' not in sys.argv else os.path.join(os.path.dirname(R),'pv')
V=json.load(open(f'{R}/vocab.json'))
def clean(d):
    if os.path.exists(d):shutil.rmtree(d)
    os.makedirs(d)
def prefix(svg,p):
    svg=re.sub(r'\bid="',f'id="{p}',svg);svg=re.sub(r'url\(#',f'url(#{p}',svg);return re.sub(r'href="#',f'href="#{p}',svg)
# Visitors read the site. How a watch was drawn, checked and filed stays in the repository.
INTERNAL=re.compile(r"third person|second read|\btagg?e?d?\b|has no word|the page (now|does not)|this page showed|was not checked|coordinat|drawer|overlay|vocab",re.I)
def public(w):
    """what a visitor gets: no work notes, no status. Of the review only the points that say something about the watch itself"""
    p={k:v for k,v in w.items() if k not in('review','status','refs','brands','placeholder','d3')};p['uncertain']=[t for t in w.get('review',{}).get('open') or [] if not INTERNAL.search(t)]
    return p
def main():
    clean(OUT);os.makedirs(f'{OUT}/data/w');open(f'{OUT}/.nojekyll','w').write('')
    shutil.copytree(f'{R}/site',OUT,dirs_exist_ok=True)
    W=[]
    for d in sorted(os.listdir(f'{R}/watches')):
        if not d.isdigit():continue
        w=json.load(open(f'{R}/watches/{d}/watch.json'))
        if w.get('status')=='draft' or 'dropped' in w:continue   # being made; not on the site yet
        src=f'{R}/watches/{d}';dst=f'{OUT}/img/{w["slug"]}';os.makedirs(dst)
        w['placeholder']=w.get('status')=='page'                         # facts are done, the drawing is still to come
        if w['placeholder']:open(f'{dst}/front.svg','w').write(placeholder(w['traits']))
        else:shutil.copy(f'{src}/front.svg',dst)
        w['turn']=not w['placeholder'] and os.path.exists(f'{src}/turn.svg')
        if w['turn']:open(f'{dst}/turn.svg','w').write(prefix(open(f'{src}/turn.svg').read(),f'w{w["id"]}_'))
        w['d3']=not w['placeholder'] and '--pack' not in sys.argv and os.path.exists(f'{src}/model.glb')     # a 3D file, made by tools/model3d.py
        if w['d3']:shutil.copy(f'{src}/model.glb',dst)
        if w.get('photo'):shutil.copy(f'{src}/{w["photo"]["file"]}',f'{dst}/photo.jpg')
        W.append(w)
    by={w['id']:w for w in W};G=[]
    def add(section,slug,name,text,ids,kind='trait',order=False):
        ids=[i for i in ids if i in by]
        if ids:G.append(dict(slug=slug,kind=kind,section=section,name=name,text=text,ids=ids if order else sorted(ids)))
    for f in sorted(os.listdir(f'{R}/groups')):
        g=json.load(open(f'{R}/groups/{f}'))
        add('Lists' if g['kind']=='list' else 'Collections',g['slug'],g['name'],g.get('text',''),g['watches'],g['kind'],g['kind']=='list')
    rank={i:n for n,i in enumerate(next((g['ids'] for g in G if g['slug']=='top-100'),[]),1)}
    T=lambda w,k:(w.get('traits') or {}).get(k)
    for k,n in V['collections'].items():add('Collections','c-'+k,n,'',[w['id'] for w in W if k in w.get('collections',[])],'collection')
    for k,n in V['type'].items():add('Type','type-'+k,n,'',[w['id'] for w in W if w['type']==k])
    slug=lambda t:re.sub(r'[^a-z0-9]+','-',t.lower().replace('ö','o').replace('é','e').replace('è','e')).strip('-')
    alias={'TAG Heuer':['Heuer'],'Casio G-Shock':['Casio'],'Omega × Swatch':['Omega','Swatch']};brands={}      # names on a dial that belong with another brand
    for w in W:
        w['brands']=alias.get(w['brand'],[w['brand']])
        for b in w['brands']:brands.setdefault(b,[]).append(w)
    plain=lambda t:unicodedata.normalize('NFD',t).encode('ascii','ignore').decode().lower()
    for b in sorted(brands,key=plain):
        L=brands[b];Y=sorted(int(re.search(r'\d{4}',str(w['year'])).group()) for w in L);C=[c for c,_ in collections.Counter(w['traits'].get('country') for w in L if w['traits'].get('country')).most_common()]
        bs=re.sub(r'[^a-z0-9]+','-',plain(b)).strip('-');bf=f'{R}/brands/{bs}.json';info=json.load(open(bf)) if os.path.exists(bf) else {}
        if info:info['known']=[t.rstrip('.') for t in info['known']]
        if info:os.makedirs(f'{OUT}/data/b',exist_ok=True);json.dump({k:info.get(k) for k in('founded','founded_note','founder','place','now','story','known','sources','uncertain')},open(f'{OUT}/data/b/{bs}.json','w'),ensure_ascii=False)
        G.append(dict(slug='maker-'+re.sub(r'[^a-z0-9]+','-',plain(b)).strip('-'),kind='brand',section='Brands',**({'info':1,'founded':info.get('founded','')} if info else {}),name={'Heuer':'Heuer and TAG Heuer'}.get(b,b),text='',country=' and '.join(C),years=[Y[0],Y[-1]],letter=plain(b)[0].upper(),ids=[w['id'] for w in sorted(L,key=lambda w:(rank.get(w['id'],999),w['id']))]))
    dec=lambda y:'Before 1930' if y<1930 else 'Since 2010' if y>=2010 else f'{y//10*10}s'
    yr=lambda w:int(re.search(r'\d{4}',str(w['year'])).group())
    for n in ['Before 1930']+[f'{y}s' for y in range(1930,2010,10)]+['Since 2010']:add('Decade','decade-'+slug(n),n,'',[w['id'] for w in W if dec(yr(w))==n])
    for c in sorted({T(w,'country') for w in W if T(w,'country')}):add('Country','country-'+slug(c),c,'',[w['id'] for w in W if T(w,'country')==c])
    for sec,key in(('Case shape','case_shape'),('Ring','ring'),('Hour markers','markers'),('Band','band'),('Movement','movement')):
        for k,n in V[key].items():add(sec,f'{key.replace("_","-")}-{k}',n.split(' (')[0],'',[w['id'] for w in W if T(w,key)==k])
    for k,n in V['features'].items():
        ids=[w['id'] for w in W if k in (T(w,'features') or [])]
        if len(ids)>2:add('Feature','feature-'+k,n,'',ids)
    for f in sorted({w.get('family') for w in W if w.get('family')}):
        ids=[w['id'] for w in W if w.get('family')==f]
        if len(ids)>1:add('Families','family-'+f,{'g-shock':'G-Shock'}.get(f,f.replace('-',' ').title())+' family','Versions and descendants of one model line.',ids,'family')
    slugs=[g['slug'] for g in G];assert len(slugs)==len(set(slugs)),'two groups share a slug'
    lab=lambda k,v:V[k].get(str(v),'').split(' (')[0] if v is not None else ''
    idx=[]
    for w in W:
        t=w.get('traits') or {}
        hay=' '.join([w['brand'],w['model'],str(w['year']),V['type'][w['type']],w['tagline'],w['summary'],w['note'],w.get('version','')]+[str(x) for x in w['facts'].values()]+[p['name']+' '+p['text'] for p in w['parts']]+[lab(k,t.get(k)) for k in('case_shape','dial_colour','ring','markers','hands','band','movement')]+[V['features'].get(x,'') for x in t.get('features',[])]+[t.get('country','')]+w.get('identify',[]))
        idx.append(dict(id=w['id'],slug=w['slug'],brand=w['brand'],model=w['model'],year=w['year'],y=yr(w),type=w['type'],tagline=w['tagline'],real=[w['real']['label'],w['sources'][w['real']['source']-1]['url'],*([1] if w['real'].get('probably') else [])],rank=rank.get(w['id']),**({'ph':1} if w['placeholder'] else {}),**({'d3':1} if w['d3'] else {}),traits=t,look=[l['id'] for l in w.get('lookalikes',[])],credit=[w['photo']['by'],w['photo']['licence'],w['photo']['url']] if w.get('photo') else None,hay=hay.lower()))
        json.dump(public(w),open(f'{OUT}/data/w/{w["slug"]}.json','w'),ensure_ascii=False)
    open(f'{OUT}/data/watches.json','w').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in idx)+'\n]')
    open(f'{OUT}/data/groups.json','w').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in G)+'\n]')
    json.dump(V,open(f'{OUT}/data/vocab.json','w'),ensure_ascii=False)
    if '--pack' in sys.argv:  # few files: for a preview where every file has to be listed by hand
        import base64
        os.makedirs(f'{OUT}/b');fr={}
        for w in W:
            d=f'{OUT}/img/{w["slug"]}';fr[w['id']]=open(f'{d}/front.svg').read()
            ph='data:image/jpeg;base64,'+base64.b64encode(open(f'{d}/photo.jpg','rb').read()).decode() if w.get('photo') else ''
            json.dump(dict(w=public(w),turn=open(f'{d}/turn.svg').read() if w['turn'] else '',photo=ph),open(f'{OUT}/b/{w["id"]}.json','w'),ensure_ascii=False)
        json.dump(fr,open(f'{OUT}/fronts.json','w'),ensure_ascii=False)
        shutil.rmtree(f'{OUT}/img');shutil.rmtree(f'{OUT}/data/w');os.remove(f'{OUT}/.nojekyll');os.path.exists(f'{OUT}/CNAME') and os.remove(f'{OUT}/CNAME')
        h=open(f'{OUT}/index.html').read();open(f'{OUT}/index.html','w').write(h.replace('<script type="module" src="app.js">','<script>window.ATLAS_PACKED=true</script>\n<script type="module" src="app.js">'))
    n=sum(len(f) for _,_,f in os.walk(OUT));b=sum(os.path.getsize(os.path.join(p,x)) for p,_,f in os.walk(OUT) for x in f)
    print(f'{len(W)} watches, {len(G)} groups, {n} files, {b/1e6:.1f} MB -> docs/')
if __name__=='__main__':main()
