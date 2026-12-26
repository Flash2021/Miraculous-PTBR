import os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
done=set(l.split('\t')[0] for l in open(os.path.join(B,'texto','pt.tsv'),encoding='utf-8') if '\t' in l and not l.startswith('#'))
tot=0;w=0;fw=0
for i,l in enumerate(open(os.path.join(B,'texto','fonte.tsv'),encoding='utf-8')):
    if i==0: continue
    k,us,uk,fr=l.rstrip('\n').split('\t')
    if 'DON\'T TRANSLATE' in us or (not us.strip() and not fr.strip()): continue
    tot+=1; w+=len(us.split())
    if k in done: fw+=len(us.split())
print(f"traduzidos {len(done)}/{tot} ids, {fw}/{w} palavras EN")
