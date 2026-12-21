# Banner del reto de la semana: Omega en Sol menor (Arpegios en tresillos),
# «Omega Exercise 7» de Mauricio Murua, tresillos a 120. Mismo
# diseño que reto-jamming; el cuadro es la app de verdad (arnés
# tool/capturas_tienda/reto_semana_test.dart, pantalla completa: partitura y
# TAB juntas), uno por idioma.
# python3 fuente/banner.py <idioma>   (desde flyers/reto-omega-sol-menor/)
import sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T='/home/user/mtm-website/tools/social/tipos/'
DJ='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
lang=sys.argv[1] if len(sys.argv)>1 else 'es'
TX={'es':('RETO DE LA SEMANA','Arpegios en tresillos:','Omega en Sol menor','Mauricio Murua · Gm  Eb  F  D  Gm  A°  F  F#°  Gm','Archivo de TAB gratis','DESCÁRGALO Y ÁBRELO EN LA APP'),
    'en':('CHALLENGE OF THE WEEK','Triplet arpeggios:','Omega in G minor','Mauricio Murua · Gm  Eb  F  D  Gm  A°  F  F#°  Gm','Free TAB file','DOWNLOAD IT AND OPEN IT IN THE APP')}[lang]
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
for ch,x,y,s in [('♪',60,500,90),('♫',960,1150,100),('♪',990,450,60),('♫',30,840,70),('♩',50,1150,70)]:
    ld.text((x,y),ch,font=ImageFont.truetype(DJ,s),fill=(240,200,120,60))
bg.paste(lay,(0,0),lay)
# El cuadro: la app en pantalla completa (las teclas de arriba y los dos
# los tres primeros sistemas, Gm / Eb F / D: partitura y TAB; los
# sistemas del Omega son más largos, por eso el cuadro va algo más angosto).
p=Image.open(f'fuente/cuadro-{lang}.jpg').convert('RGB')
p=p.crop((0,545,1080,1790))
ancho=660; p=p.resize((ancho,int(p.height*ancho/p.width)),Image.LANCZOS)
m=Image.new('L',p.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255)
x=(W-p.width)//2; y=458
s=Image.new('L',bg.size,0); s.paste(m,(x+16,y+24)); s=s.filter(ImageFilter.GaussianBlur(22))
bg.paste((0,0,0),(0,0),s.point(lambda v:int(v*0.75)))
bg.paste(p,(x,y),m)
d=ImageDraw.Draw(bg)
d.rounded_rectangle((x-3,y-3,x+p.width+2,y+p.height+2),28,outline=GOLD,width=4)
def c(y,txt,font,fill):
    w=d.textlength(txt,font=font); d.text(((W-w)/2+3,y+4),txt,font=font,fill=(0,0,0)); d.text(((W-w)/2,y),txt,font=font,fill=fill)
fb=f('BarlowCondensed-600.ttf',58); t=TX[0]; tw=d.textlength(t,font=fb)
x0=(W-tw)/2-60; x1=W-x0
d.polygon([(x0-40,70),(x0,70),(x0,160),(x0-40,160),(x0-14,115)],fill=(150,110,40))
d.polygon([(x1+40,70),(x1,70),(x1,160),(x1+40,160),(x1+14,115)],fill=(150,110,40))
d.rounded_rectangle((x0,62,x1,168),14,fill=GOLD); d.text(((W-tw)/2,76),t,font=fb,fill=(20,12,4))
c(192,TX[1],f('Cinzel-900.ttf',60),GL)
# El nombre, lo más grande que quepa (márgenes de 60 px).
n=92
while d.textlength(TX[2],font=f('Cinzel-900.ttf',n))>W-120: n-=2
c(262,TX[2],f('Cinzel-900.ttf',n),WH)
c(388,TX[3],f('BarlowCondensed-500.ttf',42),MU)
c(1240,TX[4],f('BarlowCondensed-600.ttf',56),WH)
fb=f('BarlowCondensed-600.ttf',46); tw=d.textlength(TX[5],font=fb)
bx0=(W-tw)/2-60; by0=1330
d.rounded_rectangle((bx0+4,by0+8,W-bx0+4,by0+104),50,fill=(0,0,0))
d.rounded_rectangle((bx0,by0,W-bx0,by0+96),48,fill=GOLD,outline=GL,width=3)
d.text(((W-tw)/2,by0+22),TX[5],font=fb,fill=(15,10,4))
bg.save(f'{lang}.jpg',quality=85,optimize=True,progressive=True)
