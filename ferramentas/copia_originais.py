"""Copia do jogo para backup/ os 7 arquivos originais que a tradução altera, conferindo o SHA-1 guardado em instalador/Miraculous_PTBR.iss.
Uso: python ferramentas/copia_originais.py "<pasta do jogo>"   (ex.: "C:/Program Files (x86)/Steam/steamapps/common/Miraculous")
Se um arquivo já estiver traduzido ou a Steam o tiver mudado, avisa e não copia."""
import os, re, sys, shutil, hashlib
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) < 2: sys.exit(__doc__)
J = sys.argv[1]
s = open(os.path.join(P, 'instalador', 'Miraculous_PTBR.iss'), encoding='utf-8-sig').read()
v = dict(re.findall(r"^\s+([A-Z_]+) = '([^']*)';", s, re.M))
def sha1(p):
    d = hashlib.sha1()
    with open(p, 'rb') as a:
        for b in iter(lambda: a.read(1 << 20), b''): d.update(b)
    return d.hexdigest()
erro = 0
for k in ['TEXTOS', 'NOTICIA', 'PLACA', 'QUADROS', 'FALHA', 'POMBO', 'GAMEOVER']:
    rel = v[k]; n = os.path.basename(rel.replace('\\', '/'))
    dest = os.path.join(P, 'backup', n) if k == 'TEXTOS' else os.path.join(P, 'backup', 'bundles', n)
    o = os.path.join(J, rel.replace('\\', '/'))
    if not os.path.exists(o): print('FALTA no jogo:', rel); erro = 1; continue
    x = sha1(o)
    if x == v[k + '_SHA']:
        os.makedirs(os.path.dirname(dest), exist_ok=True); shutil.copyfile(o, dest); print('ok', n)
    elif x == v[k + '_SHA_PT']: print('JÁ TRADUZIDO no jogo (desinstale a tradução ou verifique os arquivos na Steam):', rel); erro = 1
    else: print('DIFERENTE do original esperado (a Steam atualizou o jogo?):', rel); erro = 1
sys.exit(erro)
