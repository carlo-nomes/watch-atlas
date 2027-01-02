"""Quality gate. python3 tools/check.py [29 30 ...]  (no numbers = all). Exit code 1 when a watch fails."""
import json,os,re,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));V=json.load(open(f'{R}/vocab.json'))
ONE=['case_shape','case_colour','material','dial_colour','display','ring','markers','hands','band','band_colour','movement']
SPEC=['width_mm','thickness_mm','lug_to_lug_mm','water_resistance_m','movement','reference','made','glass','weight_g']
ids={int(d) for d in os.listdir(f'{R}/watches') if d.isdigit()}
def check(n):
    E=[];d=f'{R}/watches/{n:03d}'
    try:w=json.load(open(f'{d}/watch.json'))
    except Exception as e:return [f'watch.json does not parse: {e}']
    page=w.get('status')=='page'                                        # facts are done, the drawing is still to come: the site shows a placeholder
    if page and not os.path.exists(f'{d}/refs.json'):E.append('missing refs.json (photo links for the drawing)')
    elif page:
        try:
            if not json.load(open(f'{d}/refs.json')).get('front'):E.append('refs.json: no front photo')
        except Exception as e:E.append(f'refs.json does not parse: {e}')
    for f in() if page else('front.svg','back.svg','model.py'):
        if not os.path.exists(f'{d}/{f}'):E.append(f'missing {f}')
    if os.path.exists(f'{d}/turn.svg'):                                # the page shows turn.svg, so it must be made from the files as they are now
        from turn import stamp
        m=re.search(r'data-src="(\w+)"',open(f'{d}/turn.svg').read(3000))
        if m and m[1]!=stamp(d):E.append(f'turn.svg is out of date: run python3 tools/turn.py {n}')
    if os.path.exists(f'{d}/model.glb'):                               # the same for the 3D file
        from turn import stamp
        m=re.search(rb'"src":"(\w+)"',open(f'{d}/model.glb','rb').read(60000))
        if not m or m[1].decode()!=stamp(d):E.append(f'model.glb is out of date: run python3 tools/model3d.py {n}, and look at every side')
    if w.get('type') not in V['type']:E.append('type not in vocab')
    t=w.get('traits') or {}
    for k in ONE:
        if t.get(k) not in V[k]:E.append(f'traits.{k}: {t.get(k)!r} is not in vocab.json')
    if str(t.get('small_dials')) not in V['small_dials']:E.append('traits.small_dials must be 0 to 4')
    if not isinstance(t.get('features'),list) or any(x not in V['features'] for x in t.get('features',[])):E.append('traits.features: list of words from vocab.json')
    if not t.get('country'):E.append('traits.country missing')
    if any(c not in V['collections'] for c in w.get('collections',[])):E.append('collections: only words from vocab.json')
    P=w.get('parts',[]);rows=[r for _,g in V['parts'] for r in g]          # the same basic rows in the same order on every page; a special part follows the row it belongs to
    if [p.get('name') for p in P if 'of' not in p]!=rows:E.append('parts: every basic row of vocab.json once, in that order ("None." where the watch has none)')
    if any(p.get('of',p.get('name')) not in rows for p in P) or [rows.index(p.get('of',p['name'])) for p in P if p.get('of',p['name']) in rows]!=sorted(rows.index(p.get('of',p['name'])) for p in P if p.get('of',p['name']) in rows):E.append('parts: a special part names its basic row in "of" and stands right after it')
    if len({p.get('name') for p in P})!=len(P):E.append('parts: two parts share a name')
    if P and any(P[i].get('of') and P[i]['of'] not in(P[i-1].get('of'),P[i-1]['name']) for i in range(len(P))):E.append('parts: a special part comes after its basic row, not before')
    at=[p for p in P if p.get('at')]
    if len(at)<8 and not page:E.append(f'only {len(at)} parts have a position (at), need 8')
    for p in at:
        if not(isinstance(p['at'],list) and len(p['at'])==2 and 0<=p['at'][0]<=200 and 0<=p['at'][1]<=280):E.append(f'part {p["name"]}: at must be [x,y] inside 200 x 280')
    if any(not p.get('text') for p in P):E.append('a part has no text')
    S=w.get('sources',[]);ns=len(S)
    if ns<2 or any(not str(s.get('url','')).startswith('http') or not s.get('title') for s in S):E.append('need at least 2 sources, each with title and url')
    sp=w.get('specs',{})
    for k,v in sp.items():
        if k not in SPEC:E.append(f'specs.{k} is not a known spec');continue
        if not(isinstance(v,dict) and 'v' in v and (v.get('src')=='est' or (isinstance(v.get('src'),int) and 1<=v['src']<=ns))):E.append(f'specs.{k} must be {{"v": value, "src": source number or "est"}}')
    if 'width_mm' not in sp:E.append('specs.width_mm missing')
    words=len(re.findall(r"[\w’'-]+",w.get('story','')))
    if not 80<=words<=150:E.append(f'story has {words} words, need 80 to 150')
    if not re.match(r'The drawing shows .+\.$',w.get('note','')) or len(w['note'])>420:E.append('note: one to three sentences on the version, starting with "The drawing shows"')
    real=w.get('real') or {}
    if not real.get('label') or len(real['label'])>34 or not(isinstance(real.get('source'),int) and 1<=real['source']<=ns):E.append('real: {"label": reference in at most 34 signs, "source": number of the source that shows the real watch}')
    p=w.get('price',{});lo,hi=p.get('low'),p.get('high')
    if p.get('state') not in('new','used','both','auction','none'):E.append('price.state: new, used, both, auction or none')
    elif p['state']!='none' and not(isinstance(lo,int) and lo>0 and (hi is None or isinstance(hi,int) and hi>=lo)):E.append('price: low and high are whole euros (no high when the price is open-ended)')
    if not p.get('covers') or not re.fullmatch(r'\d{4}-\d\d',str(p.get('date'))):E.append('price: covers and date (YYYY-MM) are needed')
    txt=json.dumps(w,ensure_ascii=False)
    if '—' in txt:E.append('no em dashes in text')
    if len(w.get('identify',[]))!=3:E.append('identify needs exactly 3 points')
    L=w.get('lookalikes',[])
    if not 1<=len(L)<=8:E.append('lookalikes: 1 to 8')
    for l in L:
        if l.get('id') not in ids or l.get('id')==n or not l.get('differs'):E.append(f'lookalike {l.get("id")}: must be another watch in the set, with "differs"')
    ph=w.get('photo')
    if ph and not ph.get('licence_checked'):E.append('photo licence not checked')
    if ph and not os.path.exists(f'{d}/{ph["file"]}'):E.append('photo file missing')
    r=w.get('review',{})
    for k in('front','views','facts','by','date'):
        if not r.get(k):E.append(f'review.{k} empty')
    brand=[b.lower() for b in re.findall(r'[A-Za-zÀ-ÿ]{4,}',w['brand'])]
    for f in('front.svg','back.svg'):
        if os.path.exists(f'{d}/{f}'):
            for x in re.findall(r'>([^<>]+)<',open(f'{d}/{f}').read()):
                if any(b in x.lower() for b in brand):E.append(f'{f} contains the name "{x.strip()}"')
    return E
if __name__=='__main__':
    draft=lambda n:json.load(open(f'{R}/watches/{n:03d}/watch.json')).get('status')=='draft' or 'dropped' in json.load(open(f'{R}/watches/{n:03d}/watch.json'))
    ns=[int(a) for a in sys.argv[1:]] or sorted(n for n in ids if not draft(n));bad=0   # without numbers: every watch that is not a draft
    for n in ns:
        E=check(n);bad+=bool(E);print(f'{n:03d}','ok' if not E else '\n    '+'\n    '.join(E))
    print(f'{len(ns)-bad} of {len(ns)} pass');sys.exit(1 if bad else 0)
