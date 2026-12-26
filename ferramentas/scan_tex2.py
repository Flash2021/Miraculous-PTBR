# exporta miniaturas de todas as texturas "de cor" (sem normal/rmo/vfx/personagem) e monta folhas
import UnityPy,os,re,collections
from PIL import Image,ImageDraw
import os; B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G=r"C:\Program Files (x86)\Steam\steamapps\common\Miraculous\MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64"
ruim=re.compile(r"_(nor|rmo|ao|n|mask|msk|rm|mro|normal|em|emi|emissive|height|h|rough|metal|op|opacity|spec|ms)$|^tex_chr_|vfx|^Font|lightmap|reflection|^ph_",re.I)
porb=collections.defaultdict(list); vis=set()
for l in open(os.path.join(B,'analise','scan_tex.txt'),encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if p[0]!='Texture2D' or ruim.search(p[1]) or p[1] in vis: continue
    vis.add(p[1]); porb[p[2]].append(int(p[3]))
th=[]
for f,ids in sorted(porb.items()):
    env=UnityPy.load(os.path.join(G,f))
    for o in env.objects:
        if o.path_id in ids:
            try:
                d=o.read(); im=d.image.convert('RGB'); im.thumbnail((300,300))
                th.append((d.m_Name,im))
            except Exception as e: print('ERR',f,e)
th.sort(key=lambda x:x[0].lower())
C,R,S=6,5,320
for i in range(0,len(th),C*R):
    sh=Image.new('RGB',(C*S,R*(S+20)),(40,40,40)); dr=ImageDraw.Draw(sh)
    for j,(n,im) in enumerate(th[i:i+C*R]):
        x,y=(j%C)*S,(j//C)*(S+20); sh.paste(im,(x+10,y+5)); dr.text((x+4,y+S+4),n[:52],fill=(255,255,0))
    sh.save(os.path.join(B,'analise','tex2',f'folha_{i//(C*R):02d}.png'))
print(len(th))
