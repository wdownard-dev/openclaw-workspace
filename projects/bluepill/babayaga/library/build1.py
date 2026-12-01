import json
from common import *
from data import *
from places import *
jobs=[]
def add(cid,out,pf,size,refs=()): jobs.append(dict(id=cid,out=out,prompt_file=pf,size=size,refs=list(refs)))
for k,(t,tier,d,tells,sc) in C.items():
    b=f'characters/{k}/'
    if tier=='FULL':
        if k!='baba_yaga': add(k+'_turn',b+'turnaround.png',wp(k+'_turn',P(TURN,d)),'1536x1024')
        add(k+'_face',b+'face.png',wp(k+'_face',P(FACE,d)),'1024x1024')
    else:
        add(k+'_card',b+'front.png',wp(k+'_card',P(SIMPLE,d)),'1024x1024')
for k,d in M.items():
    add('pl_'+k,f'places/{k}/master.png',wp('pl_'+k,STYLE+" Painted scene: "+d+"."+NOTE),'1536x1024')
for k,d in PROPS.items():
    add('pr_'+k,f'props/{k}/prop.png',wp('pr_'+k,STYLE+" "+d+". No people, no text, no labels. Thick dark ink outline, flat warm shading."),'1536x1024')
json.dump(jobs,open('jobs1.json','w'),indent=1); print(len(jobs))
