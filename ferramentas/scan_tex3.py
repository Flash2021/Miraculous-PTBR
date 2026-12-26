# folhas de miniaturas das texturas que scan_tex2 pulou (analise/excluidas.txt) -> analise/tex3/folha_NN.png
import UnityPy, os
from PIL import Image, ImageDraw
B = r"."
G = r"C:\Program Files (x86)\Steam\steamapps\common\Miraculous\MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64"
quer = set(open(os.path.join(B, 'analise', 'excluidas.txt'), encoding='utf-8').read().split('\n'))
por_bundle = {}
for l in open(os.path.join(B, 'analise', 'scan_tex.txt'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if p[0] == 'Texture2D' and p[1] in quer: por_bundle.setdefault(p[2], []).append((p[1], int(p[3])))
os.makedirs(os.path.join(B, 'analise', 'tex3'), exist_ok=True)
T = 180; COL, LIN = 8, 6; thumbs = []; vistos = set()
for bun, lst in sorted(por_bundle.items()):
    try: env = UnityPy.load(os.path.join(G, bun))
    except Exception as e: print('erro', bun, e); continue
    ids = dict((i, n) for n, i in lst)
    for o in env.objects:
        if o.path_id in ids and ids[o.path_id] not in vistos:
            try:
                d = o.read(); im = d.image.convert('RGBA'); n = ids[o.path_id]; vistos.add(n)
                bg = Image.new('RGBA', im.size, (128, 128, 128, 255)); bg.alpha_composite(im)
                th = bg.convert('RGB'); th.thumbnail((T, T)); thumbs.append((n, th))
            except Exception as e: print('erro', ids[o.path_id], e)
thumbs.sort()
for k in range(0, len(thumbs), COL * LIN):
    fo = Image.new('RGB', (COL * T, LIN * (T + 14)), 'black'); d = ImageDraw.Draw(fo)
    for j, (n, th) in enumerate(thumbs[k:k + COL * LIN]):
        x, y = (j % COL) * T, (j // COL) * (T + 14); fo.paste(th, (x, y)); d.text((x + 2, y + T), n[:30], fill='yellow')
    fo.save(os.path.join(B, 'analise', 'tex3', 'folha_%02d.png' % (k // (COL * LIN))))
print('texturas', len(thumbs), 'folhas', (len(thumbs) + COL * LIN - 1) // (COL * LIN))
