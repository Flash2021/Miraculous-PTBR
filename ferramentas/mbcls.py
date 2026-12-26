import sys,struct,collections;sys.path.insert(0,'ferramentas')
from common import *
G2=G
env=UnityPy.load(G+"globalgamemanagers.assets") if False else None
def scripts_map(env):
    m={}
    for fn,f in env.files.items():
        pass
    return m
env=UnityPy.load(sys.argv[1], G+"globalgamemanagers.assets") if len(sys.argv)>1 else None
af=[f for n,f in env.files.items() if n.lower().endswith(sys.argv[1].split('/')[-1].lower())][0]
print([e.path for e in af.externals])
cache={}
def cls_of(o):
    r=o.get_raw_data(); fid,pid=struct.unpack_from('<iq',r,16)
    key=(fid,pid)
    if key in cache: return cache[key]
    c='?'
    try:
        if fid==0: c=af.objects[pid].read().m_ClassName
        else:
            ext=af.externals[fid-1].path.split('/')[-1].lower()
            for n,f in env.files.items():
                if n.lower().endswith(ext): c=f.objects[pid].read().m_ClassName
    except Exception as e: c='?'+str(e)[:30]
    cache[key]=c; return c
cnt=collections.Counter()
for o in af.objects.values():
    if o.type.name=="MonoBehaviour":
        c=cls_of(o); cnt[c]+=1
        if c in sys.argv[2:]: print(o.path_id,c,o.byte_size)
print(cnt.most_common(80))
