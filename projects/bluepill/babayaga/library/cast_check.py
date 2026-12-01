import re,json,collections
SC='../SCRIPT-B-draft2.md'
beat=None; rows=[]; cur={}
for l in open(SC):
    m=re.match(r'\*\*(B-\d+)\*\*',l)
    if m: beat=m.group(1); cur[beat]={}
    s=l.strip()
    if beat and s.startswith('- state:'): cur[beat]['state']=s.split('state:',1)[1].strip()
    if beat and s.startswith('- shot:'): cur[beat]['shot']=s.split('shot:',1)[1].strip()
# (regex on state-name, card id)
CH=[(r"^Baba Yaga (arriving in the mortar|at the gate in the mortar|in the mortar|driving in|rides in|arrives at the gate)|^Baba Yaga arriving$",'baba_yaga_mortar'),(r'^Baba Yaga','baba_yaga'),
(r"^Vasilisa'?s? mother",'vasilisas_mother'),(r'^Vasilisa','vasilisa'),(r'^the doll','doll'),(r'^Stepmother of tale 2','stepmother_tale2'),(r'^Stepmother','stepmother'),
(r'^Stepsister A','stepsister_a'),(r'^Stepsister B','stepsister_b'),(r'^as silhouettes|^Stepsister A and Stepsister B now ash','PROMPT:silhouettes/ash (no card)'),
(r'^White Rider','white_rider'),(r'^Red Rider','red_rider'),(r'^Black Rider','black_rider'),(r'^the Hands','hands_three_pairs'),(r'^Girl of tale 2','girl_tale2'),
(r'^Real aunt','real_aunt'),(r'^Servant maid','servant_maid'),(r'^Cat','cat'),(r'^(two )?dogs','dogs_pair'),(r'^The Gate','tale2_gate'),(r'^Birch','birch'),
(r'^(unseen|small|at the edge)$','PROMPT:no figure / scale text'),(r'^Vasilisa on the step','vasilisa')]
PL=[(r'best room','best_room'),(r"tale 2 house exterior",'house_ext_tale2_dusk'),(r'tale 2 house','house_room_tale2_day'),(r"real aunt'?s house",'house_room_aunt_day'),
(r"deathbed",'house_room_deathbed'),(r'kitchen','house_room_kitchen_day'),(r'storehouse','hut_interior_storehouse'),(r'hut interior, corner','hut_corner'),
(r"Baba Yaga'?s hut interior|^hut interior",'hut_interior (+loom_day for tale 2)'),(r'Baba Yaga.s yard, near the bath','aunt_yard_bath'),(r'yard approach','aunt_yard_approach'),(r"Baba Yaga.s yard",'aunt_yard'),
(r"forest edge by the house",'house_forest_edge'),(r"exterior at the door|exterior at the gate|exterior, yard|exterior$",'house_ext (+door_step, _dusk, _morning, _day variants)'),
(r"interior room|doorway",'house_room (+_dark)'),(r'forest road','forest_road (+variants)'),(r'clearing outside|inside the fence','hut_clearing (+variants)'),
(r'a study|old woman.s house in town','study_desk / house_room_weaving_day'),(r'composite','COMPOSITE (cards on a place master)'),(r'^same as','(carried from earlier beat)')]
def split_names(t):
    out=[];d=0;c=''
    for ch in t:
        if ch=='(':d+=1
        if ch==')':d-=1
        if ch==',' and d==0: out.append(c.strip());c=''
        else: c+=ch
    if c.strip(): out.append(c.strip())
    return out
def bn(b): return int(b.split('-')[1])
def in_r(n,rs): return any(a<=n<=b for a,b in rs)
MORT=[(33,38),(48,48),(51,51),(119,119)]
DOLL_LIT=[(21,23),(45,57)]
cards={};over=collections.defaultdict(dict);missing=[];chars=collections.Counter();places=collections.Counter();prompt=collections.Counter()
for b,d in cur.items():
    s=d.get('state'); 
    if not s: continue
    parts=[p.strip() for p in s.split(';')]; loc=parts[0]; hit=None
    for rx,pid in PL:
        if re.search(rx,loc,re.I): hit=pid;break
    places[(loc,hit)]+=1
    if not hit: missing.append(('PLACE',b,loc))
    m=re.search(r'present \((.*)\)',s); names=split_names(m.group(1)) if m else []
    for n in names:
        n=re.sub(r'^\d+ ?','',n)
        h=None
        for rx,cid in CH:
            if re.search(rx,n,re.I if rx.startswith('^the') else 0): h=cid;break
        if h is None: missing.append(('CHAR',b,n));continue
        if h.startswith('PROMPT:'): prompt[(n,h[7:])]+=1;continue
        cards[n]=h; chars[(n,h)]+=1
        if h in ('baba_yaga','baba_yaga_mortar'): over['baba_yaga*'][b]='baba_yaga_mortar' if in_r(bn(b),MORT) else 'baba_yaga'
        if h in ('doll','doll_lit'): over['doll*'][b]='doll_lit' if in_r(bn(b),DOLL_LIT) else 'doll'
    low=(s+' '+d.get('shot','')).lower()
    if 'candle' in low and bn(b) in range(4,12): over['candle*'][b]='candle_snuffed' if bn(b)>=8 else 'candle'
    if 'skull lamp' in low or 'skull on a candlestick' in low: over['skull_lamp'][b]='skull_lamp'
    if 'mortar' in low and 'Baba Yaga' not in s and 'baba_yaga*' not in over: pass
json.dump(cards,open('cards.json','w'),indent=1,sort_keys=True)
json.dump({k:v for k,v in over.items()},open('cards_beat_overrides.json','w'),indent=1,sort_keys=True)
o=['# CAST-CHECK (Baba Yaga)\n',f'Beats with a state line read: {sum(1 for d in cur.values() if d.get("state"))} from `babayaga/SCRIPT-B-draft2.md` (`state:` and `shot:` lines). **MISSING: {len(missing)}**\n']
if missing: o+=['\n## MISSING\n']+[f'- {k} {b}: {n}\n' for k,b,n in missing]
o.append('\n## State name -> card id (cards.json)\n\n| state name | card id | uses |\n|---|---|---|\n')
for (n,c),k in sorted(chars.items()): o.append(f'| {n} | `{c}` | {k} |\n')
o.append('\n## Prompt-text figures (no card, by design)\n\n| state name | note | uses |\n|---|---|---|\n')
for (n,c),k in sorted(prompt.items()): o.append(f'| {n} | {c} | {k} |\n')
o.append('\n## Location -> place id\n\n| state location | place id(s) | uses |\n|---|---|---|\n')
for (l,p),k in sorted(places.items(),key=lambda x:x[0][0]): o.append(f'| {l} | `{p}` | {k} |\n')
o.append('\n## Rule 21 beat overrides (cards_beat_overrides.json)\n- `baba_yaga*`: `baba_yaga_mortar` on B-033-038, B-048, B-051, B-119; `baba_yaga` elsewhere (per WARDROBE 4.1).\n- `doll*`: `doll_lit` on B-021-023, B-045-057; `doll` otherwise.\n- `candle*`: `candle` B-004-007, `candle_snuffed` from B-008.\n- Other prop cards (`skull_lamp`, `skull_gate`, `mortar_pestle_broom`, `gifts_set`) come from shot text; place variants per WARDROBE 4.2.\n')
open('CAST-CHECK.md','w').write(''.join(o))
print('missing',len(missing)); print(missing[:15])
