# expo_tex.py nome... -> analise/tex2/<nome>.png (tamanho real)
import UnityPy,os,sys
import os; B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G=r"C:\Program Files (x86)\Steam\steamapps\common\Miraculous\MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64"
qs=set(sys.argv[1:]); feito=set()
for l in open(os.path.join(B,'analise','scan_tex.txt'),encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='Texture2D' and p[1] in qs and p[1] not in feito:
        env=UnityPy.load(os.path.join(G,p[2]))
        for o in env.objects:
            if o.path_id==int(p[3]):
                d=o.read(); d.image.save(os.path.join(B,'analise','tex2',p[1]+'.png'))
                print(p[1],p[2],d.m_Width,d.m_Height,d.m_TextureFormat,d.m_MipCount); feito.add(p[1])
