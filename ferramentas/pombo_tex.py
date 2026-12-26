# cartaz "Mr Pigeon" (letra cursiva em arco, branca com contorno preto) -> "Sr. Pombo"
# Lobster Two Bold inclinada, letra a letra ao longo da curva medida no original. venv ferramentas_traducao
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FONTE = r"analise\font_LobsterTwo-Bold.ttf"
A = np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(np.uint8); rgb = A[..., :3].copy()
Y0, Y1, X0, X1 = 745, 1000, 40, 990
z = rgb[Y0:Y1, X0:X1].astype(int)
preto = (z.max(2) < 45).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(preto, 8)
txt = np.zeros_like(preto)
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a > 150 and y > 2 and h > 30: txt[lab == i] = 1          # contorno das letras (não encosta no topo = personagem)
# preenche o miolo branco das letras
cont, _ = cv2.findContours(txt, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
cheio = np.zeros_like(txt); cv2.drawContours(cheio, cont, -1, 1, -1)
ys, xs = np.where(cheio); print('texto original y', ys.min() + Y0, ys.max() + Y0, 'x', xs.min() + X0, xs.max() + X0)
# linha central medida (média da tinta por coluna) -> parábola
cx, cy = [], []
for x in range(xs.min(), xs.max() + 1, 4):
    c = np.where(cheio[:, x])[0]
    if len(c) > 20: cx.append(x + X0); cy.append((c.min() + c.max()) / 2 + Y0)
P = np.polyfit(cx, cy, 2); print('curva', P)
alt = np.median([np.ptp(np.where(cheio[:, x])[0]) for x in range(xs.min(), xs.max(), 4) if cheio[:, x].sum() > 20])
print('altura típica com contorno', alt)
# limpa: máscara dilatada + inpaint
mk = cv2.dilate(cheio, np.ones((7, 7), np.uint8)) * 255
reg = cv2.inpaint(np.ascontiguousarray(rgb[Y0:Y1, X0:X1]), mk, 9, cv2.INPAINT_TELEA)
rgb[Y0:Y1, X0:X1] = reg
# texto novo
SS = 3; tam = int(sys.argv[3]) if len(sys.argv) > 3 else 150; BORDA = 9; SX = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0; K = 0.22
f = ImageFont.truetype(FONTE, tam * SS)
texto = 'Sr. Pombo'
L0, L1 = xs.min() + X0, xs.max() + X0
larg_total = f.getlength(texto) / SS * SX
s = (L0 + L1) / 2 - larg_total / 2       # x inicial (coordenada ao longo da curva ~ x)
cam = Image.new('RGBA', (1024 * SS, 1024 * SS), (0, 0, 0, 0))
base_off = 0.36 * tam                     # centro da letra fica ~0,3 tam acima da linha de base
for i, ch in enumerate(texto):
    adv = f.getlength(texto[:i + 1]) / SS - f.getlength(texto[:i]) / SS
    xm = s + (f.getlength(texto[:i]) / SS + adv / 2) * SX
    yc = np.polyval(P, xm); ang = np.degrees(np.arctan(np.polyval(np.polyder(P), xm)))
    if ch == ' ': continue
    g = Image.new('RGBA', (int(tam * 2.2 * SS), int(tam * 2.2 * SS)), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    W, H = g.size; asc = f.getmetrics()[0]
    # desenha com a linha de base no centro vertical + base_off
    org = (W / 2 - adv * SS / 2, H / 2 - asc + base_off * SS)
    d.text(org, ch, font=f, fill=(255, 255, 255, 255), stroke_width=BORDA * SS, stroke_fill=(0, 0, 0, 255))
    a_, b_ = 1 / SX, K / SX
    g = g.transform(g.size, Image.AFFINE, (a_, b_, W / 2 - a_ * W / 2 - b_ * H / 2, 0, 1, 0), resample=Image.BICUBIC)
    g = g.rotate(-ang, resample=Image.BICUBIC)
    cam.alpha_composite(g, (int(xm * SS - W / 2), int(yc * SS - H / 2)))
cam = cam.resize((1024, 1024), Image.LANCZOS)
fundo = Image.fromarray(np.dstack([rgb, A[..., 3]]), 'RGBA'); fundo.alpha_composite(cam)
fundo.save(sys.argv[2]); print('ok, largura do texto', larg_total, 'original', L1 - L0)
