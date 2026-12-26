# injeta_tex.py bundle textura imagem.png  -> saida/<bundle>
# Lê o bundle ORIGINAL (backup/bundles; copia do jogo na 1a vez e anota o sha256), troca a textura
# mantendo formato e número de mips, salva em saida/.
import UnityPy, os, sys, shutil, hashlib
from PIL import Image
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = r"C:\Program Files (x86)\Steam\steamapps\common\Miraculous\MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64"
bn, tn, png = sys.argv[1:4]
bk = os.path.join(B, 'backup', 'bundles', bn)
if not os.path.exists(bk):
    shutil.copy2(os.path.join(G, bn), bk)
    with open(os.path.join(B, 'backup', 'sha256.txt'), 'a') as f:
        f.write(hashlib.sha256(open(bk, 'rb').read()).hexdigest() + '  bundles/' + bn + '\n')
env = UnityPy.load(bk); n = 0
for o in env.objects:
    if o.type.name == 'Texture2D':
        t = o.read()
        if t.m_Name == tn:
            fmt, mips = t.m_TextureFormat, t.m_MipCount
            im = Image.open(png).convert('RGBA')
            assert im.size == (t.m_Width, t.m_Height), (im.size, t.m_Width, t.m_Height)
            t.set_image(im, target_format=fmt, mipmap_count=mips); t.save(); n += 1
            print('trocada', tn, fmt, mips)
assert n == 1, n
open(os.path.join(B, 'saida', bn), 'wb').write(env.file.save(packer='original'))
# confere
e2 = UnityPy.load(os.path.join(B, 'saida', bn))
for o in e2.objects:
    if o.type.name == 'Texture2D':
        t = o.read()
        if t.m_Name == tn: print('relido', t.m_Width, t.m_Height, t.m_TextureFormat, t.m_MipCount)
