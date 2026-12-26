import re,collections
src={}
for i,l in enumerate(open('texto/fonte.tsv',encoding='utf-8')):
    if i==0: continue
    k,us,uk,fr=l.rstrip('\n').split('\t'); src[k]=(us,uk,fr)
pt={};dup=[]
for l in open('texto/pt.tsv',encoding='utf-8'):
    if l.startswith('#') or '\t' not in l: continue
    k,v=l.rstrip('\n').split('\t',1)
    if k in pt: dup.append(k)
    pt[k]=v
print('dup',dup)
print('inexistentes',[k for k in pt if k not in src])
def toks(s): return sorted(re.findall(r'\{\d\}|\\n|<[^>]*>',s))
for k,v in pt.items():
    us,uk,fr=src[k]
    a=toks(v); b=toks(us); c=toks(fr)
    # tags <...>: compare count of <
    if a!=b and a!=c:
        print('TAG',k,'|PT',a,'|EN',b,'|FR',c)
pat=[r'\btu\b',r'\bestás\b',r'\bés\b',r'\bteu\b',r'\btua\b',r'\bcontigo\b',r'\bvós\b',r'\bfazes\b',r'\btens\b',r'\bpodes\b',r'\bqueres\b',r'\bsabes\b',
     r'\w+-(me|te|se|lhe|lo|la|nos)\b',r'\b(the|you|and|with|this|that|your)\b',r'\b(est|avec|pour|les|une|vous)\b',r'\b(autocarro|ecrã|telemóvel|rapariga|miúdo|giro|casa de banho|pequeno-almoço|comboio|equipa|fixe)\b',r'  ',r' [,.!?]',r'\.\.\.\.']
for p in pat:
    hits=[(k,v) for k,v in pt.items() if re.search(p,v,re.I)]
    if hits:
        print('==',p,len(hits))
        for k,v in hits[:60]: print('  ',k,v[:110])
