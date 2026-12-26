import UnityPy, sys, collections
G=r"C:/Program Files (x86)/Steam/steamapps/common/Miraculous/MiraculousRiseOfTheSphinx_Data/"
env=UnityPy.load(G+"resources.assets")
c=collections.Counter()
for o in env.objects:
    c[o.type.name]+=1
    if o.type.name=="TextAsset":
        d=o.read(); print("TA",d.m_Name,len(d.m_Script))
    if o.type.name=="MonoBehaviour":
        try:
            d=o.read(); n=getattr(d,'m_Name','')
            if n: print("MB",n)
        except Exception as e: pass
print(c)
