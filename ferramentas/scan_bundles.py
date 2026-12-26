import UnityPy, os, sys
B=r"C:/Program Files (x86)/Steam/steamapps/common/Miraculous/MiraculousRiseOfTheSphinx_Data/StreamingAssets/aa/StandaloneWindows64/"
out=open("analise/scan_bundles.txt","w",encoding="utf-8")
for f in sorted(os.listdir(B)):
    if "_tex_" in f or ".wav" in f or "skybox" in f or "modelassets" in f: continue
    try: env=UnityPy.load(B+f)
    except Exception as e: out.write(f"ERR {f} {e}\n"); continue
    for o in env.objects:
        t=o.type.name
        if t in("TextAsset",):
            d=o.read(); out.write(f"{f}\tTA\t{d.m_Name}\t{len(d.m_Script)}\n")
        elif t=="MonoBehaviour":
            try:
                n=o.peek_name() if hasattr(o,'peek_name') else None
            except Exception: n=None
            if n and any(k in n.lower() for k in("loc","lang","dialog","text","db","quest","string")):
                out.write(f"{f}\tMB\t{n}\t{o.byte_size}\n")
out.close()
