# lista o texto de todos os TextMesh (texto 3D fora do texts_db) -> analise/textmesh.txt
import UnityPy, os, collections
G = r"C:\Program Files (x86)\Steam\steamapps\common\Miraculous\MiraculousRiseOfTheSphinx_Data"
c = collections.Counter(); onde = {}
arqs = [os.path.join(G, f) for f in os.listdir(G) if f.endswith('.assets') or f.startswith('level')]
aa = os.path.join(G, 'StreamingAssets', 'aa', 'StandaloneWindows64'); arqs += [os.path.join(aa, f) for f in os.listdir(aa) if f.endswith('.bundle') and 'wav' not in f and not f.startswith('heavyassets_assets_tex')]
for p in arqs:
    try: env = UnityPy.load(p)
    except Exception: continue
    for o in env.objects:
        if o.type.name == 'TextMesh':
            try: t = o.read_typetree().get('m_Text', '')
            except Exception as e: t = '<erro %s>' % e
            c[t] += 1; onde.setdefault(t, os.path.basename(p))
with open(r"analise\textmesh.txt", 'w', encoding='utf-8') as f:
    for t, n in c.most_common(): f.write('%d\t%r\t%s\n' % (n, t, onde[t]))
print('TextMesh', sum(c.values()), 'textos distintos', len(c))
