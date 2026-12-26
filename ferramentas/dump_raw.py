import UnityPy,sys
G=r"C:/Program Files (x86)/Steam/steamapps/common/Miraculous/MiraculousRiseOfTheSphinx_Data/"
env=UnityPy.load(G+"resources.assets")
for o in env.objects:
    if o.path_id==int(sys.argv[1]):
        open(f"analise/raw_{sys.argv[1]}.bin","wb").write(o.get_raw_data())
        print(o.serialized_type.m_ScriptTypeIndex if o.serialized_type else None)
        sc=o.read(check_read=False) if False else None
