import sys,struct,json,collections;sys.path.insert(0,'ferramentas')
from common import *
import textsdb as T
env=load(G+"resources.assets")
raw=None; dialogs={}
for o in env.objects:
    if o.type.name!="MonoBehaviour": continue
    if o.path_id==829: raw=o.get_raw_data(); continue
    try: d=o.read_typetree()
    except Exception: continue
    if "dialogList" in d: dialogs[d["m_Name"]]=d["dialogList"]
h,n,rows,tail=T.parse(raw)
esc=lambda s:s.replace('\\','\\\\').replace('\n','\\n').replace('\t','\\t').replace('\r','\\r')
with open("texto/fonte.tsv","w",encoding="utf-8") as f:
    f.write("id\tEN_US\tEN_UK\tFR\n")
    for k,v in rows: f.write(f"{k}\t{esc(v[0])}\t{esc(v[1])}\t{esc(v[2])}\n")
diff=[k for k,v in rows if v[0]!=v[1]]; print("EN_US!=EN_UK:",len(diff),diff[:10])
db={k:v for k,v in rows}
used=set()
with open("texto/cenas.txt","w",encoding="utf-8") as f:
    for name,dl in dialogs.items():
        for dg in dl:
            f.write(f"\n##### {name} / {dg['idDialog']}\n")
            for ln in dg["currentDialog"]:
                if ln["branch"]==999: continue
                k=ln["idLine"]; used.add(k); v=db.get(k,["?"]*3)
                f.write(f"[{k}] {ln['screenPosition']} (b{ln['branch']})\n  FR: {esc(v[2])}\n  EN: {esc(v[0])}\n")
print("dialogs",sum(len(x) for x in dialogs.values()),"linhas usadas",len(used))
json.dump(dialogs,open("analise/dialogs.json","w",encoding="utf-8"),ensure_ascii=False)
