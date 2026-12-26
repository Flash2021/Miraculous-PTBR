# Placa "OPERATION CLEAN PARIS !" (tex_opening_cinematic_props_01_alb) -> "OPERAÇÃO / PARIS LIMPA!"
# fonte Lilita One (do próprio jogo), degradê vertical medido do original, fundo refeito por geometria.
# uso: placa_tex.py original.png saida.png   (roda no venv ferramentas_traducao: numpy+PIL)
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
FONTE = r"analise\font_LilitaOne-Regular.ttf"
src = Image.open(sys.argv[1]).convert('RGBA'); A = np.asarray(src).astype(float)
rgb = A[:, :, :3]
nav = (rgb[:, :, 2] > rgb[:, :, 0] + 40) & (rgb[:, :, 1] < 140)

# ---------- fundo ----------
GREY = np.array([176, 181, 186.]); WHITE = np.array([239, 231, 222.]); CYAN = np.array([101, 188, 203.]); LEFT = np.array([224, 209, 201.])
cx, cy, R = 474.238, 796.005, 43.484
E2 = {827: 427, 828: 423, 829: 420, 830: 418, 831: 416, 832: 414, 833: 413, 834: 412, 835: 410, 836: 409, 837: 408, 838: 407, 839: 406, 840: 405, 841: 405, 842: 404, 843: 403, 844: 403}
def borda(y):  # x da borda esquerda da nuvem
    if y <= 826.5:
        d = R * R - (y - cy) ** 2
        return cx - np.sqrt(d) if d > 0 else 1e9
    yi = int(round(y))
    return E2.get(yi, 401 if yi > 844 else 427)
def cor(x, y):
    if x < borda(y): return LEFT
    if x >= -2.0000874 * y + 2402.06: return CYAN
    if x >= -1.97763 * y + 2333.72: return WHITE
    return GREY
X0, X1, Y0, Y1 = 404, 760, 756, 884
bg = A.copy(); S = 4
for y in range(Y0, Y1):
    for x in range(X0, X1):
        acc = np.zeros(3)
        for j in range(S):
            for i in range(S):
                acc += cor(x + (i + .5) / S, y + (j + .5) / S)
        bg[y, x, :3] = acc / (S * S)
# confere o modelo fora do texto (dilatado)
from PIL import ImageFilter
m = Image.fromarray((nav * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))
md = np.asarray(m) > 0
box = np.zeros_like(md); box[Y0:Y1, X0:X1] = True
fora = box & ~md
print('erro do fundo fora do texto: media %.2f  p99 %.1f' % (np.abs(bg[fora, :3] - rgb[fora]).mean(), np.percentile(np.abs(bg[fora, :3] - rgb[fora]).max(1), 99)))

# ---------- ajuste da fonte pelo original ----------
def mascara(txt, size, sx, W=1024, H=1024, ox=0, oy=0):
    f = ImageFont.truetype(FONTE, size * 4)
    l, t, r, b = f.getbbox(txt)
    im = Image.new('L', (r - l + 8, b - t + 8), 0); ImageDraw.Draw(im).text((4 - l, 4 - t), txt, font=f, fill=255)
    w = max(1, round(im.width * sx / 4)); h = round(im.height / 4)
    return im.resize((w, h), Image.LANCZOS), (4 - l) * sx / 4 - 0, (4 - t) / 4
def melhor(txt, y0, y1, x0, x1):
    alvo = nav[y0 - 3:y1 + 4, x0 - 3:x1 + 4].astype(float)
    best = None
    for size in np.arange(44, 66.01, .25):
        for sx in np.arange(.94, 1.005, .005):
            mk, _, _ = mascara(txt, size, sx)
            a = np.asarray(mk) / 255.
            # alinha pelo bbox de tinta
            ys = np.where(a.max(1) > .5)[0]; xs = np.where(a.max(0) > .5)[0]
            hh, ww = ys[-1] - ys[0] + 1, xs[-1] - xs[0] + 1
            sc = abs(hh - (y1 - y0 + 1)) + abs(ww - (x1 - x0 + 1))
            if best is None or sc < best[0]: best = (sc, size, sx)
    return best
p1 = melhor('OPERATION', 777, 820, 420, 734); p2 = melhor('CLEAN PARIS !', 845, 880, 426, 728)
print('linha1', p1, 'linha2', p2)

# ---------- degradê ----------
def grad(y0, y1, x0, x1):
    g = []
    for y in range(y0, y1 + 1):
        row = rgb[y, x0:x1 + 1][nav[y, x0:x1 + 1]]
        # só pixels bem dentro (sem borda)
        g.append(np.median(row, 0) if len(row) else None)
    return g
g1 = grad(777, 820, 420, 734); g2 = grad(845, 880, 426, 728)

def desenha(base, txt, size, sx, ytop, ybot, xc, g):
    f = ImageFont.truetype(FONTE, int(round(size * 4)))
    l, t, r, b = f.getbbox(txt)
    capt = f.getbbox('H')[1]
    im = Image.new('L', (r - l + 16, b - t + 16), 0); ImageDraw.Draw(im).text((8 - l, 8 - t), txt, font=f, fill=255)
    w = round(im.width * sx / 4); h = round(im.height / 4)
    mk = np.asarray(im.resize((w, h), Image.LANCZOS)) / 255.
    # linha de topo das maiúsculas (sem acento) dentro da máscara
    ref = Image.new('L', im.size, 0); ImageDraw.Draw(ref).text((8 - l, 8 - t), 'H', font=f, fill=255)
    rr = np.asarray(ref.resize((w, h), Image.LANCZOS)) / 255.
    ysH = np.where(rr.max(1) > .5)[0]; hy0, hy1 = ysH[0], ysH[-1]
    xs = np.where(mk.max(0) > .02)[0]
    ox = int(round(xc - (xs[0] + xs[-1]) / 2)); oy = ytop + 1 - hy0
    n = len(g)
    for j in range(h):
        y = oy + j
        k = min(max(j - hy0 + 1, 0), n - 1)  # mesma posição relativa no degradê
        c = g[k] if g[k] is not None else g[min(n - 1, k + 1)]
        for i in range(w):
            a = mk[j, i]
            if a <= 0: continue
            x = ox + i
            base[y, x, :3] = base[y, x, :3] * (1 - a) + np.asarray(c) * a
    return ox, oy
out = A.copy(); troca = md & box          # só onde havia letra (dilatada); enfeites e textura ficam
out[troca] = bg[troca]
# ancora: centro horizontal e topo iguais aos do original
desenha(out, 'OPERAÇÃO', p1[1], p1[2], 777, 820, (420 + 734) / 2, g1)
desenha(out, 'PARIS LIMPA!', p2[1], p2[2], 845, 880, (426 + 728) / 2, g2)
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGBA').save(sys.argv[2])
print('ok')
