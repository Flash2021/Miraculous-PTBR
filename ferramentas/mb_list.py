import UnityPy,sys
B=r"C:/Program Files (x86)/Steam/steamapps/common/Miraculous/MiraculousRiseOfTheSphinx_Data/StreamingAssets/aa/StandaloneWindows64/"
env=UnityPy.load(B+sys.argv[1])
rows=[]
for o in env.objects:
    if o.type.name=="MonoBehaviour":
        try: d=o.read_typetree(); n=d.get("m_Name","")
        except Exception as e: n="?"+str(e)[:40]
        rows.append((o.byte_size,n))
for s,n in sorted(rows,reverse=True)[:40]: print(s,n)
print(len(rows))
