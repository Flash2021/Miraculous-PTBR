import dnfile,sys
pe=dnfile.dnPE(r"C:/Program Files (x86)/Steam/steamapps/common/Miraculous/MiraculousRiseOfTheSphinx_Data/Managed/Assembly-CSharp.dll")
md=pe.net.mdtables
types=list(md.TypeDef)
fields=list(md.Field)
consts={}
for c in md.Constant:
    p=c.Parent
    if p.table and p.table.name=="Field": consts[p.row_index]=c.Value
want=sys.argv[1:]
for i,t in enumerate(types):
    if str(t.TypeName) in want:
        print("==",t.TypeNamespace,t.TypeName)
        start=t.FieldList[0].row_index if t.FieldList else None
        for fr in t.FieldList:
            f=fields[fr.row_index-1]; v=consts.get(fr.row_index)
            vb=getattr(v,"value_bytes",None) or getattr(v,"__data__",None); print(" ",f.Name, int.from_bytes(vb(),"little") if callable(vb) else (int.from_bytes(vb,"little") if vb else v))
