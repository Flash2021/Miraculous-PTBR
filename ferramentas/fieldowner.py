import dnfile,sys
pe=dnfile.dnPE(r"C:/Program Files (x86)/Steam/steamapps/common/Miraculous/MiraculousRiseOfTheSphinx_Data/Managed/Assembly-CSharp.dll")
md=pe.net.mdtables
types=list(md.TypeDef)
for t in types:
    names=[str(f.row.Name) for f in t.FieldList]
    hit=[n for n in names if n in sys.argv[1:]]
    if hit: print(t.TypeNamespace,t.TypeName,"->",names[:60])
