"""Voce nasceu como a Cuca: 11 planos. Gruta de cristais, porta para o luar, cama e o vigia da vila."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal): return [x[1] for x in F[i]["palavras"] if x[0].lower().strip(".,:") == pal][0] - .06
    def i(k): return F[k]["ini"] - .05
    c = [("nasceu", 0), ("cara", i("cara")), ("regra", i("regra")), ("porta", i("hoje")), ("vigia", i("vigia")), ("careta", i("careta")), ("deita", i("cama")),
         ("sono", i("sono")), ("sete", w("sono", "se")), ("voto_a", i("voto")), ("voto_b", w("voto", "b"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas
def cuca(loc=(0, 0, 0), giro=0, esc=1.35):
    verde, claro = (.07, .24, .06), (.24, .36, .09)
    g = Gente(loc, giro, esc, pele=verde, roupa=(.16, .03, .22), calca=(.08, .02, .12), cabeca=.95, iris=(.9, .55, .02), brilho=.6, nome="cuca", sobr=(.02, .06, .01))
    C = g.cab; P = g.pele; V = mat("cucafoc", verde, .55, bump=.8, escala=22, cor2=(.12, .3, .07))
    bola(V, (0, -.42, -.09), (.2, .34, .1), pai=C); bola(V, (0, -.68, -.06), (.15, .14, .09), pai=C)
    g.mand = vazio((0, -.2, -.17), C); bola(mat("cucapapo", claro, .6), (0, -.25, -.05), (.17, .3, .06), pai=g.mand); bola(mat("boca", (.09, .012, .012), .5), (0, -.27, -.01), (.14, .26, .025), pai=g.mand)
    d = mat("dente", (.9, .86, .7), .3)
    for k in (-1, 1):
        bola(mat("preto", (.004,) * 3, .1), (k * .06, -.79, -.02), (.022, .02, .016), pai=C, seg=12)
        for j in range(4): gota(d, (k * (.16 - .012 * j), -.38 - .11 * j, -.14 + .005 * j), (.022, .018, .08), (pi, 0, 0), C)
        for j in range(3): bola(V, (k * .1, .02 + j * .09, .36 - j * .03), (.04, .06, .06), pai=C, seg=12)
    cab = mat("cucacab", (.16, .13, .22), .8); R = random.Random(6)
    for k in (-1, 1):
        for j in range(9):
            y = -.05 + j * .045; tubo(cab, [(k * .22, y, .29), (k * (.42 + R.uniform(0, .05)), y + .02, .08), (k * (.45 + R.uniform(-.03, .09)), y, -.3 - R.uniform(0, .25))], [.035, .03, .006], C, 3)
    g.boca.hide_render = True; g.sor.hide_render = True
    for o in C.children:
        if o.type == "MESH" and abs(o.location.y + .35) < .001 and abs(o.location.z + .07) < .001: o.hide_render = True
    def fala(a): g.mand.rotation_euler.x = a
    g.fala = fala; fala(.05); return g


def vigia(loc, giro=0):
    g = Gente(loc, giro, 1.4, pele=(.42, .21, .11), roupa=(.07, .13, .3), calca=(.05, .05, .08), cabeca=.76, descalco=False, corpo=1.14, nome="vig", sobr=(.2, .18, .16)); g.orelhas()
    b = mat("quepe", (.04, .07, .18), .7); bola(b, (0, .03, .24), (.37, .34, .2), pai=g.cab); disco(b, (0, -.3, .27), (.22, .18, .022), (.12, 0, 0), g.cab)
    bola(mat("distintivo", (.95, .7, .15), .25, emis=.3), (0, -.3, .36), (.045, .02, .05), pai=g.cab)
    for k in (-1, 1):
        bola(mat("bigodev", (.3, .27, .24), .9), (k * .07, -.335, -.13), (.09, .035, .032), (0, k * .3, 0), g.cab)
        bola(mat("olheira", (.14, .05, .09), .7), (k * .145, -.318, -.085), (.09, .012, .022), pai=g.cab, seg=16)
    return g


def gruta(cor=(.05, .045, .08), cristal=(.25, .85, .8), porta=False, semente=4):
    R = random.Random(semente); NEVOA.update(cor=(.012, .01, .03), k=.025)
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; degrade((.04, .03, .06), (.008, .008, .02), 1)
    piso_molhado((0, 0, -.02), (14, 14), (.035, .028, .045), .2)
    p = mat("pedra", cor, .85, bump=1, escala=3, cor2=(.11, .08, .13))
    for i in range(46):
        x = -5.5 + 11 * (i % 12) / 11 + R.uniform(-.3, .3); z = (i // 12) * 1.35 + R.uniform(-.3, .3)
        if porta and abs(x) < 1.6 and z < 3: continue
        bola(p, (x, 3.6 + R.uniform(-.3, .5) + (.8 if porta else 0) * 0, z), (R.uniform(.7, 1.1), .6, R.uniform(.7, 1.1)), seg=20)
    for k in (-1, 1):
        for i in range(8): bola(p, (k * R.uniform(3, 3.6), 2.6 - i * .8, R.uniform(0, 2.6)), (.8, .8, 1), seg=20)
    for i in range(11):
        x = R.uniform(-3, 3); gota(p, (x, R.uniform(1.2, 3), 4.3), (.2, .2, R.uniform(.5, 1.3)), (pi, 0, 0))
    cm = mat("cristal" + str(cristal[0]), cristal, .2, emis=.9, nevoa=False)
    for x, y in ((-1.9, 2.4), (2.0, 2.2), (-2.5, .8), (2.6, .4)):
        for j in range(4): gota(cm, (x + R.uniform(-.2, .2), y + R.uniform(-.2, .2), -.05), (.09, .09, R.uniform(.3, .8)), (R.uniform(-.4, .4), R.uniform(-.4, .4), 0))
        luz("POINT", (x, y - .4, .7), 14, cristal, .3) if x in (-1.9, 2.0) else None


def cama(x, y, z=0):
    m = mat("madcama", (.14, .065, .03), .6, bump=.5, escala=12); c = mat("colcha", (.5, .07, .16), .9, bump=.6, escala=18); t = mat("fronha", (.82, .76, .6), .9, bump=.3, escala=25)
    caixa(m, (x, y, z + .28), (2.8, 1.25, .22)); caixa(c, (x + .15, y, z + .46), (2.45, 1.2, .2))
    for k in (-1, 1): caixa(m, (x + k * 1.45, y, z + .55), (.14, 1.35, 1.1 if k < 0 else .8))
    bola(t, (x - 1.03, y, z + .66), (.34, .45, .16))


def dormindo(x, y):
    """Vigia deitado na cama, cabeca no travesseiro (esquerda), rosto para a camera."""
    g = vigia((0, 0, 0)); r = vazio((x + 1.05, y, .84)); g.raiz.parent = r; r.rotation_euler = (0, -pi / 2, 0); g.raiz.location = (0, 0, 0)
    g.olhar(abre=0); g.cab.rotation_euler = (0, 1.15, 0); g.lids = [tubo(mat("cilio", (.02, .01, .008), .7), [(-.09, -.085, .01), (0, -.11, -.035), (.09, -.085, .01)], [.008, .016, .008], vazio((k * .145, -.262, .035), g.cab), 3) for k in (-1, 1)]
    for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.5, q * -.15, 0); g.cotov[i].rotation_euler.x = -1.1
    def ronca(t):
        s = .5 + .5 * sin(t * 3.6); g.falar(.05 + .01 * s, .012 + .05 * s); g.corpo.scale = (1 + .04 * s, 1 + .05 * s, 1)
    return g, ronca


def zzz(x, y, z):
    m = mat("zzz", (.75, .85, 1), .4, emis=1.2, nevoa=False); L = []
    for i in range(3):
        e = vazio((x, y, z)); tubo(m, [(-.08, 0, .08), (.08, 0, .08)], [.018] * 2, e, 3); tubo(m, [(.08, 0, .08), (-.08, 0, -.08)], [.018] * 2, e, 3); tubo(m, [(-.08, 0, -.08), (.08, 0, -.08)], [.018] * 2, e, 3); L.append(e)
    def anda(t):
        for i, e in enumerate(L):
            q = (t * .45 + i / 3) % 1; e.location = (x + .45 * q + .08 * sin(t * 2 + i), y, z + .9 * q); e.scale = (.4 + q,) * 3
    return anda


def luzes_rosto(z, frente=QUENTE):
    luz("AREA", (-1.8, -2.6, z + .5), 55, frente, 1.4, (0, 0, z)); luz("AREA", (2, -1.6, z), 30, (.45, .6, 1), 1.2, (0, 0, z)); luz("AREA", (.8, 2, z + 1.5), 120, (.5, 1, .8), 1.4, (0, 0, z))


# ------------------------------------------------------------ planos
def nasceu(D):
    gruta(); g = cuca(giro=.32); z = 1.76; luzes_rosto(z); k = Camera(52, g.cab, 2.2); po = particulas("polen", 30); facho((-1.8, 1.5, 4.5), (.2, .6, 0), .1, .8, (.5, .9, .8), .2)
    def anim(t, u):
        a = suave(.05, .4, t); g.olhar(-.2, 0, abre=a, raiva=.8 * a); g.fala(.05 + .45 * suave(.3, .55, t) - .35 * suave(1, 1.3, t)); g.cab.rotation_euler = (0, .07 * sin(t * 2), -.12 * (1 - a)); po(t)
        k.solta((.15, mix(-3.3, -2.75, suave(0, .6, t)), 1.6), (0, -.2, z - .05), t)
    return anim


def cara(D):
    gruta(cristal=(.8, .35, .9)); g = cuca(giro=-.75); luzes_rosto(1.7, (.9, .75, 1)); poca(.1, -.9, .0, .8); k = Camera(34, g.cab, 2.8); po = particulas("poeira", 50)
    def anim(t, u):
        g.olhar(.4, 0, raiva=.6); g.fala(.08 + .3 * abs(sin(t * 7)) * (1 - suave(.7, .9, u))); g.cab.rotation_euler.z = .25 * suave(.55, .85, u); po(t)
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-1.25 * suave(.1, .4, u), q * -.45, 0); g.cotov[i].rotation_euler.x = -1.3
        k.solta((mix(.7, -.2, u), mix(-4.2, -3.6, u), 1.35), (0, -.2, 1.32), t)
    return anim


def regra(D):
    gruta(cristal=(.3, .55, 1)); cama(.55, 1.2); g = cuca((-.75, -.1, 0), .25, 1.2); k = Camera(32, g.cab, 3); luzes_rosto(1.5, (.6, .7, 1))
    cd = mat("risco", (.9, .85, .65), .6, emis=.7, nevoa=False); R = []
    for j in range(7):
        x = -.95 + j * .2 + (.07 if j > 4 else 0); R.append(tubo(cd, [(x, 2.3, 2.45), (x + .04, 2.3, 2.95)], [.028] * 2, res=3))
    facho((2.4, 2, 4), (.7, 1.1, .4), .15, 1, (.55, .7, 1), .3); po = particulas("poeira", 50)
    def anim(t, u):
        for j, o in enumerate(R): o.hide_render = u < .12 + j * .095
        g.olhar(.3, .5 * suave(.1, .3, u), abre=1 - .35 * suave(.75, .95, u)); g.fala(.05 + .1 * abs(sin(t * 8)))
        g.bracos[1].rotation_euler = (-2.3, -.45, 0); g.cotov[1].rotation_euler.x = -.3; po(t)
        k.solta((.2, mix(-4.7, -4.2, u), 1.55), (0, .5, 1.65), t)
    return anim


def porta(D):
    gruta(porta=True); ceu_lua((1.2, 14, 4.2), .9); g = cuca((-.95, -.4, 0), pi - .5, 1.2); v = vigia((.2, 2.9, 0)); luz("AREA", (1.2, .6, 2.6), 45, (.75, .8, 1), 1, (.2, 2.9, 2))
    m = mat("tabua", (.16, .08, .035), .7, bump=.7, escala=10, estica=(5, 5, .6)); e = vazio((-1.1, 2.3, 0))
    for j in range(5): caixa(m, (.22 + j * .44, 0, 1.35), (.42, .14, 2.7), pai=e)
    fa = facho((.5, 4.6, 2.2), (-.2, .2, 0), .5, 1.5, (.55, .7, 1), .35); luz("AREA", (.4, 5.2, 3), 260, LUA, 1.6, (0, 0, 1)); luz("AREA", (-2.4, -2, 2.4), 60, (.9, .55, .9), 1.5, (0, 1, 1.2)); k = Camera(30, None)
    def anim(t, u):
        h = u * D; a = suave(.95, 1.5, h); e.rotation_euler.z = 1.75 * a; bate = sum(math.exp(-((h - q) / .05) ** 2) for q in (.45, .72)) if h < 1 else 0
        e.location.y = 2.3 - .07 * bate; fa.hide_render = a < .25; g.olhar(0, 0, susto=bate); g.cab.rotation_euler.z = .25 * (1 - a)
        k.solta((.5, mix(-4.9, -4.3, u), 1.75), (0, 2, 1.4), t, .012 + .04 * bate)
    return anim


def vigia_(D):
    ceu("noite", 1.1); NEVOA.update(cor=(.02, .04, .09), k=.02); chao(); r = random.Random(9)
    for x in (-4.5, -2.8, 2.7, 4.4): arvore(x, r.uniform(3, 7), .3, 7, r)
    for x in (-1.9, 1.8, -2.7, 2.6): moita(x, r.uniform(1, 3), .8, r)
    ceu_lua((-2.5, 20, 9), 1.1); v = vigia((0, 0, 0)); lanterna(v.maos[0], (0, -.04, -.34), 26); poca(.4, -.9, altura(.4, -.9) + .03, .6)
    luz("AREA", (-1.8, -2.4, 2.8), 55, (.6, .7, 1), 1.4, (0, 0, 2)); luz("AREA", (1.6, 1.8, 3.2), 170, LUA, 1.4, (0, 0, 2)); k = Camera(46, v.cab, 2.2); br = vagalumes(r, 14)
    def anim(t, u):
        pi_ = suave(.4, .5, u) - suave(.62, .75, u); v.olhar(.15 * sin(t * 1.3), -.3, abre=.6 - .4 * pi_); v.falar(.05, .008 + .01 * abs(sin(t * 6))); v.cab.rotation_euler = (.1 + .08 * pi_, .06 * sin(t * 1.4), 0); br(t)
        v.bracos[0].rotation_euler = (-1.1, .15, 0); v.cotov[0].rotation_euler.x = -.9
        k.solta((.3, mix(-3.7, -2.9, u), 1.85), (0, 0, 1.88), t)
    return anim


def careta(D):
    gruta(cristal=(1, .25, .08)); g = cuca((-.62, -.15, 0), .95, 1.3); v = vigia((.72, .15, 0), -.55); k = Camera(34, None)
    luz("AREA", (-.3, -2.8, .5), 75, (1, .28, .08), 1, (-.3, 0, 1.8)); luz("AREA", (2.2, -2, 2.6), 45, (.55, .65, 1), 1.3, (.5, 0, 1.6)); luz("AREA", (0, 2.2, 3.4), 140, (1, .35, .2), 1.6, (0, 0, 1.6)); br = particulas("brasa", 45)
    def anim(t, u):
        q = suave(.08, .28, u); g.olhar(.2, 0, raiva=1, susto=q); g.fala(.1 + .55 * q + .05 * sin(t * 25) * q); g.cab.rotation_euler = (-.1 * q, .09 * sin(t * 18) * q, 0); g.corpo.rotation_euler.x = .18 * q; br(t)
        for i, s in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.6 * q, s * -2.0 * q, 0); g.cotov[i].rotation_euler.x = -1.2 * q
        b = suave(.6, .72, u) - suave(.86, .95, u); v.olhar(-.3, 0, abre=.45 - .4 * b); v.falar(.05 + .02 * b, .008 + .07 * b); v.cab.rotation_euler = (-.1 * b, 0, 0)
        k.solta((0, mix(-4.9, -4.4, u), 1.7), (.05, 0, 1.65), t, .012 + .025 * q * (1 - b))
    return anim


def deita(D):
    gruta(); cama(.1, .3); g = cuca((1.05, 1.3, 0), -.45, 1.2); v, ronca = dormindo(.1, .3); z = zzz(-.55, -.2, 1.5); k = Camera(30, None)
    luz("AREA", (-2, -2.5, 3), 100, QUENTE, 1.4, (0, .3, .8)); luz("AREA", (2.2, -1.5, 2), 45, (.45, .6, 1), 1.4, (0, .3, .8)); luz("AREA", (0, 2.2, 3.4), 110, (.5, .9, 1), 1.6, (0, 0, 1))
    def anim(t, u):
        ronca(t); z(t); s = suave(.35, .6, u); g.olhar(-.5, -.6 * s, susto=s); g.fala(.05 + .35 * s)
        k.solta((.1, mix(-5.3, -4.7, u), mix(2.3, 2.0, u)), (-.1, .5, 1.15), t)
    return anim


def sono(D):
    gruta(cristal=(.3, .55, 1)); g = cuca(); luzes_rosto(1.76, (.55, .65, 1)); k = Camera(56, g.cab, 2); po = particulas("polen", 35)
    def anim(t, u):
        a = .8 - .55 * suave(.05, .35, u) + .4 * suave(.45, .52, u) - .55 * suave(.65, .95, u); b = suave(.45, .7, u) - suave(.82, .98, u); g.olhar(0, -.2, abre=a); g.fala(.04 + .65 * b); po(t)
        g.cab.rotation_euler = (.16 * suave(.05, .35, u) - .3 * b, .14 * suave(.6, 1, u), 0)
        k.solta((.1, mix(-3.1, -2.85, u), 1.7), (0, -.2, 1.68), t)
    return anim


def sete(D):
    ceu("tarde", .9); NEVOA.update(cor=(.35, .16, .12), k=.015); chao((.1, .06, .025), (.1, .11, .025)); r = random.Random(3)
    for x, y in ((-4, 5), (4.2, 6), (-2.8, 9), (2.4, 11)): arvore(x, y, .3, 6, r, False)
    g = cuca((0, 0, 0), 0, 1.3); corre = agua((0, -2.2, .03), (7, 2.6), (.05, .03, .04)); luz("AREA", (-2, -3, 2.5), 50, (1, .7, .5), 1.6, (0, 0, 1.5)); k = Camera(40, g.cab, 3); po = particulas("polen", 60)
    sm = mat("solfalso", (1, .55, .18), 1, emis=1.2, nevoa=False); so = bola(sm, (-6, 22, 3), 1.1)
    def anim(t, u):
        corre(t); po(t); so.location = (-7 + 14 * u, 22, 2 + 6 * sin(pi * u)); g.olhar(-.6 + 1.2 * u, .3, abre=.45 + .1 * sin(t * 5)); g.fala(.05 + .1 * abs(sin(t * 7)))
        k.solta((0, mix(-5.6, -5.2, u), 1.2), (0, 0, 1.5), t)
    return anim


def voto_a(D):
    gruta(cristal=(1, .6, .15)); cama(.3, .3); g = cuca((.95, -.55, 0), -.8, 1.15); v, _ = dormindo(.3, .3); k = Camera(31, None)
    luz("AREA", (-2.4, -2.4, 2.8), 85, QUENTE, 1.4, (-.4, 0, 1.2)); luz("AREA", (2, -2, 2.4), 55, (.6, .7, 1), 1.4, (.3, .3, 1)); luz("AREA", (0, 2.4, 3.4), 130, (1, .7, .3), 1.6, (0, 0, 1))
    def anim(t, u):
        a = suave(.3, .4, u); g.olhar(-.6, -.3, raiva=.5); g.fala(.05 + .5 * suave(.2, .3, u) - .35 * suave(.55, .7, u)); g.bracos[0].rotation_euler = (-1.6 - .15 * sin(t * 18) * (1 - a), .2, 0); g.cotov[0].rotation_euler.x = -.3
        v.olhar(0, 0, abre=1.15 * a, susto=a); v.falar(.055, .012 + .05 * a); v.cab.rotation_euler = (.0, .1 - .35 * a, .25 * a)
        k.solta((.1, mix(-4.9, -4.3, u), 2.0), (-.05, .1, 1.25), t)
    return anim


def voto_b(D):
    gruta(cristal=(.3, .55, 1)); cama(.55, .9); v, ronca = dormindo(.55, .9); g = cuca((.75, -.55, 0), -.2, 1.15); z = zzz(-.3, .4, 1.6); k = Camera(34, g.cab, 2.4)
    luz("AREA", (-2, -2.8, 2.4), 60, (.7, .65, 1), 1.4, (-.4, 0, 1.3)); luz("AREA", (1.8, -1.4, 2), 35, QUENTE, 1.2, (.5, .9, .8)); luz("AREA", (0, 2.6, 3.4), 140, LUA, 1.6, (0, 0, 1)); facho((2.2, 2.4, 4), (.3, .9, .5), .15, .9, (.55, .7, 1), .25)
    def anim(t, u):
        ronca(t); z(t); pis = suave(.45, .5, u) - suave(.56, .6, u); g.olhar(-.5 * (1 - suave(.3, .5, u)), -.1, abre=1.05 - .9 * pis, raiva=-.4); g.fala(.04); g.cab.rotation_euler = (.05, .1 * sin(t * 1.5), 0)
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.55, q * -.1, 0); g.cotov[i].rotation_euler = (-1.6, 0, -q * .7)
        k.solta((.05, mix(-4.4, -3.8, u), 1.6), (.1, 0, 1.4), t)
    return anim


CENAS = dict(nasceu=nasceu, cara=cara, regra=regra, porta=porta, vigia=vigia_, careta=careta, deita=deita, sono=sono, sete=sete, voto_a=voto_a, voto_b=voto_b)
