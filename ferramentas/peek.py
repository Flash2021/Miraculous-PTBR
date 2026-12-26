import sys,json;sys.path.insert(0,'ferramentas')
from common import *
env=load(G+"resources.assets")
for o in env.objects:
    if o.type.name=="MonoBehaviour" and o.path_id in (797,798,800,829):
        d=o.read_typetree()
        s=json.dumps(d,ensure_ascii=False)[:2500]
        print(o.path_id,s,"\n")
