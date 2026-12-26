import UnityPy,os,sys,collections
G=r"C:\Program Files (x86)\Steam\steamapps\common\Miraculous\MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64"
out=open(sys.argv[1],'w',encoding='utf-8'); cnt=collections.Counter()
for f in sorted(os.listdir(G)):
    if not f.endswith('.bundle'): continue
    try: env=UnityPy.load(os.path.join(G,f))
    except Exception as e: out.write(f"ERR {f} {e}\n"); continue
    for o in env.objects:
        t=o.type.name; cnt[t]+=1
        if t in('Texture2D','VideoClip','Sprite','TextAsset'):
            try: n=o.peek_name()
            except Exception: n='?'
            if t=='Texture2D' or t=='VideoClip' or t=='TextAsset':
                out.write(f"{t}\t{n}\t{f}\t{o.path_id}\n")
out.write(str(cnt.most_common())+"\n"); out.close()
