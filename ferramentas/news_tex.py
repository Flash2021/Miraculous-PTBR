import sys
from PIL import Image,ImageDraw,ImageFont
F='fontes/Anton-Regular.ttf'
SX=434/515
def size_for(cap):
    for s in range(40,200):
        f=ImageFont.truetype(F,s); b=f.getbbox('H')
        if b[3]-b[1]>=cap: return f
def line(txt,color,cap=76):
    f=size_for(cap); b=f.getbbox(txt)
    w,h=b[2]-b[0]+4,b[3]-b[1]+4
    L=Image.new('L',(w*4,h*4),0); d=ImageDraw.Draw(L)
    f4=ImageFont.truetype(F,f.size*4); b4=f4.getbbox(txt)
    d.text((-b4[0]+8,-b4[1]+8),txt,font=f4,fill=255)
    L=L.resize((round(w*SX),h),Image.LANCZOS)
    bb=L.getbbox(); return L.crop(bb)
def paste(im,txt,top,cx,color):
    m=line(txt,color); x=round(cx-m.width/2)
    col=Image.new('RGB',m.size,color); im.paste(col,(x,top),m); return x,x+m.width
if __name__=='__main__':
    im=Image.open(sys.argv[1]).convert('RGBA')
    mode=sys.argv[3]
    if mode=='test':
        rgb=im.convert('RGB')
        for txt,top,cx in [('LADYBUG SAVES',140,(43+476)/2),('PARIS AGAIN !',231,(73+446)/2)]:
            print(paste(rgb,txt,top,cx,(255,0,0)))
        rgb.crop((0,100,512,330)).resize((1024,460)).save(sys.argv[2])

def make_pt(src,dst):
    im=Image.open(src).convert('RGBA'); px=im.load()
    # apaga 135..312, x 30..490 interpolando por linha
    for y in range(134,313):
        l=[px[x,y] for x in range(22,30)]; r=[px[x,y] for x in range(484,492)]
        L=tuple(sum(c[i] for c in l)/len(l) for i in range(4)); R=tuple(sum(c[i] for c in r)/len(r) for i in range(4))
        for x in range(30,484):
            t=(x-30)/(484-30); px[x,y]=tuple(round(L[i]*(1-t)+R[i]*t) for i in range(4))
    rgb=im.convert('RGB')
    out=[paste(rgb,'LADYBUG SALVA',142,(43+476)/2-1,(57,56,57)), paste(rgb,'PARIS DE NOVO!',233,(43+476)/2-1,(57,56,57))]
    a=im.split()[3]; res=rgb.convert('RGBA'); res.putalpha(a); res.save(dst); return out
