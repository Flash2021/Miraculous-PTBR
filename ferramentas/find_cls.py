import sys,json;sys.path.insert(0,'ferramentas')
from common import *
want=sys.argv[2:]
env=load(sys.argv[1])
for o in env.objects:
    if o.type.name!="MonoBehaviour": continue
    try:
        st=o.serialized_type
        import struct
        r=o.get_raw_data(); fid,pid=struct.unpack_from('<iq',r,16)
        cls=None
        try:
            sc=(o.assets_file.objects[pid] if fid==0 else None)
            if sc: cls=sc.read().m_ClassName
        except Exception: pass
        if cls is None:
            from UnityPy.files.ObjectReader import ObjectReader
            ptr=o.read_typetree(nodes=None,wrap=True,check_read=False) if False else None
        if cls in want:
            d=o.read_typetree(check_read=False)
            print(o.path_id,cls,json.dumps(d,ensure_ascii=False)[:3000])
    except Exception as e: pass
