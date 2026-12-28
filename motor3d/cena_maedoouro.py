"""Voce nasceu como a Mae do Ouro: 13 planos."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][n] - .06
    def i(k): return F[k]["ini"] - .05
    c = [("nasceu", 0), ("cruza", i("bola")), ("cai", w("bola", "onde")), ("engana", i("regra")), ("sobe", i("homem")), ("pa", w("homem", "atr")), ("circulos", i("voa")),
         ("para", w("voa", "at")), ("casa", i("casa")), ("mae", w("casa", "constru") - .9), ("brilha", i("voto")), ("apaga", [x[1] for x in F["voto"]["palavras"] if x[0].strip(":.,").lower() == "b"][0] - .06), ("voto", w("voto", "comenta"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas da cena
def dama(loc=(0, 0, 0), giro=0, esc=1.15, en=18):
    g = Gente(loc, giro, esc, pele=(.75, .42, .13), roupa=(.9, .55, .06), calca=(.8, .45, .05), iris=(1, .65, .05), brilho=.9, nome="mdo", sobr=(.35, .16, .02))
    g.orelhas(); ca = mat("mdocab", (1, .6, .08), .4, emis=.45, cor2=(1, .82, .3), escala=9)
    bola(ca, (0, .09, .09), (.41, .36, .34), pai=g.cab, seg=40)
    for k in (-1, 1):
        for j in range(3): tubo(ca, [(k * .22, .02 + j * .08, .3), (k * (.43 + .02 * j), .02 + j * .09, .02), (k * (.4 + .05 * j), .06 + j * .09, -.32), (k * (.5 + .05 * j), .1 + j * .1, -.62)], [.05, .085, .065, .015], g.cab)
    for a in (-.8, -.4, 0, .4, .8): bola(ca, (.33 * sin(a), -.3 * cos(a), .26), (.1, .05, .075), (0, -.5 * a, a), g.cab, 18)
    bola(mat("joia", (1, .75, .2), .2, emis=1.2), (0, -.34, .25), .035, pai=g.cab, seg=16)
    tubo(mat("vestido", (.85, .48, .04), .55, emis=.12, bump=.4, escala=20), [(0, 0, .15), (0, 0, -.1), (0, 0, -.45)], [.19, .27, .42], g.corpo, 10)
    luz("POINT", (0, -.55, .95), en, (1, .66, .2), .3, pai=g.corpo); return g


def orbe(loc, r=.3, en=120, semente=4):
    """A bola de fogo dourado. devolve mover(p, t, vida)."""
    e = vazio(loc); m = mat_fogo("fogoouro", .9, ((1, .85, .35), (1, .55, .05), (.8, .25, .01)))
    bola(mat("nucleo", (1, .76, .25), .4, emis=1.4, nevoa=False), (0, 0, 0), r, pai=e)
    R = random.Random(semente); L = [(gota(m, (0, 0, 0), 1, pai=e), R.uniform(0, 9), Vector((R.uniform(-1, 1), R.uniform(-.6, 1), R.uniform(-.7, 1))).normalized()) for _ in range(34)]
    lz = luz("POINT", (0, -r * 1.7, 0), en, (1, .62, .15), r, pai=e)
    def mover(p, t, vida=1, rastro=(0, 0, .6)):
        e.location = p; e.scale = (max(.001, vida),) * 3; lz.data.energy = en * vida * (1 + .12 * sin(t * 13))
        for o, f, d in L:
            q = (d + Vector(rastro) + Vector((.3 * sin(t * 7 + f), 0, .3 * sin(t * 6 + f * 2)))).normalized()
            o.location = d * r * .65; o.rotation_euler = q.to_track_quat("Z", "Y").to_euler(); o.scale = (r * .3, r * .3, r * (1.3 + .5 * sin(t * 9 + f)))
    mover(loc, 0); return mover


def pepitas(x, y, n=26, semente=6, r=.55):
    R = random.Random(semente); m = mat("pepita", (1, .62, .08), .25, emis=.55, bump=.8, escala=14)
    for i in range(n):
        a, d = R.uniform(0, 6.28), R.uniform(0, r); s = R.uniform(.05, .12); bola(m, (x + d * cos(a), y + d * sin(a), altura(x, y) + .04 + (r - d) * .22), (s, s * .8, s * .7), (R.random(), R.random(), R.random() * 3), seg=10)


def casinha(x, y):
    """Casa de barro com telhado, janela acesa e porta. Devolve o no para tombar."""
    e = vazio((x, y, 0)); pa_ = mat("barro", (.55, .3, .16), .9, bump=.6, escala=9, cor2=(.66, .42, .24)); te = mat("telha", (.3, .07, .03), .8, bump=.8, escala=12); ma = mat("porta", (.04, .11, .17), .6)
    caixa(pa_, (0, 0, .85), (2.5, 1.6, 1.7), pai=e)
    for k in (-1, 1): caixa(te, (k * .68, 0, 2.02), (1.62, 2.0, .14), (0, k * .5, 0), e)
    caixa(pa_, (0, 0, 1.85), (1.3, 1.5, .4), pai=e); caixa(ma, (-.55, -.81, .65), (.6, .08, 1.3), pai=e)
    caixa(mat("janela", (1, .66, .24), .5, emis=1.1), (.6, -.81, 1.0), (.55, .06, .5), pai=e)
    caixa(ma, (.6, -.85, 1.0), (.05, .03, .52), pai=e); caixa(ma, (.6, -.85, 1.0), (.57, .03, .05), pai=e)
    luz("POINT", (.6, -1.15, 1.0), 14, (1, .55, .18), .15, pai=e); return e


def serra(semente, nev=((.012, .02, .06), .022), estrelas=True, livre=1.0, forca=1.2):
    r = campo(semente, livre, nev=nev, forca=forca, estrelas=estrelas, tufos=420)
    ped = mat("pedra", (.13, .11, .1), .9, bump=1, escala=6, cor2=(.23, .2, .17))
    for _ in range(14):
        x = r.choice((-1, 1)) * r.uniform(1.8, 5); y = r.uniform(.5, 8); s = r.uniform(.18, .55); bola(ped, (x, y, altura(x, y)), (s * 1.3, s, s * .8), (r.random() * .4, r.random() * .4, r.random() * 3), seg=14)
    return r


def cavador(loc, giro=0):
    g = homem(loc, giro); e = vazio((0, -.02, -.02), g.maos[1])
    tubo(mat("madeira", (.12, .055, .025), .5), [(0, 0, .3), (0, 0, -.45)], [.022, .022], e)
    caixa(mat("ferro", (.16, .17, .19), .35), (0, 0, -.56), (.2, .04, .24), pai=e); g.pa = e; return g


# ------------------------------------------------------------ planos
def nasceu(D):
    serra(3); g = dama(); luz("AREA", (2, 3, 3), 180, LUA, 1.6, (0, 0, 1.4)); luz("AREA", (-1.8, -2.8, 2), 28, QUENTE, 1.4, (0, 0, 1.5)); an = particulas("polen", 60, (-1.2, 1.2, -1.2, 1, .6, 2.6)); k = Camera(48, g.cab, 2.0)
    def anim(t, u):
        a = suave(.05, .4, t); g.olhar(.15 * sin(t * 2), 0, abre=a, susto=.2 * suave(.4, .7, t)); g.falar(.06, .02, t > .7); g.cab.rotation_euler = (0, .09 * sin(t * 1.6), 0); an(t)
        k.solta((.05, mix(-2.9, -2.45, suave(0, 1, u)), 1.55), (0, 0, 1.52), t)
    return anim


def cruza(D):
    serra(7, ((.01, .022, .07), .015), livre=.5); ceu_lua((5.5, 30, 13), 1.3); mv = orbe((0, 4, 3), .42, 420); corre = agua((0, .8, .03), (7, 5.5)); luz("AREA", (-3, 6, 5), 260, LUA, 2.4, (0, 2, 0)); k = Camera(24, None)
    def anim(t, u):
        x = mix(-2.0, 1.8, u); z = 2.0 + .9 * sin(u * pi); corre(t); mv((x, 4.2, z), t, 1, (-2.2, 0, -.2)); k.solta((0, -5.2, 1.3), (x * .3, 3, 1.5), t)
    return anim


def cai(D):
    serra(11, livre=1.4); mv = orbe((0, 1, 5), .26, 220); pepitas(0, .6, 34, r=.65); f = facho((0, .6, 3.4), (0, .6, 0), .1, .8, (1, .68, .2), .3); corre = agua((-1.7, .3, .03), (1.8, 2.6)); luz("AREA", (2, 4, 4), 140, LUA, 2, (0, .6, 0)); an = particulas("faisca", 50, (-.8, .8, 0, 1.4, 0, 1.4)); k = Camera(32, None)
    def anim(t, u):
        q = suave(0, .55, u); corre(t); an(t); mv((mix(1.4, 0, q), .7, mix(3.6, .65, q)), t, 1, (.7 * (1 - q), 0, 1)); f.scale.x = f.scale.y = suave(.5, .75, u) + .001
        k.solta((.2, mix(-4.4, -3.6, u), mix(2.1, 1.7, u)), (0, .6, mix(1.3, .55, q)), t)
    return anim


def engana(D):
    serra(13, ((.02, .012, .05), .04)); g = dama((-.25, 0, 0)); mv = orbe((.8, -.1, 1.4), .14, 40); luz("AREA", (2, 3, 3), 200, (.6, .4, 1), 1.6, (0, 0, 1.4)); luz("AREA", (-2, -2.5, 2), 18, LUA, 1.4, (0, 0, 1.4)); k = Camera(44, g.cab, 2.2)
    def anim(t, u):
        s = suave(.35, .55, u); g.olhar(.7 - 1.2 * s, 0, abre=1 - .45 * s, raiva=.7 * s); g.falar(.06, .02, True); g.cab.rotation_euler = (.05, -.14 * s, .15)
        g.bracos[1].rotation_euler = (-1.0, -.3, 0); g.cotov[1].rotation_euler.x = -1.2
        mv((mix(.62, .9, s), -.2, 1.4 + .06 * sin(t * 4)), t, 1 - suave(.62, .72, u) + suave(.85, .93, u)); k.solta((.05, mix(-3.5, -3.15, u), 1.55), (-.02, 0, 1.45), t)
    return anim


def sobe(D):
    ceu("tarde"); NEVOA.update(cor=(.5, .2, .1), k=.018); chao((.16, .08, .035), (.14, .13, .03)); r = random.Random(19)
    ped = mat("pedrat", (.22, .12, .08), .9, bump=1, escala=5, cor2=(.36, .22, .13))
    for x, y, q in ((-7, 18, 4.5), (3, 24, 6), (10, 16, 4)): bola(ped, (x, y, -1.2), (q * 1.5, 3, q), seg=32)
    for _ in range(30):
        x = r.choice((-1, 1)) * r.uniform(1, 5); y = r.uniform(-1, 9); s = r.uniform(.15, .6); bola(ped, (x, y, altura(x, y)), (s * 1.3, s, s * .8), (r.random() * .4, 0, r.random() * 3), seg=14)
    g1 = mat("capimt", (.2, .13, .03), .7, cor2=(.34, .24, .06))
    for i in range(300):
        x = r.choice((-1, 1)) * r.uniform(.7, 4); y = r.uniform(-2, 7); folha(g1, (x, y, altura(x, y)), (.1, .2, .9), (r.uniform(.6, 1.1), 0, r.uniform(0, 6.28)))
    h = cavador((0, 2, 0)); luz("AREA", (-2, -3, 2.5), 60, (1, .7, .5), 2, (0, 0, 1.5)); an = particulas("poeira", 60); k = Camera(34, h.cab, 3)
    def anim(t, u):
        y = 2.0 - t * .75; h.raiz.location.y = y; h.andar(t * 6.5, .55, .3); h.corpo.rotation_euler.x = .14; h.olhar(.3 * sin(t * 2), .7, raiva=.3); h.falar(.055, .015); an(t)
        k.solta((.5, -3.6, 1.0), (0, y, 1.45), t, .018)
    return anim


def pa_(D):
    serra(23, ((.16, .06, .05), .03), False); sol("tarde", .7); h = cavador((0, 0, 0)); luz("AREA", (-1.8, -2.6, 2.2), 46, QUENTE, 1.6, (0, 0, 1.7)); k = Camera(40, h.cab, 2.2)
    cabo = tubo(mat("madeira", (.12, .055, .025), .5), [(.62, -.3, .3), (.62, -.3, 1.9)], [.032, .032])
    blade = caixa(mat("ferro", (.16, .17, .19), .35), (.62, -.3, 1.98), (.26, .06, .32))
    def anim(t, u):
        s = suave(.1, .5, u); h.bracos[1].rotation_euler = (-.2, -.55, 0); h.cotov[1].rotation_euler.x = -.3; h.pa.scale = (.001,) * 3
        cabo.location.z = .06 * s; blade.location = (.62, -.3, 1.98 + .06 * s); h.olhar(0, .6 * s, raiva=.8); h.falar(.075, .02, u > .5)
        h.cab.rotation_euler = (-.14 * s, 0, .05 * sin(t * 3)); k.solta((-.25, mix(-3.3, -2.8, u), 1.45), (0, 0, 1.65), t)
    return anim


def circulos(D):
    serra(29, livre=1.4); h = cavador((0, .9, 0)); mv = orbe((1, 1, 3), .24, 190); luz("AREA", (-2, 5, 4), 200, LUA, 2, (0, 0, 1)); luz("AREA", (1.5, -3, 2.4), 36, LUA, 2, (0, 1, 1.4)); k = Camera(28, None)
    def anim(t, u):
        a = t * 3.6; p = (1.1 * cos(a), .9 + 1.1 * sin(a), 2.95 + .2 * sin(a * 2)); mv(p, t, 1, (1.6 * sin(a), -1.6 * cos(a), 0))
        h.raiz.rotation_euler.z = .7 * cos(a); h.olhar(.3 * cos(a), .8, susto=.3); h.falar(.06, .03); h.cab.rotation_euler.x = -.25; h.andar(t * 7, .25, .2)
        k.solta((0, mix(-5.0, -4.4, u), 1.2), (0, .9, 1.9), t)
    return anim


def para(D):
    serra(31, livre=1.8); h = cavador((-.85, .6, 0), .6); mv = orbe((.5, 1, 3), .28, 160); f = facho((.5, 1, 3), (.5, 1, 0), .12, .85, (1, .68, .2), .42); luz("AREA", (-2, 5, 4), 180, LUA, 2, (0, 0, 1)); luz("AREA", (-1.5, -3, 2.4), 30, LUA, 2, (0, 1, 1)); an = particulas("faisca", 45, (0, 1, .5, 1.5, 0, 2.6)); k = Camera(29, None)
    def anim(t, u):
        s = suave(0, .25, u); mv((mix(1.4, .5, s), 1, 2.9 + .05 * sin(t * 5)), t); an(t); f.scale.x = f.scale.y = suave(.18, .4, u) + .001
        h.olhar(.6, .5 - suave(.45, .7, u), susto=.6); h.falar(.07, .05); h.cab.rotation_euler = (mix(-.2, .2, suave(.45, .7, u)), 0, 0); k.solta((.1, mix(-5.0, -4.3, u), 1.5), (-.1, .8, 1.6), t)
    return anim


def casa(D):
    serra(37, livre=2.4); ceu_lua((-5, 30, 12), 1.1); casinha(0, 2); mv = orbe((0, 1.8, 3.6), .25, 150); facho((0, 1.6, 3.4), (0, .2, 0), .12, 1.3, (1, .68, .2), .3); pepitas(0, .35, 18, r=.5); poca(1.2, -.3, altura(1.2, -.3) + .03, .7); luz("AREA", (3, -1, 4), 150, LUA, 2.4, (0, 2, 1)); k = Camera(30, None)
    def anim(t, u):
        mv((0, 1.7, 3.5 + .08 * sin(t * 4)), t); q = suave(0, .8, u); k.solta((.5, mix(-4.6, -7.2, q), mix(1.0, 2.1, q)), (0, 1.3, mix(.6, 1.7, q)), t)
    return anim


def mae(D):
    ceu("manha", .55); NEVOA.update(cor=(.6, .42, .3), k=.012); chao((.2, .1, .045), (.12, .17, .04)); casinha(.3, 2.2)
    m = Gente((-.45, .3, 0), .12, 1.4, pele=(.5, .28, .17), roupa=(.1, .28, .3), calca=(.1, .28, .3), cabeca=.74, nome="mamae"); m.orelhas(); ca = mat("coque", (.05, .025, .012), .7)
    bola(ca, (0, .07, .12), (.4, .35, .32), pai=m.cab); bola(ca, (0, .28, .34), .16, pai=m.cab)
    tubo(m.pano, [(0, 0, .1), (0, 0, -.1), (0, 0, -.32)], [.19, .24, .33], m.corpo, 10)
    c = menino((.4, .15, 0), -.2, .9); luz("AREA", (-2, -3, 2.6), 60, (1, .8, .65), 2, (0, 0, 1)); an = particulas("polen", 40); k = Camera(34, m.cab, 3.2)
    def anim(t, u):
        an(t); m.olhar(.5, -.4); m.falar(.06, .02, True); m.cab.rotation_euler = (.12, .1, 0); c.olhar(-.4, .7); c.falar(.06, .02, True); c.cab.rotation_euler = (-.2, -.08, 0)
        m.bracos[1].rotation_euler = (-.3, -.75, 0); c.bracos[0].rotation_euler = (-.2, .8 + .1 * sin(t * 3), 0)
        k.solta((.2, mix(-4.4, -3.7, u), 1.4), (0, .3, 1.25), t)
    return anim


def brilha(D):
    serra(41, ((.09, .05, .02), .02), False, 2.4); e = casinha(0, 1.8); mv = orbe((0, 1.5, 3.4), .42, 480); pepitas(0, .35, 46, r=.85); facho((0, 1.4, 3.2), (0, .5, 0), .2, 1.6, (1, .68, .2), .4); an = particulas("faisca", 90, (-1.8, 1.8, -.5, 2, 0, 3.4)); luz("AREA", (3, -2, 4), 90, LUA, 2.4, (0, 2, 1)); k = Camera(29, None)
    def anim(t, u):
        q = suave(.4, 1, u); an(t); mv((0, 1.5, 3.4 + .1 * sin(t * 6)), t, 1 + .2 * suave(0, .3, u))
        e.rotation_euler = (0, .2 * q + .018 * sin(t * 34) * suave(.25, .5, u), 0); e.location.z = -.45 * q; k.solta((.3, mix(-6.0, -5.4, u), 1.7), (0, 1.2, 1.4), t, .012 + .035 * q)
    return anim


def apaga(D):
    serra(43, ((.008, .02, .055), .025), livre=2.4); casinha(.5, 2.1); h = homem((-.55, .2, 0)); mv = orbe((-1.1, .9, 2.6), .2, 90); ceu_lua((4, 30, 12), 1.0); luz("AREA", (-2.5, 4, 4), 200, LUA, 2.4, (0, 1, 1)); luz("AREA", (1.5, -3, 2.5), 40, LUA, 2, (0, 0, 1.5)); k = Camera(34, h.cab, 3)
    def anim(t, u):
        v = 1 - suave(.2, .65, u); mv((-1.1, .9, 2.6), t, v); h.olhar(-.6 * v, .6 * v - .2); h.falar(.06, .02, u > .7); h.cab.rotation_euler = (-.1 * v, 0, .12 * v)
        k.solta((.2, mix(-4.0, -4.5, u), 1.6), (-.15, .5, 1.6), t)
    return anim


def voto(D):
    serra(47, ((.03, .018, .05), .03)); g = dama(en=12); mv = orbe((.6, -.15, 1.1), .12, 30); luz("AREA", (-2, 3, 3), 220, LUA, 1.6, (0, 0, 1.4)); luz("AREA", (1.8, -2.6, 2), 22, QUENTE, 1.4, (0, 0, 1.4)); an = particulas("polen", 40, (-1.4, 1.4, -1, 1.2, .4, 2.8)); k = Camera(40, g.cab, 2.4)
    def anim(t, u):
        an(t); s = sin(t * 2.6); g.olhar(.7 * s, -.1); g.falar(.06, .02, True); g.cab.rotation_euler = (0, .08 * s, .1 * s)
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-1.0, -q * .45, 0); g.cotov[i].rotation_euler.x = -.9
        mv((.66, -.25, 1.15 + .08 * s), t); k.solta((.1, mix(-3.3, -3.0, u), 1.45), (0, 0, 1.38), t)
    return anim


CENAS = dict(nasceu=nasceu, cruza=cruza, cai=cai, engana=engana, sobe=sobe, pa=pa_, circulos=circulos, para=para, casa=casa, mae=mae, brilha=brilha, apaga=apaga, voto=voto)
