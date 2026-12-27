import cv2,numpy as np
h=cv2.imread('saida/frota.png')
def q(t): return cv2.imread(f'q/{t}.png')
def remenda(a,b,x0,y0,x1,y1,m=10):
    """troca o retângulo de a pelo mesmo retângulo de b, com borda suave"""
    k=np.zeros(a.shape[:2],np.float32); k[y0+m:y1-m,x0+m:x1-m]=1; k=cv2.GaussianBlur(k,(0,0),m/2.5)[...,None]
    return np.clip(a*(1-k)+b*k,0,255).astype(np.uint8)
def cab(v):
    v=v.copy(); r=h[10:104,2024:2520]; v[12:106,2024:2520]=r; return v
T={}
T['painel']=cab(q('353.0'))
T['rota']=cab(remenda(q('206.55'),q('207.2'),930,610,1050,730))
T['frota-dia']=cab(remenda(q('298.0'),q('296.0'),905,370,1030,485))
T['roteirizacao']=cab(remenda(q('165.4'),q('166.5'),1600,425,1710,520))
T['cubagem']=cab(remenda(q('208.5'),q('209.4'),765,440,860,545))
T['mapa']=cab(remenda(q('36.6'),q('32.3'),560,170,680,285))
for n in T: cv2.imwrite(f'fim_{n}.png',T[n])
if __name__=='__main__':
    c=lambda n,x,y,w=760,hh=330: T[n][y:y+hh,x:x+w]
    cv2.imwrite('ver5.jpg',np.vstack([np.hstack([c('rota',640,500),c('frota-dia',600,250),c('roteirizacao',1300,330)]),np.hstack([c('cubagem',420,340),c('mapa',430,100),c('mapa',430,860)]),np.hstack([c('painel',1800,0),c('mapa',1190,860),c('painel',400,300)])]),[1,90])
# ---- mapa geral: moldura nítida do sistema + mapa do vídeo ----
H=cv2.imread('saida/mapa.png'); v=T['mapa']; m=v[252:1096,441:2460]
X,Y,W,Hh=446.3,249.5,2064.1,867.8; ins=2.2
x0,y0,x1,y1=[int(round(k)) for k in (X+ins,Y+ins,X+W-ins,Y+Hh-ins)]
mm=cv2.resize(m,(x1-x0,y1-y0),interpolation=cv2.INTER_LANCZOS4)
mk=np.zeros(((y1-y0)*4,(x1-x0)*4),np.uint8); r=20*4; hh,ww=mk.shape
cv2.rectangle(mk,(r,0),(ww-r,hh),255,-1); cv2.rectangle(mk,(0,r),(ww,hh-r),255,-1)
for cx,cy in ((r,r),(ww-r,r),(r,hh-r),(ww-r,hh-r)): cv2.circle(mk,(cx,cy),r,255,-1)
mk=(cv2.resize(mk,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)/255.)[...,None]
H=H.copy(); H[y0:y1,x0:x1]=(H[y0:y1,x0:x1]*(1-mk)+mm*mk).astype(np.uint8)
T['mapa']=H; cv2.imwrite('fim_mapa.png',H)
