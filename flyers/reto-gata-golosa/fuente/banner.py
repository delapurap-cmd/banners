# Banner del reto de la semana: la hoja en papel sobre madera.
# python3 fuente/banner.py <idioma>
import sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
T='/home/user/web-v4/tools/social/tipos/'
DJ='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
lang=sys.argv[1] if len(sys.argv)>1 else 'es'
TX={'es':('RETO DE LA SEMANA','Pasillo · Fulgencio García','Partitura y tablatura gratis','DESCÁRGALA Y ÁBRELA EN LA APP'),
    'en':('CHALLENGE OF THE WEEK','Colombian pasillo · Fulgencio García','Free sheet music and tab','DOWNLOAD IT AND OPEN IT IN THE APP')}[lang]
W,H=1080,1490
GOLD=(207,166,72); GL=(240,210,130); WH=(246,240,226); MU=(214,200,175)
def f(n,s): return ImageFont.truetype(T+n,s)
random.seed(7)
bg=Image.new('RGB',(W,H)); d=ImageDraw.Draw(bg)
for y in range(H):
    t=y/H; d.line((0,y,W,y),fill=(int(40-14*t),int(24-10*t),int(13-6*t)))
for i in range(240):
    y=random.randint(0,H); a=random.randint(4,14)
    d.line((0,y,W,y+random.randint(-30,30)),fill=(48+a,28+a//2,14),width=random.randint(1,3))
bg=bg.filter(ImageFilter.GaussianBlur(2))
glow=Image.new('L',(W,H),0); ImageDraw.Draw(glow).ellipse((60,380,W-60,1300),fill=120); glow=glow.filter(ImageFilter.GaussianBlur(140))
bg.paste(Image.new('RGB',(W,H),(170,120,50)),(0,0),glow)
vig=Image.new('L',(W,H),170); ImageDraw.Draw(vig).ellipse((-150,-100,W+150,H+100),fill=0); vig=vig.filter(ImageFilter.GaussianBlur(120))
bg.paste((0,0,0),(0,0),vig)
lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
for ch,x,y,s in [('♪',80,420,90),('♫',940,1180,100),('♪',990,330,60),('♫',40,800,70),('♩',60,1170,70)]:
    ld.text((x,y),ch,font=ImageFont.truetype(DJ,s),fill=(240,200,120,60))
bg.paste(lay,(0,0),lay)
def hoja(src,ancho,ang,rec):
    p=Image.open(src).convert('RGB')
    if 'hoja-0' in src:  # el tempo en la partitura, como en una hoja de verdad
        dd=ImageDraw.Draw(p)
        dd.text((215,470),'♩',font=ImageFont.truetype(DJ,120),fill=(0,0,0))
        dd.text((300,500),'= 120',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',78),fill=(0,0,0))
    p=p.crop(rec)
    p=ImageChops.multiply(p,Image.new('RGB',p.size,(255,248,232)))
    p=p.resize((ancho,int(p.height*ancho/p.width)),Image.LANCZOS)
    m=Image.new('L',p.size,255)
    return p.rotate(ang,resample=Image.BICUBIC,expand=True), m.rotate(ang,expand=True)
def poner(img,mask,x,y):
    s=Image.new('L',bg.size,0); s.paste(mask,(x+18,y+26)); s=s.filter(ImageFilter.GaussianBlur(22))
    bg.paste((0,0,0),(0,0),s.point(lambda v:int(v*0.75)))
    bg.paste(img,(x,y),mask)
b,bm=hoja('fuente/reto-hoja-1.png',800,6,(0,500,3720,3300)); poner(b,bm,190,470)
a,am=hoja('fuente/reto-hoja-0.png',860,-3,(0,120,3720,3150)); poner(a,am,95,420)
d=ImageDraw.Draw(bg)
def c(y,txt,font,fill):
    w=d.textlength(txt,font=font); d.text(((W-w)/2+3,y+4),txt,font=font,fill=(0,0,0)); d.text(((W-w)/2,y),txt,font=font,fill=fill)
fb=f('BarlowCondensed-600.ttf',58); t=TX[0]; tw=d.textlength(t,font=fb)
x0=(W-tw)/2-60; x1=W-x0
d.polygon([(x0-40,70),(x0,70),(x0,160),(x0-40,160),(x0-14,115)],fill=(150,110,40))
d.polygon([(x1+40,70),(x1,70),(x1,160),(x1+40,160),(x1+14,115)],fill=(150,110,40))
d.rounded_rectangle((x0,62,x1,168),14,fill=GOLD); d.text(((W-tw)/2,76),t,font=fb,fill=(20,12,4))
c(205,'La gata golosa',f('Cinzel-900.ttf',92),WH)
c(318,TX[1],f('BarlowCondensed-500.ttf',42),MU)
c(1235,TX[2],f('BarlowCondensed-600.ttf',56),WH)
fb=f('BarlowCondensed-600.ttf',46); tw=d.textlength(TX[3],font=fb)
bx0=(W-tw)/2-60; by0=1330
d.rounded_rectangle((bx0+4,by0+8,W-bx0+4,by0+104),50,fill=(0,0,0))
d.rounded_rectangle((bx0,by0,W-bx0,by0+96),48,fill=GOLD,outline=GL,width=3)
d.text(((W-tw)/2,by0+22),TX[3],font=fb,fill=(15,10,4))
bg.save(f'{lang}.jpg',quality=95)
