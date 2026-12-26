"""Gera resources.assets com o PT nos slots EN_US, EN_UK (e PT) do texts_db.
uso: build.py saida.assets  (lê texto/pt.tsv: id<TAB>pt, \\n escapado)"""
import sys,os,struct
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import UnityPy, textsdb as T
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pt={}
for l in open(os.path.join(B,'texto','pt.tsv'),encoding='utf-8'):
    l=l.rstrip('\n')
    if not l or l.startswith('#'): continue
    k,v=l.split('\t',1)
    if k in pt: print('DUPLICADO',k)
    pt[k]=v.replace('\\n','\n').replace('\\t','\t')
env=UnityPy.load(os.path.join(B,'backup','resources.assets'))
for o in env.objects:
    if o.path_id==829:
        h,n,rows,tail=T.parse(o.get_raw_data())
        ids={k for k,_ in rows}
        for k in pt:
            if k not in ids: print('ID INEXISTENTE',k)
        c=0
        for k,v in rows:
            if k in pt:
                v[0]=v[1]=v[9]=pt[k]; c+=1
        o.set_raw_data(T.build(h,n,rows,tail))
        print('trocados',c,'de',len(rows))
open(sys.argv[1],'wb').write(env.file.save())
