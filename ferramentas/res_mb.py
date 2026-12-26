import UnityPy
G=r"C:/Program Files (x86)/Steam/steamapps/common/Miraculous/MiraculousRiseOfTheSphinx_Data/"
env=UnityPy.load(G+"resources.assets")
for o in env.objects:
    if o.type.name=="MonoBehaviour":
        raw=o.get_raw_data()
        if b"Marinette" in raw:
            try: d=o.read_typetree(); n=d.get("m_Name")
            except Exception as e: n="?"
            print(o.path_id,o.byte_size,n,raw.count(b"Marinette"))
