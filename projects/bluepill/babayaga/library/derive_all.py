import json,sys
from concurrent.futures import ThreadPoolExecutor
from derive import derive
from places import V
SKIP=set(sys.argv[1].split(',')) if len(sys.argv)>1 else set()
jobs=[]
jobs.append(('baba_yaga_mortar','characters/baba_yaga/front.png','characters/baba_yaga_mortar/front.png',
 "show her single figure standing waist-deep inside the big iron-grey mortar from image 2, driving it forward with the long iron pestle, a twig broom (birch twigs on a stick) trailing behind; keep her face, hooked nose, wild loose grey hair and dark umber shawl identical; her bone leg is hidden inside the mortar (the bone foot may poke over the rim); ONE single figure, one view",'1024x1024',['props/mortar_pestle_broom/prop.png'],'char',0.35))
jobs.append(('doll_lit','characters/doll/front.png','characters/doll_lit/front.png',"both dot eyes become glowing ember-orange circles like two tiny candles; nothing else changes",'1024x1024',[],'char',0.6))
jobs.append(('candle_snuffed','props/candle/prop.png','props/candle_snuffed/prop.png',"the flame is out: no flame, a thin curl of grey smoke rising from the black wick; nothing else changes",'1536x1024',[],'char',0.6))
for k,(m,ch,ex) in V.items():
    if k in SKIP: continue
    jobs.append((k,f'places/{m}/master.png',f'places/{m}/{k}.png',ch,'1536x1024',ex,'scene',0.6))
def go(j):
    cid,master,out,ch,size,ex,kind,thr=j
    return cid,derive('d_'+cid,master,out,ch,size,extra=ex,thr=thr,kind=kind)
res={}
with ThreadPoolExecutor(3) as e:
    for cid,log in e.map(go,jobs): res[cid]=log
json.dump(res,open('edge_checks_'+('r2' if SKIP else 'r1')+'.json','w'),indent=1)
