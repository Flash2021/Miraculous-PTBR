# Quadros de fase, parte 2 (sobre a saída de cartazes_tex.py):
#  PAPA GAROU  -> LOBIPAI (nome da série no Brasil) (Creepster azul-marinho no papel)
#  RISE / OF THE / SPHINX -> A ASCENSÃO / DO / SPHINX (URW Classico Bold, branca)
# nomes iguais aos do texto do jogo. uso: cartazes2_tex.py entrada.png saida.png (venv ferramentas_traducao)
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
AN = r"analise\\"
BUNGEE = AN + "font_Bungee-Regular.ttf"; CREEP = AN + "font_Creepster-Regular.ttf"
CLASS = r"fontes\URWClassico-Bold.otf"
A = np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(float); out = A.copy()
SS = 4

def mascara(txt, fonte, cap, sx=1.0, track=0.0, bold=0):
    """texto em supersample; devolve máscara 0..1 (recortada na tinta) e linha do topo da maiúscula"""
    f = ImageFont.truetype(fonte, 200); hb = f.getbbox('H'); k = cap * SS / (hb[3] - hb[1])
    f = ImageFont.truetype(fonte, max(8, int(round(200 * k)))); hb = f.getbbox('H')
    W = int(f.getlength(txt) + abs(track) * SS * len(txt) + 80 * SS); H = int(cap * SS * 3)
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); x = 20 * SS; top = cap * SS
    for ch in txt:
        d.text((x, top - hb[1]), ch, font=f, fill=255, stroke_width=bold * SS // 2, stroke_fill=255)
        x += f.getlength(ch) + track * SS
    im = im.resize((max(1, int(W * sx / SS)), H // SS), Image.LANCZOS)
    m = np.asarray(im) / 255.; ys = np.where(m.max(1) > .02)[0]; xs = np.where(m.max(0) > .02)[0]
    return m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1], int(round(top / SS)) - ys[0]

def pinta(img, m, y0, x0, cor):
    h, w = m.shape; reg = img[y0:y0 + h, x0:x0 + w, :3]
    reg[:] = reg * (1 - m[..., None]) + np.asarray(cor, float) * m[..., None]

def dil(m, r):
    return cv2.dilate((m > .5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))).astype(float)

def limpa(img, mk, box):
    """inpaint (Telea) só dentro da célula 'box' = (x0,y0,x1,y1)"""
    x0, y0, x1, y1 = box
    cel = np.clip(img[y0:y1, x0:x1, :3], 0, 255).astype(np.uint8).copy()
    r = cv2.inpaint(cel, (mk[y0:y1, x0:x1] > 0).astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA)
    img[y0:y1, x0:x1, :3] = r

rgb = A[..., :3]; R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
yy = np.arange(1024)[:, None]; xx = np.arange(1024)[None, :]

# DÉCIREBELLE fica no original (pedido do usuário 26/12)

# ---------------- PAPA GAROU ----------------
zona = (yy > 245) & (yy < 290) & (xx > 549) & (xx < 752)   # dentro do papel (236..)
tinta = zona & (rgb.mean(2) < 120) & (B > R)
ys, xs = np.where(tinta); T0, T1, L0, L1 = ys.min(), ys.max(), xs.min(), xs.max(); print('PAPA', T0, T1, L0, L1)
cor_t = np.median(rgb[tinta], 0)
md = cv2.dilate(tinta.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
Y0, Y1 = 238, T1 + 8; V = np.stack([((np.arange(Y0, Y1) - (Y0 + Y1) / 2) / 20.) ** k for k in range(3)], -1)
for x in range(L0 - 4, L1 + 5):
    Ms, Ys = [], []
    for dx in range(-2, 3):
        ok = ~md[Y0:Y1, x + dx]; Ms.append(V[ok]); Ys.append(A[Y0:Y1, x + dx, :3][ok])
    co = np.linalg.lstsq(np.concatenate(Ms), np.concatenate(Ys), rcond=None)[0]
    sel = md[Y0:Y1, x]; out[Y0:Y1, x, :3][sel] = (V @ co)[sel]
w_disp = L1 - L0 + 1 + 6; cap0 = T1 - T0 + 1
for cap in np.arange(cap0, 8, -.5):
    m, _ = mascara("LOBIPAI", CREEP, cap, sx=1.0)
    if m.shape[1] <= w_disp: break
print('  PAPAI cap', cap, 'de', cap0, 'largura', m.shape[1], w_disp)
pinta(out, m, int(round((T0 + T1) / 2 - m.shape[0] / 2)), int(round((L0 + L1) / 2 - m.shape[1] / 2)), cor_t)

# ---------------- RISE OF THE SPHINX ----------------
box = (512, 358, 768, 716)
zona = (yy > 612) & (yy < 680) & (xx > 560) & (xx < 720)   # acima é o rosto
br = zona & (rgb.min(2) > 200)
ys, xs = np.where(br); print('RISE', ys.min(), ys.max(), xs.min(), xs.max())
# linhas: agrupa por faixas de y
prof_y = br.sum(1); faixas = []; dentro = False
for y in range(612, 685):
    if prof_y[y] > 0 and not dentro: ini = y; dentro = True
    if prof_y[y] == 0 and dentro: faixas.append((ini, y - 1)); dentro = False
print('  linhas', faixas)
cor_b = np.median(rgb[br], 0)
mk = cv2.dilate(br.astype(np.uint8), np.ones((5, 5), np.uint8))
limpa(out, mk, box)
(a0, a1), (b0, b1), (c0, c1) = faixas[:3]
cx = (xs.min() + xs.max()) / 2
mS, _ = mascara('SPHINX', CLASS, c1 - c0 + 1, sx=1.12, bold=1)
larg = mS.shape[1]
mA = None
for cap in np.arange(a1 - a0 + 1, 6, -.5):
    mA, _ = mascara('A ASCENSÃO', CLASS, cap, sx=1.12, bold=1)
    if mA.shape[1] <= xs.max() - xs.min() + 1 + 10: break
mD, _ = mascara('DO', CLASS, b1 - b0 + 1, sx=1.12, bold=1)
print('  capA', cap, 'larguras', mA.shape[1], mD.shape[1], mS.shape[1])
# posições: base de cada linha igual à do original (o til sobe acima da linha 1)
pinta(out, mA, a1 + 1 - mA.shape[0], int(round(cx - mA.shape[1] / 2)), cor_b)
pinta(out, mD, b0, int(round(cx - mD.shape[1] / 2)), cor_b)
pinta(out, mS, c0, int(round(cx - mS.shape[1] / 2)), cor_b)
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGBA').save(sys.argv[2]); print('ok')
