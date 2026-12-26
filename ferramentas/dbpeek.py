import sys,struct,json;sys.path.insert(0,'ferramentas')
from common import *
env=UnityPy.load(G+"resources.assets",G+"globalgamemanagers.assets")
af=[f for n,f in env.files.items() if n.lower().endswith('resources.assets')][0]
for o in af.objects.values():
    if o.type.name!="MonoBehaviour": continue
    r=o.get_raw_data(); fid,pid=struct.unpack_from('<iq',r,16)
    if fid==0: continue
    try: c=env.files[[n for n in env.files if n.lower().endswith('globalgamemanagers.assets')][0]].objects[pid].read().m_ClassName
    except Exception: c='?'
    if c.endswith('DB') and c not in('TextsDB','DialogDB'):
        n=struct.unpack_from('<i',r,28)[0]
        txt=r.decode('latin1')
        import re
        words=re.findall(r'[\x20-\x7e]{4,}',txt)
        print('==',o.path_id,c,o.byte_size,r[32:32+n]); print('  ',words[:25])
