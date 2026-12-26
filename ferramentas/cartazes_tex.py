# Quadros de fase (tex_prop_activatorPicture_atlas, 1024x1024 DXT5):
#  - "MR PIGEON" -> "SR. POMBO" (Bebas Neue branca + sombra, como o original)
#  - "UNDERGROUND / MENACE ___" -> "AMEAÇA ___ / SUBTERRÂNEA" (Montserrat ExtraBold, cor da tinta medida)
# DÉCIREBELLE / PAPA GAROU (nomes franceses), GAMER 3.0, CLONIKA e RISE OF THE SPHINX (logo) ficam.
# uso: cartazes_tex.py original.png saida.png   (venv ferramentas_traducao: numpy, PIL, cv2)
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AN = r".\analise"
BEBAS = AN + r"\font_BebasNeue-Regular.ttf"
MONT = r"fontes\Montserrat.ttf"
src = Image.open(sys.argv[1]).convert('RGBA'); A = np.asarray(src).astype(float)
out = A.copy()

def render(txt, fonte, px, var=None, track=0, ss=4):
    """máscara (0..1) do texto com altura de maiúscula 'px' (medida no H); devolve máscara, topo do H, x0"""
    f = ImageFont.truetype(fonte, int(px * ss * 1.45))
    if var: f.set_variation_by_axes([var])
    hb = f.getbbox('H'); capt, capb = hb[1], hb[3]
    esc = px * ss / (capb - capt)
    f = ImageFont.truetype(fonte, int(round(px * ss * 1.45 * esc)))
    if var: f.set_variation_by_axes([var])
    hb = f.getbbox('H'); capt = hb[1]
    W = int(f.getlength(txt) + track * ss * len(txt) + 40 * ss); H = int(px * ss * 2.2)
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); x = 8 * ss; top = int(px * ss * 0.6)
    for ch in txt:
        d.text((x, top - capt), ch, font=f, fill=255); x += f.getlength(ch) + track * ss
    m = np.asarray(im.resize((W // ss, H // ss), Image.LANCZOS)) / 255.
    xs = np.where(m.max(0) > .02)[0]
    return m[:, xs[0]:xs[-1] + 1], top / ss, 0

def cola(img, m, y_cap, x_left, cor, alpha=1.0):
    h, w = m.shape
    for j in range(h):
        for i in range(w):
            a = m[j, i] * alpha
            if a > 0:
                y, x = y_cap + j, x_left + i
                img[y, x, :3] = img[y, x, :3] * (1 - a) + np.asarray(cor, float) * a

# ---------------- MR PIGEON ----------------
C0, C1, R0, R1 = 0, 256, 0, 358                     # célula
cel = A[R0:R1, C0:C1, :3].astype(np.uint8).copy()
L = cel.mean(2)
br = (L > 238) & (np.abs(cel[..., 0].astype(int) - cel[..., 2]) < 20)
br[:250] = False; br[315:] = False                  # só a faixa do nome
# sombra (deslocada 1,3) + borda
som = np.zeros_like(br); som[3:, 1:] = br[:-3, :-1]
mk = (br | som)
mk = cv2.dilate(mk.astype(np.uint8) * 255, np.ones((5, 5), np.uint8))
lim = cv2.inpaint(cel, mk, 6, cv2.INPAINT_TELEA).astype(float)
ys, xs = np.where(br); top, bot, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
print('MR PIGEON', top, bot, x0, x1)
cap = bot - top + 1
# espaçamento para ocupar a mesma largura (limitado)
m, _, _ = render('SR. POMBO', BEBAS, cap)
while m.shape[1] > (x1 - x0 + 1):          # não passa da largura do original
    cap -= .5; m, _, _ = render('SR. POMBO', BEBAS, cap)
print('  altura usada', cap)
tr = 0
for t in np.arange(0, 6.01, .25):
    m2, _, _ = render('SR. POMBO', BEBAS, cap, track=t)
    if m2.shape[1] <= (x1 - x0 + 1): tr = t; m = m2
print('  tracking', tr, 'largura', m.shape[1], 'orig', x1 - x0 + 1)
ys2 = np.where(m.max(1) > .5)[0]; capy = top - ys2[0]
xl = int(round((x0 + x1) / 2 - m.shape[1] / 2))
# sombra: escurece o fundo (fator medido ~0.5)
sh = np.zeros(lim.shape[:2]); h, w = m.shape
sh[capy + 3:capy + 3 + h, xl + 1:xl + 1 + w] = np.maximum(sh[capy + 3:capy + 3 + h, xl + 1:xl + 1 + w], m)
lim = lim * (1 - 0.5 * sh[..., None])
cola(lim, m, capy, xl, (255, 255, 255))
out[R0:R1, C0:C1, :3] = lim

# ---------------- UNDERGROUND MENACE ----------------
X0, X1, Y0, Y1 = 258, 470, 596, 652
rgb = A[..., :3]; dk = rgb.mean(2) < 160
dk[:, :X0] = False; dk[:, X1:] = False; dk[:Y0] = False; dk[Y1:] = False
md = cv2.dilate(dk.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
yv = np.arange(Y0, Y1); t = (yv - (Y0 + Y1) / 2) / 30.; V = np.stack([t ** k for k in range(4)], -1)
bg = out.copy()
for x in range(X0, X1):
    Ms, Ys = [], []
    for dx in range(-2, 3):
        ok = ~md[Y0:Y1, x + dx]; Ms.append(V[ok]); Ys.append(rgb[Y0:Y1, x + dx][ok])
    co = np.linalg.lstsq(np.concatenate(Ms), np.concatenate(Ys), rcond=None)[0]
    sel = md[Y0:Y1, x]; bg[Y0:Y1, x, :3][sel] = (V @ co)[sel]
out[md] = bg[md]
TINTA = (49, 48, 49)
cap1 = 623 - 607 + 1 - 1   # "UNDERGROUND" 607..623 com sobra do O/G; altura do H ~16
for nome, var in [('AMEAÇA', 780)]:
    pass
m1, _, _ = render('AMEAÇA', MONT, 15, var=780)
m2, _, _ = render('SUBTERRÂNEA', MONT, 15, var=780)
w_orig = 462 - 263 + 1
if m2.shape[1] > w_orig:   # cabe na largura de "UNDERGROUND"
    s = w_orig / m2.shape[1]; print('  reduz SUBTERRÂNEA', s)
print('  larguras', m1.shape[1], m2.shape[1], 'orig', w_orig)
def capo(m):
    return np.where(m.max(1) > .5)[0][0]
# o topo do H na máscara: render() põe o topo da maiúscula em top/ss = 0.6*px*... -> acha pela linha do 'H'
mh, _, _ = render('H', MONT, 15, var=780); hy = np.where(mh.max(1) > .5)[0][0]
cola(out, m1, 606 - hy, 263, TINTA)
cola(out, m2, 629 - hy, 263, TINTA)
# traço (como o de "MENACE ___"): 2 px, mesma cor/comprimento até x=455, na linha 1
xr = 263 + m1.shape[1] + 10
out[617:619, xr:456, :3] = np.asarray(TINTA, float)
print('  traço', xr, 455)
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGBA').save(sys.argv[2]); print('ok')
