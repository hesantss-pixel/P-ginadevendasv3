# Telas da página (v9.1, 27/12/2026): quadros nítidos do vídeo + capturas do sistema em resolução dobrada.
import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFilter
D='/home/claude/pagina-v9/site/img/telas/'
def ab(p): return Image.open(p).convert('RGB')
def salva(im,n,q=84):
    im.save(D+n+'.webp','WEBP',quality=q,method=6); print(n,im.size,os.path.getsize(D+n+'.webp')//1024,'KB')
fonte={'painel':'fim_painel.png','pedidos':'saida/pedidos.png','mapa':'fim_mapa.png','roteirizacao':'fim_roteirizacao.png','cubagem':'fim_cubagem.png','rota':'fim_rota.png','frota':'saida/frota.png'}
I={n:ab(p) for n,p in fonte.items()}; I['frota-dia']=ab('fim_frota-dia.png'); I['cidades']=ab('saida/pedidos-cidades.png')
for n in fonte: salva(I[n].crop((4,3,2556,1193)),n)
# topo, computador: 2130 x 1190 (sem o menu lateral)
for n,o,x in (('filme-1','cidades',413),('filme-2','mapa',413),('filme-3','frota-dia',392),('filme-5','rota',392)): salva(I[o].crop((x,3,x+2130,1193)),n)
# topo, celular: 4 por 3, mais perto
for n,o,c in (('filme-1','cidades',(430,398,1486,1190)),('filme-2','mapa',(436,110,1876,1190)),('filme-3','frota-dia',(424,110,1864,1190)),('filme-5','rota',(424,110,1864,1190))):
    im=I[o].crop(c); salva(im if im.width<1300 else im.resize((1280,960),Image.LANCZOS),n+'-mob',82)
# celulares do motorista
def cels(W,H,alt):
    base=Image.new('RGB',(W,H),(234,239,246)); L=[]
    for n in ('motorista-topo','motorista-lista'):
        im=ab(f'saida/{n}.png'); L.append(im.resize((round(im.width*alt/im.height),alt),Image.LANCZOS))
    gap=round(alt*.07); x=(W-sum(c.width for c in L)-gap)//2; y=(H-alt)//2
    for c in L:
        r=round(c.width*.09); k=4; mask=Image.new('L',(c.width*k,c.height*k),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,c.width*k-1,c.height*k-1),r*k,fill=255); mask=mask.resize(c.size,Image.LANCZOS)
        s=Image.new('L',(c.width+120,c.height+120),0); ImageDraw.Draw(s).rounded_rectangle((60,78,c.width+60,c.height+78),r,fill=70); s=s.filter(ImageFilter.GaussianBlur(30)); base.paste((13,27,46),(x-60,y-60),s)
        b=8; mb=Image.new('L',((c.width+2*b)*k,(c.height+2*b)*k),0); ImageDraw.Draw(mb).rounded_rectangle((0,0,mb.width-1,mb.height-1),(r+b)*k,fill=255); mb=mb.resize((c.width+2*b,c.height+2*b),Image.LANCZOS); base.paste((13,27,46),(x-b,y-b),mb)
        base.paste(c,(x,y),mask); x+=c.width+gap
    return base
salva(cels(2130,1190,1080),'filme-4'); salva(cels(1280,960,890),'filme-4-mob',82)
for a,b in (('motorista-lista','motorista-lista'),('motorista-baixa','motorista-baixa'),('motorista-topo','motorista-localizacao')): salva(ab(f'saida/{a}.png'),b)
salva(I['rota'].crop((424,196,2478,1108)),'rota-localizacao'); salva(I['rota'].crop((424,186,1864,1194)).resize((1200,840),Image.LANCZOS),'rota-localizacao-cel',82)
