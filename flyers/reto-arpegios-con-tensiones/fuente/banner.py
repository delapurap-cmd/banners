# Banner del reto de la semana: Arpegios con tensiones · Sol menor armónica
# (tresillos a 120, 9.ª y 11.ª). Mismo diseño que reto-jamming; el cuadro es
# la app de verdad (arnés tool/capturas_tienda/reto_semana_test.dart,
# pantalla completa: partitura y TAB juntas), uno por idioma. Abajo: el reto
# gratis en morethanmodes.com/partituras y la app (Google Play, App Store).
# El nombre sale de fuente/titulo.json (el mismo de mtm-rueda/tienda/reto-omega).
# python3 fuente/banner.py <idioma>   (desde flyers/reto-arpegios-con-tensiones/)
import sys, random, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T='/home/user/mtm-website/tools/social/tipos/'
DJ='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
lang=sys.argv[1] if len(sys.argv)>1 else 'es'
NOMBRE=json.load(open('fuente/titulo.json'))
linea1,linea2=[x.strip() for x in NOMBRE[lang].split('·')]
ACORDES='Gm  Eb  F  D  Gm  A°  F  F#°  Gm'
TX={'es':('RETO DE LA SEMANA',linea1,linea2,NOMBRE['sub_es']+' · '+ACORDES,'Descarga el reto gratis en','morethanmodes.com/partituras','Descarga la app',('DISPONIBLE EN','Google Play'),('Consíguelo en el','App Store')),
    'en':('CHALLENGE OF THE WEEK',linea1,linea2,NOMBRE['sub_en']+' · '+ACORDES,'Download the challenge free at','morethanmodes.com/partituras','Download the app',('GET IT ON','Google Play'),('Download on the','App Store'))}[lang]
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
ancho=600; p=p.resize((ancho,int(p.height*ancho/p.width)),Image.LANCZOS)
m=Image.new('L',p.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255)
x=(W-p.width)//2; y=452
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
RB='/home/user/mtm-website/tools/social/tipos/Roboto-Black.ttf'
RM='/home/user/mtm-website/tools/social/tipos/Roboto-Medium.ttf'
fin=y+p.height
c(fin+22,TX[4],f('BarlowCondensed-500.ttf',44),MU)
n=60
while d.textlength(TX[5],font=f('BarlowCondensed-600.ttf',n))>W-120: n-=2
c(fin+70,TX[5],f('BarlowCondensed-600.ttf',n),GL)
c(fin+152,TX[6],f('BarlowCondensed-600.ttf',48),WH)
def insignia(chica,grande,play):
    ancho,alto=380,112
    im=Image.new('RGBA',(ancho,alto),(0,0,0,0)); dd=ImageDraw.Draw(im)
    dd.rounded_rectangle((0,0,ancho-1,alto-1),radius=20,fill=(0,0,0,255),outline=(166,166,166,255),width=3)
    x0,y0,lado=24,26,60
    if play:
        a,b,cc=(x0,y0),(x0,y0+lado),(x0+lado*0.92,y0+lado/2); m=(x0+lado*0.42,y0+lado/2)
        dd.polygon([a,m,b],fill=(0,160,255))
        dd.polygon([a,(x0+lado*0.68,y0+lado*0.33),m],fill=(0,240,118))
        dd.polygon([b,m,(x0+lado*0.68,y0+lado*0.67)],fill=(255,58,68))
        dd.polygon([m,(x0+lado*0.68,y0+lado*0.33),cc,(x0+lado*0.68,y0+lado*0.67)],fill=(255,213,0))
    else:
        dd.rounded_rectangle((x0,y0,x0+lado,y0+lado),radius=14,fill=(24,146,245))
        cx,bl=x0+lado/2,(255,255,255)
        dd.line([(cx-3,y0+12),(x0+13,y0+lado-13)],fill=bl,width=6)
        dd.line([(cx+3,y0+12),(x0+lado-13,y0+lado-13)],fill=bl,width=6)
        dd.line([(x0+10,y0+lado-23),(x0+lado-10,y0+lado-23)],fill=bl,width=5)
    tx=x0+lado+18; f2=ImageFont.truetype(RB,44)
    while dd.textlength(grande,font=f2)>ancho-tx-14: f2=ImageFont.truetype(RB,f2.size-2)
    dd.text((tx,20),chica,font=ImageFont.truetype(RM,22),fill=(255,255,255))
    dd.text((tx,44),grande,font=f2,fill=(255,255,255))
    return im
gp=insignia(*TX[7],True); ap=insignia(*TX[8],False)
by=fin+212; bx=(W-(gp.width+ap.width+30))//2
bg.paste(gp,(bx,by),gp); bg.paste(ap,(bx+gp.width+30,by),ap)
bg.save(f'{lang}.jpg',quality=85,optimize=True,progressive=True)
