"""ver.py N  -> mostra os próximos N ids ainda sem tradução (FR base, EN apoio)"""
import sys,os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
done=set()
p=os.path.join(B,'texto','pt.tsv')
if os.path.exists(p):
    for l in open(p,encoding='utf-8'):
        if '\t' in l and not l.startswith('#'): done.add(l.split('\t')[0])
n=int(sys.argv[1]); c=0
for i,l in enumerate(open(os.path.join(B,'texto','fonte.tsv'),encoding='utf-8')):
    if i==0: continue
    k,us,uk,fr=l.rstrip('\n').split('\t')
    if k in done or us.strip()=='UNUSED' or 'DON\'T TRANSLATE' in us or (not us.strip() and not fr.strip()): continue
    e=us if us==uk else us+'  ||UK: '+uk
    print(f"{k}\tFR: {fr}\tEN: {e}"); c+=1
    if c>=n: break
sys.stderr.write(f"faltam {sum(1 for _ in [0])}\n") if False else None
