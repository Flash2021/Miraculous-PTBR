import UnityPy,sys,io
B=r"C:/Program Files (x86)/Steam/steamapps/common/Miraculous/MiraculousRiseOfTheSphinx_Data/"
for f in ["resources.assets","sharedassets0.assets","StreamingAssets/aa/StandaloneWindows64/default_assets_.bundle","StreamingAssets/aa/StandaloneWindows64/default_assets_permanent.bundle"]:
    env=UnityPy.load(B+f)
    for o in env.objects:
        if o.type.name=="Font":
            d=o.read()
            fd=bytes(d.m_FontData) if d.m_FontData else b''
            print(f.split('/')[-1],"Font",d.m_Name,len(fd))
            if fd: open(f"analise/font_{d.m_Name}.ttf","wb").write(fd)
        elif o.type.name=="MonoBehaviour":
            try: d=o.read_typetree()
            except Exception: continue
            if "m_CharacterTable" in d or "m_glyphInfoList" in d:
                ct=d.get("m_CharacterTable") or d.get("m_glyphInfoList")
                codes={c.get("m_Unicode",c.get("id")) for c in ct}
                miss=[ch for ch in "áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÇ" if ord(ch) not in codes]
                print(f.split('/')[-1],"TMP",d.get("m_Name"),len(codes),"faltam:","".join(miss), "atlasPop", d.get("m_AtlasPopulationMode"))
