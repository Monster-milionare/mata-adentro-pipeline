"""Arte do canal Mata Adentro (12/12/2026): foto 800x800 e banner 2560x1440, desenhados em canvas.
Noite na mata, lua cheia, nevoa, vagalumes e olhos acesos no escuro. Fontes: @fontsource (npm), sem depender de rede."""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = Path(__file__).resolve().parent
FONTES = BASE / "node_modules" / "@fontsource"

HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Titulo;src:url('%LUCK%') format('woff2');}
@font-face{font-family:Texto;font-weight:900;src:url('%NUN%') format('woff2');}
body{margin:0;background:#000}</style></head><body>
<div style="font-family:Titulo">.</div><div style="font-family:Texto;font-weight:900">.</div></body></html>"""

JS = r"""
async ([W,H,modo]) => {
  await document.fonts.load('100px Titulo'); await document.fonts.load('900 60px Texto');
  const cv=document.createElement('canvas'); cv.width=W; cv.height=H; const g=cv.getContext('2d');
  let seed=7; const rnd=()=>{seed=(seed*16807)%2147483647; return seed/2147483647;};
  const lin=(y0,y1,stops)=>{const gr=g.createLinearGradient(0,y0,0,y1); stops.forEach(([o,c])=>gr.addColorStop(o,c)); return gr;};
  // ceu
  g.fillStyle=lin(0,H,[[0,'#06121f'],[0.45,'#0b2a33'],[0.8,'#0d3a2c'],[1,'#071a12']]); g.fillRect(0,0,W,H);
  // estrelas
  for(let i=0;i<(modo==='foto'?60:420);i++){const x=rnd()*W,y=rnd()*H*0.6,r=rnd()*(modo==='foto'?2.2:2.6)+0.4; g.fillStyle='rgba(255,250,220,'+(0.35+rnd()*0.6)+')'; g.beginPath(); g.arc(x,y,r,0,7); g.fill();}
  // lua
  const lx=modo==='foto'?W*0.5:W*0.5, ly=modo==='foto'?H*0.36:H*0.36, lr=modo==='foto'?W*0.27:H*0.2;
  let gr=g.createRadialGradient(lx,ly,lr*0.6,lx,ly,lr*3.2); gr.addColorStop(0,'rgba(255,236,170,0.55)'); gr.addColorStop(0.35,'rgba(255,210,120,0.18)'); gr.addColorStop(1,'rgba(255,200,120,0)');
  g.fillStyle=gr; g.fillRect(0,0,W,H);
  gr=g.createRadialGradient(lx-lr*0.3,ly-lr*0.3,lr*0.1,lx,ly,lr); gr.addColorStop(0,'#fff8dc'); gr.addColorStop(0.7,'#ffe9a8'); gr.addColorStop(1,'#f5cf73');
  g.fillStyle=gr; g.beginPath(); g.arc(lx,ly,lr,0,7); g.fill();
  g.fillStyle='rgba(200,160,80,0.22)'; [[-.3,-.1,.18],[.25,.2,.13],[.05,-.42,.09],[.38,-.25,.07],[-.15,.35,.1]].forEach(([dx,dy,rr])=>{g.beginPath(); g.arc(lx+dx*lr,ly+dy*lr,rr*lr,0,7); g.fill();});
  // arvores em camadas
  function arvoreRedonda(x,base,h,cor){g.fillStyle=cor; g.fillRect(x-h*0.035,base-h*0.55,h*0.07,h*0.55); for(let k=0;k<5;k++){g.beginPath(); g.arc(x+(rnd()-0.5)*h*0.35,base-h*(0.6+rnd()*0.35),h*(0.16+rnd()*0.12),0,7); g.fill();}}
  function palmeira(x,base,h,cor){g.strokeStyle=cor; g.fillStyle=cor; g.lineWidth=h*0.03; g.beginPath(); g.moveTo(x,base); g.quadraticCurveTo(x+h*0.08,base-h*0.5,x+h*0.02,base-h); g.stroke(); const tx=x+h*0.02,ty=base-h;
    for(let k=0;k<9;k++){const a=-Math.PI*0.95+k*(Math.PI*0.9/8)+ (rnd()-0.5)*0.15, L=h*(0.32+rnd()*0.12); g.beginPath(); g.moveTo(tx,ty); g.quadraticCurveTo(tx+Math.cos(a)*L*0.6,ty+Math.sin(a)*L*0.6-h*0.06,tx+Math.cos(a)*L,ty+Math.sin(a)*L+h*0.08); g.lineWidth=h*0.022; g.stroke();}}
  function camada(baseY,hMin,hMax,n,cor){g.fillStyle=cor; g.fillRect(0,baseY,W,H-baseY); for(let i=0;i<n;i++){const x=(i+rnd()*0.8)*W/n, h=hMin+rnd()*(hMax-hMin); (rnd()<0.35?palmeira:arvoreRedonda)(x,baseY+4,h,cor);}}
  const esc=modo==='foto'?1:1;
  if(modo==='foto'){ camada(H*0.74,H*0.25,H*0.42,6,'#0f3a2e'); camada(H*0.84,H*0.25,H*0.4,5,'#082319'); }
  else { camada(H*0.70,H*0.20,H*0.34,22,'#14463a'); camada(H*0.78,H*0.24,H*0.40,16,'#0c2f25'); }
  // nevoa
  for(let i=0;i<3;i++){const y=H*(modo==='foto'?0.78:0.74)+i*H*0.04; const ng=g.createLinearGradient(0,y-H*0.05,0,y+H*0.05); ng.addColorStop(0,'rgba(180,220,210,0)'); ng.addColorStop(0.5,'rgba(180,220,210,0.13)'); ng.addColorStop(1,'rgba(180,220,210,0)'); g.fillStyle=ng; g.fillRect(0,y-H*0.05,W,H*0.1);}
  // primeiro plano
  if(modo==='foto') camada(H*0.93,H*0.18,H*0.3,4,'#03110b'); else camada(H*0.88,H*0.22,H*0.36,12,'#04140d');
  // olhos no escuro
  function olhos(x,y,s,cor,brilho){ for(const dx of [-1,1]){ const ex=x+dx*s*1.25; const og=g.createRadialGradient(ex,y,0,ex,y,s*2.6); og.addColorStop(0,brilho); og.addColorStop(1,'rgba(0,0,0,0)'); g.fillStyle=og; g.beginPath(); g.arc(ex,y,s*2.6,0,7); g.fill();
      g.fillStyle=cor; g.beginPath(); g.ellipse(ex,y,s,s*0.55,dx*0.22,0,7); g.fill(); g.fillStyle='#120800'; g.beginPath(); g.ellipse(ex,y,s*0.22,s*0.55,0,0,7); g.fill(); g.fillStyle='rgba(255,255,255,0.85)'; g.beginPath(); g.arc(ex-s*0.35,y-s*0.2,s*0.14,0,7); g.fill(); } }
  // vagalumes
  for(let i=0;i<(modo==='foto'?14:60);i++){const x=rnd()*W,y=H*(0.55+rnd()*0.4),r=(modo==='foto'?3:4)+rnd()*4; const fg=g.createRadialGradient(x,y,0,x,y,r*4); fg.addColorStop(0,'rgba(220,255,140,0.95)'); fg.addColorStop(1,'rgba(220,255,140,0)'); g.fillStyle=fg; g.beginPath(); g.arc(x,y,r*4,0,7); g.fill();}
  function texto(t,x,y,size,fonte,fill,stroke,lw){ g.font=(fonte==='Titulo'?'':'900 ')+size+'px '+fonte; g.textAlign='center'; g.textBaseline='middle'; g.lineJoin='round';
    g.lineWidth=lw; g.strokeStyle=stroke; g.strokeText(t,x,y); if(typeof fill!=='string'){ g.fillStyle=fill; } else g.fillStyle=fill; g.fillText(t,x,y); }
  if(modo==='foto'){
    g.fillStyle='#020c07'; [[0.5,0.86,0.36],[0.22,0.92,0.26],[0.78,0.92,0.26],[0.36,0.74,0.2],[0.64,0.74,0.2],[0.5,0.68,0.17]].forEach(([x,y,r])=>{g.beginPath(); g.arc(W*x,H*y,W*r,0,7); g.fill();});
    olhos(W*0.5,H*0.74,W*0.1,'#ffc21a','rgba(255,190,40,0.6)');
  } else {
    olhos(W*0.13,H*0.83,26,'#ffc21a','rgba(255,190,40,0.5)');
    olhos(W*0.86,H*0.86,22,'#ff5a2a','rgba(255,90,40,0.5)');
    olhos(W*0.70,H*0.92,16,'#9dff6a','rgba(150,255,100,0.45)');
    // titulo (area segura: 1546x423 no centro)
    const cx=W/2, cy=H/2;
    const tg=g.createLinearGradient(0,cy-120,0,cy+60); tg.addColorStop(0,'#fff1a8'); tg.addColorStop(0.5,'#ffc23a'); tg.addColorStop(1,'#ff7a1a');
    g.shadowColor='rgba(0,0,0,0.6)'; g.shadowBlur=30;
    texto('MATA ADENTRO',cx,cy-30,210,'Titulo',tg,'#1a0d04',26);
    g.shadowBlur=0;
    texto('LENDAS DO BRASIL  •  VOCÊ ESCOLHE O FINAL',cx,cy+120,62,'Texto','#f4ffe9','#06140e',14);
  }
  return cv.toDataURL('image/png');
}"""

if __name__ == "__main__":
    html = HTML.replace("%LUCK%", (FONTES / "luckiest-guy" / "files" / "luckiest-guy-latin-400-normal.woff2").as_uri()) \
               .replace("%NUN%", (FONTES / "nunito" / "files" / "nunito-latin-900-normal.woff2").as_uri())
    pag = BASE / "previas" / "_arte.html"
    pag.parent.mkdir(exist_ok=True)
    pag.write_text(html, encoding="utf-8")
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(); pg.goto(pag.as_uri()); pg.wait_for_timeout(800)
        for nome, W, H in (("foto", 800, 800), ("banner", 2560, 1440)):
            d = pg.evaluate(JS, [W, H, nome])
            (BASE / "previas" / f"canal_{nome}.png").write_bytes(base64.b64decode(d.split(",", 1)[1]))
            print("ok", nome)
        br.close()
    pag.unlink()
