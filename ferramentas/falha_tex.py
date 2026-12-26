# "SYSTEM FAILURE" (tex_vFX_cs_SQ16_system_failure) -> "FALHA NO SISTEMA"
# Bebas Neue (fonte do jogo), mesma altura, centrado; degradê vertical medido; fundo = ajuste polinomial 2D.
# uso: falha_tex.py original.png saida.png  (venv ferramentas_traducao)
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTE = r"analise\font_BebasNeue-Regular.ttf"
src = Image.open(sys.argv[1]).convert('RGBA'); A = np.asarray(src).astype(float); rgb = A[..., :3]
pink = (rgb[..., 0] > 200) & (rgb[..., 2] > 150) & (rgb[..., 1] < 170) & (np.arange(1024)[:, None] < 420) & (np.arange(1024)[:, None] > 270)
ys, xs = np.where(pink); T0, T1, L0, L1 = ys.min(), ys.max(), xs.min(), xs.max()
print('texto', T0, T1, L0, L1)
md = np.asarray(Image.fromarray((pink * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(13))) > 0
# janela de ajuste
Y0, Y1, X0, X1 = T0 - 40, T1 + 40, 40, 990
# por coluna: polinômio de grau 3 em y com os pixels livres da coluna e das vizinhas (±3)
bg = A.copy(); yv = np.arange(Y0, Y1); t = (yv - (Y0 + Y1) / 2) / 100.
V = np.stack([t ** k for k in range(4)], -1); erros = []
for x in range(X0, X1):
    Ms, Ys = [], []
    for dx in range(-3, 4):
        ok = ~md[Y0:Y1, x + dx]
        Ms.append(V[ok]); Ys.append(rgb[Y0:Y1, x + dx][ok])
    Ms = np.concatenate(Ms); Ys = np.concatenate(Ys)
    co = np.linalg.lstsq(Ms, Ys, rcond=None)[0]; fit = V @ co
    erros.append(np.abs(Ms @ co - Ys).mean())
    sel = md[Y0:Y1, x]; bg[Y0:Y1, x, :3][sel] = fit[sel]
print('erro medio do ajuste nas colunas %.2f (max %.2f)' % (np.mean(erros), np.max(erros)))
# degradê do texto (mediana por linha dos pixels de miolo)
core = pink & (np.asarray(Image.fromarray((pink * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))) > 0)
g = [np.median(rgb[y][core[y]], 0) if core[y].any() else None for y in range(T0, T1 + 1)]
for i in range(len(g)):
    if g[i] is None: g[i] = g[i - 1] if i else next(x for x in g if x is not None)
# texto novo
txt = sys.argv[3] if len(sys.argv) > 3 else 'FALHA NO SISTEMA'
def render(t, size):
    f = ImageFont.truetype(FONTE, size * 4); l, tp, r, b = f.getbbox(t)
    im = Image.new('L', (r - l + 16, b - tp + 16), 0); ImageDraw.Draw(im).text((8 - l, 8 - tp), t, font=f, fill=255)
    return np.asarray(im.resize((round(im.width / 4), round(im.height / 4)), Image.LANCZOS)) / 255.
# tamanho: altura de tinta igual à do original
best = None
for s in np.arange(60, 220, .5):
    m = render('SYSTEM FAILURE', s); ys2 = np.where(m.max(1) > .5)[0]; xs2 = np.where(m.max(0) > .5)[0]
    sc = abs((ys2[-1] - ys2[0]) - (T1 - T0)) * 3 + abs((xs2[-1] - xs2[0]) - (L1 - L0))
    if best is None or sc < best[0]: best = (sc, s)
print('tamanho', best)
m = render(txt, best[1]); ys2 = np.where(m.max(1) > .5)[0]; xs2 = np.where(m.max(0) > .02)[0]
oy = T0 - ys2[0]; ox = int(round((L0 + L1) / 2 - (xs2[0] + xs2[-1]) / 2))
print('largura nova', xs2[-1] - xs2[0], 'de', ox + xs2[0], 'a', ox + xs2[-1])
out = A.copy(); out[md] = bg[md]
for j in range(m.shape[0]):
    k = min(max(j - ys2[0], 0), len(g) - 1)
    for i in range(m.shape[1]):
        a = m[j, i]
        if a > 0:
            out[oy + j, ox + i, :3] = out[oy + j, ox + i, :3] * (1 - a) + g[k] * a
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGBA').save(sys.argv[2]); print('ok')
