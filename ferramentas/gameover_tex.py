# GAME OVER -> FIM DE JOGO (Bebas Neue branca sobre preto, mesma altura; reduz se não couber)
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
BEBAS = r"analise\font_BebasNeue-Regular.ttf"
A = np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(float)
w = A[..., :3].max(2) > 40; ys, xs = np.where(w); T0, T1, L0, L1 = ys.min(), ys.max(), xs.min(), xs.max()
print('original', T0, T1, L0, L1, 'cor', np.median(A[A[..., :3].min(2) > 200][:, :3], 0))
SS = 4; txt = 'FIM DE JOGO'
for cap in np.arange(T1 - T0 + 1, 40, -1):
    f = ImageFont.truetype(BEBAS, 400); hb = f.getbbox('H'); f = ImageFont.truetype(BEBAS, int(round(400 * cap * SS / (hb[3] - hb[1])))); hb = f.getbbox('H')
    W = int(f.getlength(txt)) + 40 * SS; im = Image.new('L', (W, int(cap * SS * 1.6)), 0)
    ImageDraw.Draw(im).text((20 * SS, -hb[1] + 10 * SS), txt, font=f, fill=255)
    m = np.asarray(im.resize((W // SS, im.size[1] // SS), Image.LANCZOS)) / 255.
    yy, xx = np.where(m > .02); m = m[yy.min():yy.max() + 1, xx.min():xx.max() + 1]
    if m.shape[1] <= 1000: break
print('cap', cap, 'de', T1 - T0 + 1, 'largura', m.shape[1])
out = A.copy(); out[..., :3] = 0
cy = (T0 + T1) / 2; y0 = int(round(cy - m.shape[0] / 2)); x0 = int(round(512 - m.shape[1] / 2))
out[y0:y0 + m.shape[0], x0:x0 + m.shape[1], :3] = 255 * m[..., None]
Image.fromarray(out.astype(np.uint8), 'RGBA').save(sys.argv[2]); print('ok')
