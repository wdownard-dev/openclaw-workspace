import os,json
from PIL import Image,ImageDraw
from data import C,D
from places import M,V,CR,PROPS
import importlib.util
spec=importlib.util.spec_from_file_location('cn','../../norse/library/compose_n.py')
src=open('../../norse/library/compose_n.py').read().split("def build_all")[0].replace("from data import C,D\nfrom places import M,V,CR,PROPS\n","")
exec(src)
out=[]
for k,(t,tier,desc,tells,sc) in C.items():
    b=f'characters/{k}/'
    f=(b+'turnaround.png',b+'face.png') if tier=='FULL' else (b+'front.png',None)
    out.append((k,card(k,t,f,tells,sc,f'refs/{k}__card.png')))
for k,(t,par,*_,tells,sc) in D.items():
    out.append((k,card(k,t,(f'characters/{k}/front.png',None),tells,sc,f'refs/{k}__card.png')))
P2={'skull_lamp':("PROP: SKULL LAMP",["human skull on a plain wooden stick","ember-orange eye sockets (the only warm light)"],"skull about 0.14 of Vasilisa's height; stick 1.2 tall planted, 0.8 when held out"),
'skull_gate':("PROP: SKULL GATE",["leg-bone posts","arm-bone bolts with open hands","toothed mouth lock"],"1.9 high by 2.2 wide; no gore"),
'candle':("PROP: CANDLE",["tallow candle, iron holder","small steady ember flame"],"candle 0.06 of Vasilisa's height in a holder 0.1 high"),
'candle_snuffed':("PROP: CANDLE (SNUFFED)",["same candle, no flame","thin smoke curl"],"as candle"),
'mortar_pestle_broom':("PROP: MORTAR, PESTLE, BROOM",["iron-grey mortar","iron-grey pestle","twig broom"],"mortar 0.9 high and wide, pestle 1.3 long, broom 1.3 long"),
'gifts_set':("PROP: THE FOUR GIFTS",["teal ribbon","clay oil jar","brown loaf","pink bacon"],"ribbon 0.4 long, jar 0.15 high, loaf 0.15, bacon 0.2")}
for k,(t,tl,sc) in P2.items():
    out.append((k,card(k,t,(f'props/{k}/prop.png',None),tl,sc,f'refs/{k}__card.png')))
print(len(out))
