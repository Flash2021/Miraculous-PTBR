import UnityPy,sys,json
B=r"C:/Program Files (x86)/Steam/steamapps/common/Miraculous/MiraculousRiseOfTheSphinx_Data/StreamingAssets/aa/StandaloneWindows64/"
key=sys.argv[1]
for f in sys.argv[2:]:
    env=UnityPy.load(B+f)
    for o in env.objects:
        if o.type.name!="MonoBehaviour": continue
        try: d=o.read_typetree()
        except Exception: continue
        if key in d:
            print(f,o.path_id,json.dumps({k:v for k,v in d.items() if k!='m_GameObject'},ensure_ascii=False)[:2500])
