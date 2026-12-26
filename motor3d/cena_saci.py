"""Voce nasceu como o Saci: 13 planos."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def ini(i): return F[i]["ini"] - .05
    def w(i, pal): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][0] - .06
    c = [("nasceu", 0), ("perna", ini("broto")), ("bambu", w("broto", "contam")), ("redemoinho", ini("vento")), ("crina", w("vento", "dá")), ("regra", ini("regra")),
         ("peneira", ini("peneira")), ("leva", w("peneira", "levou") - .1), ("ouro", ini("pedido")), ("cafe", ini("cafe")), ("dorme", ini("dorme")), ("porta", w("dorme", "porta") - .2), ("voto", ini("voto"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas do episodio
def verm(): return mat("gorrov", (.62, .012, .008), .75, bump=.3, escala=30, emis=.06)


def gorro(pai=None, loc=(0, 0, 0)):
    e = vazio(loc, pai); m = verm()
    gota(m, (0, .03, .13), (.42, .39, .66), pai=e)
    tubo(m, [(.31 * cos(a / 12 * 2 * pi), .03 + .29 * sin(a / 12 * 2 * pi), .235) for a in range(14)], [.042] * 14, e)
    bola(m, (.148, .03, .79), .06, pai=e, seg=16)
    return e


def saci(loc=(0, 0, 0), giro=0, esc=1, com_gorro=True):
    g = Gente(loc, giro, esc, pele=(.16, .065, .028), roupa=(.16, .065, .028), calca=(.55, .015, .01), iris=(.12, .05, .01), nome="saci", manga=False)
    g.orelhas(True); g.pernas[0].location.x = 0; g.pernas[0].scale = (1.3, 1.2, 1); g.pernas[1].scale = (.001,) * 3
    disco(verm(), (0, 0, .02), (.19, .15, .14), pai=g.corpo)
    g.gorro = gorro(g.cab) if com_gorro else None
    if not com_gorro: g.cachos(semente=4)
    return g


def velho(loc, giro=0, esc=1.35, chapeu=True):
    g = Gente(loc, giro, esc, pele=(.45, .23, .13), roupa=(.12, .24, .34), calca=(.13, .09, .05), cabeca=.76, descalco=False, corpo=1.15, nome="vel", sobr=(.75, .73, .7)); g.orelhas()
    b = mat("barbav", (.72, .7, .66), .9, bump=.8, escala=40); C = g.cab
    bola(b, (0, -.1, -.27), (.25, .22, .17), pai=C)
    for k in (-1, 1): bola(b, (k * .08, -.34, -.125), (.095, .035, .032), (0, k * .35, 0), C); bola(b, (k * .33, .05, .02), (.08, .12, .14), pai=C)
    g.boca.location = (0, -.352, -.185)
    if chapeu:
        p = mat("palha", (.55, .35, .08), .9, bump=.7, escala=30); disco(p, (0, .02, .24), (.55, .52, .03), (-.1, 0, 0), C); bola(p, (0, .04, .28), (.34, .32, .22), pai=C)
    return g


def peneira(loc, esc=1):
    e = vazio(loc); e.scale = (esc,) * 3; m = mat("palhap", (.5, .3, .07), .8)
    tubo(m, [(.55 * cos(a / 16 * 2 * pi), .55 * sin(a / 16 * 2 * pi), 0) for a in range(18)], [.045] * 18, e)
    for i in range(-4, 5):
        x = i * .11; q = math.sqrt(.3 - x * x)
        tubo(m, [(x, -q, 0), (x, q, 0)], [.012] * 2, e, 2); tubo(m, [(-q, x, 0), (q, x, 0)], [.012] * 2, e, 2)
    return e


def vento(n=170, r0=.25, r1=1.1, alt=2.4, semente=4):
    R = random.Random(semente); ms = [mat("vfol", (.16, .3, .04), .7), mat("vseca", (.45, .24, .05), .8), mat("vpo", (.55, .38, .2), .9)]; L = []
    for i in range(n):
        h = R.random(); o = bola(R.choice(ms), (0, 0, 0), (R.uniform(.03, .09), R.uniform(.012, .03), .008), seg=8); L.append((o, h, R.uniform(0, 6.28), R.uniform(.85, 1.2)))
    def gira(t, x=0, y=0, forte=1):
        for o, h, f, q in L:
            a = f + t * (9 - 4 * h); r = (r0 + (r1 - r0) * h) * q; o.location = (x + r * cos(a), y + r * sin(a) * .7, .05 + h * alt + .05 * sin(t * 5 + f)); o.rotation_euler = (.4 * sin(f), .4 * cos(f), a + pi / 2); k = forte; o.scale = (.08 * k + .0001, .025 * k + .0001, .008)
    return gira


def dia(semente, livre=1.2):
    campo(semente, livre, nev=((.3, .5, .72), .012), forca=.75, estrelas=False, tufos=420)
    s = luz("SUN", (0, 0, 8), 2.4, (1, .9, .7), .05); s.rotation_euler = (.75, .5, 0)
    luz("AREA", (-2, -3, 2.5), 40, (.8, .85, 1), 2, (0, 0, 1))


def bambuzal(semente, fundo=1.2, n=26):
    R = random.Random(semente); m = mat("bambu", (.13, .28, .035), .45, cor2=(.3, .42, .06), escala=2); no = mat("bambuno", (.05, .11, .015), .6); fo = mat("bfolha", (.07, .2, .03), .6)
    for i in range(n):
        x, y = R.uniform(-3.2, 3.2), R.uniform(fundo, 5); r = R.uniform(.05, .11); d = R.uniform(-.3, .3)
        tubo(m, [(x, y, -.2), (x + d * .3, y, 3), (x + d, y, 6)], [r, r, r * .8], res=4)
        for k in range(1, 9): z = k * .62 + R.uniform(-.1, .1); disco(no, (x + d * z / 6 * .6, y, z), (r * 1.18, r * 1.18, .035))
        for k in range(5): folha(fo, (x, y, R.uniform(1, 4)), (.5, .45, .5), (R.uniform(-.3, .5), 0, R.uniform(0, 6.28)))


def cozinha():
    """Interior de casa de roca: parede de tabuas, porta aberta a direita, mesa."""
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; bg = next(q for q in w.node_tree.nodes if q.type == "BACKGROUND"); bg.inputs[0].default_value = (.06, .03, .018, 1); bg.inputs[1].default_value = 1
    NEVOA.update(cor=(.05, .025, .012), k=.01); R = random.Random(9)
    ms = [mat("tab%d" % i, c, .8, bump=.6, escala=6, estica=(6, 6, .6)) for i, c in enumerate([(.2, .09, .035), (.24, .12, .045), (.16, .07, .028)])]
    for i in range(30):
        x = -4.35 + i * .3
        if .5 < x < 1.75: caixa(ms[i % 3], (x, 2.2, 3.55), (.29, .1, 1.7)); continue
        caixa(ms[i % 3], (x, 2.2, 2.2), (.29, .1, 4.4))
    caixa(mat("piso", (.11, .05, .025), .7, bump=.5, escala=4), (0, 0, -.06), (10, 6, .1))
    bola(mat("fora", (.5, .75, .95), 1, emis=.9, nevoa=False), (1.2, 3.4, 2.2), (1.3, .05, 1.8))
    bola(mat("foramato", (.12, .38, .06), 1, emis=.5, nevoa=False), (1.2, 3.2, .3), (1.3, .05, 1.0))
    caixa(ms[1], (.22, 1.85, 1.35), (.09, .75, 2.7), (0, 0, .25))
    mm = mat("mesa", (.3, .14, .05), .55, bump=.3, escala=5, estica=(.6, 6, 6))
    caixa(mm, (0, 0, .82), (1.95, .95, .09))
    for x in (-.85, .85):
        for y in (-.35, .35): caixa(mm, (x, y, .4), (.09, .09, .8))
    pr = mat("prat", (.24, .11, .04), .7); caixa(pr, (-.95, 2.05, 2.35), (1.2, .25, .06))
    pan = mat("panela", (.12, .13, .15), .35)
    for i in range(3): disco(pan, (-1.35 + i * .4, 2.02, 2.5), (.13, .13, .22))
    luz("AREA", (-1.8, -2.4, 2.8), 75, (1, .66, .34), 1.6, (0, 0, 1.2)); luz("AREA", (1.2, 1.8, 2.4), 55, (.75, .85, 1), 1, (0, 0, 1)); luz("POINT", (-1.5, 1.2, 2), 30, (1, .5, .16), .25)


def cafe_(x, y):
    """Caneca esmaltada com vapor; devolve anim(t)."""
    m = mat("caneca", (.75, .78, .8), .25); disco(m, (x, y, .96), (.085, .085, .19)); disco(mat("liq", (.05, .018, .006), .15), (x, y, 1.058), (.072, .072, .008))
    tubo(m, [(x + .08, y, 1.02), (x + .14, y, .98), (x + .08, y, .91)], [.014] * 3)
    v = mat("vapor", (.8, .75, .7), 1, emis=.5); L = [bola(v, (x, y, 1.1), .01, seg=8) for _ in range(9)]
    def anda(t):
        for i, o in enumerate(L):
            k = (t * .45 + i / 9) % 1; o.location = (x + .04 * sin(t * 2 + i * 1.7) * k * 2, y, 1.09 + .18 * k); s = .009 * sin(pi * k) + .0001; o.scale = (s, s, s * 2)
    return anda


def sentar(g):
    for i, k in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.7, -k * .12, 0); g.cotov[i].rotation_euler = (-1.1, 0, 0)


# ------------------------------------------------------------ planos
def nasceu(D):
    mata(3, [(0, -4, 0, 1, 1.1)], nev=((.03, .09, .09), .06)); g = saci(); g.olhos  # rosto
    luz("AREA", (-1.6, -2.4, 2.2), 55, (1, .72, .45), 1.2, (0, 0, 1.4)); luz("AREA", (1.8, 1.5, 2.6), 170, (.3, .8, 1), 1.4, (0, 0, 1.4)); luz("AREA", (1.4, -2.2, 1), 18, (.5, .7, 1), 1.5, (0, 0, 1.3))
    k = Camera(52, g.cab, 2); gira = vento(90, .65, 1.2, 2.3)
    def anim(t, u):
        a = suave(.08, .3, t); g.olhar(.25 * sin(t * 2.5) * suave(.7, 1, t), 0, abre=a, raiva=.5); g.falar(sorriso=t > .55); g.falar(.05, .02) if t <= .55 else None
        g.cab.rotation_euler = (0, .12 * suave(.5, 1, t), 0); gira(t)
        k.solta((.1, mix(-3.0, -2.55, suave(0, .6, t)), 1.42), (0, 0, 1.46), t)
    return anim


def perna(D):
    mata(8, [(0, -5, 0, 1, 1.4)], nev=((.05, .13, .1), .05), forca=2); g = saci()
    luz("AREA", (-2.2, -2.8, 3), 110, (1, .8, .5), 1.6, (0, 0, 1)); luz("AREA", (2, 2, 3), 180, (.4, .8, 1), 1.6, (0, 0, 1)); k = Camera(38, g.cab, 3.5)
    def anim(t, u):
        p = abs(sin(t * 6)); g.raiz.location.z = .22 * p; g.olhar(0, -.2 + .4 * u); g.falar(sorriso=True)
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (0, -q * (.7 + .4 * p), 0)
        k.solta((.2, -4.3, mix(.7, 1.3, suave(0, 1, u))), (0, 0, mix(.75, 1.05, u)), t)
    return anim


def bambu(D):
    campo(12, 1.2, nev=((.012, .05, .045), .05), tufos=260, morros=False); bambuzal(5, 1.4)
    m = mat("toco", (.2, .36, .05), .45, cor2=(.34, .46, .08), escala=2); disco(m, (0, 0, .35), (.34, .34, .75)); disco(mat("bambuno", (.05, .11, .015), .6), (0, 0, .7), (.37, .37, .07))
    R = random.Random(3)
    for i in range(11):
        a = i / 11 * 2 * pi; gota(m, (.29 * cos(a), .29 * sin(a), .7), (.07, .07, R.uniform(.12, .34)), (.3 * sin(a), -.3 * cos(a), a))
    g = saci((0, 0, .1), esc=.66); f = luz("POINT", (0, -.45, .9), 8, (1, .85, .35), .2); luz("AREA", (-1.8, -2.4, 2.4), 45, (.6, .8, 1), 1.4, (0, 0, 1)); luz("AREA", (1.5, 1, 2.6), 140, (.7, 1, .6), 1, (0, 0, 1)); k = Camera(45, g.cab, 2.4); va = vagalumes(R, 16)
    def anim(t, u):
        q = suave(0, .55, u); g.raiz.location.z = mix(-.25, .24, q); g.olhar(.6 * sin(t * 3), .2, susto=.4 * (1 - q)); g.falar(sorriso=u > .6); va(t); f.data.energy = 8 + 14 * q
        k.solta((.15, mix(-3.4, -2.8, u), 1.35), (0, 0, .95), t)
    return anim


def redemoinho(D):
    dia(15, 1.6); g = saci(esc=.95); gira = vento(330, .2, 1.15, 2.5); k = Camera(32, None)
    def anim(t, u):
        x = mix(-.75, .35, suave(0, 1, u)); g.raiz.location = (x, 0, .35 + .1 * sin(t * 7)); g.raiz.rotation_euler.z = 2 * pi * suave(0, .75, u) * 2; gira(t, x)
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (0, -q * 1.5, 0)
        g.olhar(0, 0); g.falar(.08, .055); k.solta((.1, -5.0, 1.5), (x * .5, 0, 1.25), t, .025)
    return anim


def cavalo():
    p = mat("cavalo", (.3, .13, .05), .7, bump=.4, escala=30); c = mat("crina", (.035, .018, .01), .7); pr = mat("preto", (.004,) * 3, .1)
    bola(p, (.75, .2, 1.0), (.85, .38, .48))
    for x in (.2, 1.3):
        for y in (-.02, .42): tubo(p, [(x, y, .9), (x, y, .45), (x, y, .03)], [.14, .08, .07])
    tubo(p, [(.25, .15, 1.15), (-.1, .08, 1.55), (-.35, .03, 1.88)], [.34, .22, .18], res=10)
    tubo(p, [(-.33, 0, 1.95), (-.6, -.12, 1.76), (-.82, -.22, 1.52)], [.21, .16, .11], res=10)
    bola(p, (-.82, -.22, 1.52), (.13, .12, .12))
    bola(pr, (-.55, -.28, 1.91), (.045, .035, .05)); bola(mat("brilho", (1, 1, 1), .1, emis=2.5), (-.56, -.315, 1.93), .011)
    bola(pr, (-.89, -.31, 1.53), .025)
    for y in (-.1, .14): gota(p, (-.3, y, 2.06), (.08, .05, .3), (0, .1, 0))


def crina(D):
    campo(21, 1.6, nev=((.015, .035, .08), .03)); ceu_lua((-4, 30, 13), 1.6); cavalo(); R = random.Random(6); c = mat("crina", (.035, .018, .01), .7); fios = []; nos = []
    for i in range(30):
        q = i / 29; x = mix(-.32, .42, q); z = mix(2.13, 1.45, q); y = -.14
        tubo(c, [(x, .05, z), (x + .1, y - .05, z - .08), (x + .08 + R.uniform(-.05, .05), y - .1, z - R.uniform(.35, .55))], [.028, .02, .006], res=3)
        if i % 5 == 2: nos.append(bola(c, (x + .1, y - .13, z - .2), .001, seg=12))
    g = saci((.55, -.3, .75), -.55, .8); luz("AREA", (-2, -3, 2.8), 75, (.55, .7, 1), 1.6, (0, 0, 1.4)); luz("AREA", (1.5, 3, 3.5), 240, LUA, 1.6, (0, 0, 1.5)); luz("AREA", (1.2, -2.2, 1.4), 22, QUENTE, 1, (.3, 0, 1.4)); k = Camera(38, g.cab, 3); gira = vento(60, .2, .5, .8)
    def anim(t, u):
        g.olhar(-.6, -.1, raiva=.4); g.falar(sorriso=True); g.raiz.location.z = .75 + .05 * sin(t * 6); gira(t, .55, -.3)
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-1.5 + .35 * sin(t * 15 + i * pi), q * .15, 0); g.cotov[i].rotation_euler.x = -.5
        for j, n in enumerate(nos): a = suave(j * .12, j * .12 + .1, u); n.scale = (.065 * a + .0001, .055 * a + .0001, .055 * a + .0001)
        k.solta((-.1, mix(-4.5, -4.1, u), 1.6), (.1, 0, 1.5), t)
    return anim


def regra(D):
    mata(27, [(0, -4, 0, 1, 1.2)], nev=((.07, .035, .06), .06)); g = saci(); g.gorro.parent = None; base_ = Vector((0, 0, 1.3))
    pe = mat("maov", (.45, .23, .13), .5, sss=.1); mg = mat("mangav", (.12, .24, .34), .9, bump=.35, escala=30); h = vazio()
    tubo(mg, [(.62, -.05, .75), (.35, -.05, .42)], [.14, .11], h); tubo(pe, [(.35, -.05, .42), (.1, -.05, .1)], [.085, .07], h); bola(pe, (.07, -.05, .06), (.13, .09, .1), pai=h)
    for i in range(4): tubo(pe, [(.04 + .04 * (i - 1.5), -.08, .06), (-.06 + .045 * (i - 1.5), -.14, -.02), (-.08 + .045 * (i - 1.5), -.08, -.12)], [.036, .032, .024], h)
    luz("AREA", (-1.6, -2.4, 2.2), 50, (1, .6, .35), 1.2, (0, 0, 1.4)); luz("AREA", (1.8, 2, 3), 170, (.8, .35, .9), 1.4, (0, 0, 1.4)); k = Camera(40, g.cab, 2.4)
    def anim(t, u):
        a = suave(.05, .42, u); b = suave(.52, .9, u); sobe = Vector((.25 * b, 0, .5 * b))
        g.gorro.location = base_ + sobe; h.location = base_ + Vector((.2, -.28, .72)) + Vector((.7, 0, 1.1)) * (1 - a) + sobe
        g.olhar(.5 * a, .9 * a, susto=.8 * a); g.falar(.05 + .02 * b, .012 + .06 * b)
        k.solta((.05, -3.5, 1.55), (.05, 0, 1.65), t)
    return anim


def peneira_(D):
    dia(33, 1.8); v = velho((-.85, .1, 0), .5); g = saci((.65, .2, .2), esc=.85); gira = vento(240, .2, .75, 2.1); p = peneira((0, 0, 0)); k = Camera(30, None)
    def anim(t, u):
        q = suave(.35, .68, u); g.raiz.rotation_euler.z = t * 11 * (1 - q); g.raiz.location.z = .2 * (1 - q); gira(t, .65, .2, 1 - .9 * suave(.65, .85, u))
        a = Vector((-.45, -.35, 1.9)); b = Vector((.65, .15, 1.95)); pos = a.lerp(b, q) + Vector((0, 0, .8 * sin(pi * q))); c = suave(.68, .8, u); p.location = pos + Vector((0, 0, -.15 * c)); p.rotation_euler = (.5 * (1 - c), 2 * pi * q, 0)
        v.olhar(.6, 0, raiva=.5); v.falar(.06, .03)
        for i, w in enumerate((-1, 1)): v.bracos[i].rotation_euler = (mix(-2.3, -1.1, q), -w * .1, .3); v.cotov[i].rotation_euler.x = -.5
        g.olhar(-.5, .3 * q, susto=q); g.falar(.06, .02 + .04 * q); k.solta((0, -5.6, 1.7), (0, 0, 1.3), t)
    return anim


def leva(D):
    dia(33, 1.8); v = velho((-.45, -.15, 0), .12); g = saci((.55, .35, -.3), -.3, .9, com_gorro=False); p = peneira((.6, .25, .12), .9); p.rotation_euler = (.25, .2, 0); gr = gorro(); gr.scale = (.8,) * 3; k = Camera(34, v.cab, 4)
    def anim(t, u):
        a = suave(0, .5, u); v.bracos[1].rotation_euler = (0, -mix(.9, 2.2, a), 0); v.olhar(.4, 0); v.falar(sorriso=True)
        gr.location = (mix(.2, .27, a), -.25, mix(.95, 1.38, a) + .02 * sin(t * 6)); gr.rotation_euler = (0, .2 * sin(t * 4), 0)
        g.olhar(-.6, .7, raiva=.8); g.falar(.05, .012); k.solta((.15, mix(-4.8, -4.4, u), 1.7), (0, 0, 1.4), t)
    return anim


def ouro(D):
    cozinha(); g = saci((0, -.1, .02), com_gorro=False); sentar(g); k = Camera(45, g.cab, 2.2); m = mat("ouro", (1, .6, .06), .25, emis=.45); m2 = mat("ouro2", (.8, .4, .03), .3, emis=.3)
    L = []
    for i in range(12):
        e = vazio(); disco(m, (0, 0, 0), (.085, .085, .022), (pi / 2, 0, 0), e); disco(m2, (0, -.013, 0), (.055, .055, .006), (pi / 2, 0, 0), e); L.append(e)
    F = D
    def anim(t, u):
        some = suave(.52, .66, u)
        for i, e in enumerate(L):
            a = i / 12 * 2 * pi + t * 1.6; s = suave(i * .015, i * .015 + .12, u) * (1 - some); e.location = (.56 * cos(a), -.1 + .3 * sin(a), 1.92 + .1 * sin(a * 2)); e.rotation_euler = (0, 0, t * 4 + i); e.scale = (s + .0001,) * 3
        g.olhar(.7 * sin(t * 4) * (1 - some), .8 * (1 - some), raiva=.5 * (1 - some), susto=.6 * some); g.falar(sorriso=u < .5); g.falar(.045, .03) if u >= .5 else None
        k.solta((.1, mix(-3.3, -2.9, u), 1.45), (0, 0, 1.45), t)
    return anim


def cafe(D):
    cozinha(); v = velho((-.5, .65, -.1), .2, chapeu=True); g = saci((.45, .55, .12), -.3, com_gorro=False); sentar(g); a_ = cafe_(-.28, -.34); b_ = cafe_(.3, -.34); gr = gorro(None, (-.75, -.2, .76)); gr.scale = (.5,) * 3; k = Camera(44, v.cab, 3.5)
    def anim(t, u):
        a_(t); b_(t + .4); q = suave(0, .4, u); v.bracos[1].rotation_euler = (-1.0 * q, -.1, .3 * q); v.cotov[1].rotation_euler.x = -.7
        v.olhar(.7, -.1, susto=.3); v.cab.rotation_euler = (.05, .08 * sin(t * 2), .15); v.falar(.06, .015 + .03 * abs(sin(t * 11))) if u < .85 else v.falar(sorriso=True)
        g.olhar(-.7, .3, susto=.5 * suave(.3, .6, u)); g.falar(.045, .012); k.solta((.1, mix(-4.4, -4.0, u), 2.25), (0, .2, 1.3), t)
    return anim


def mesa_sono():
    cozinha(); v = velho((-.5, .65, -.15), .15); sentar(v); g = saci((.5, .55, .14), -.25, com_gorro=False); sentar(g); a_ = cafe_(-.6, -.34); b_ = cafe_(.82, -.3); gr = gorro(None, (.05, -.32, .77)); gr.scale = (.56,) * 3
    def dorme(t):
        a_(t); b_(t + .4); r = sin(t * 2.2); v.olhar(0, 0, abre=0); v.falar(.035, .014 + .012 * r); v.cab.rotation_euler = (.28 + .03 * r, .3, 0)
    return v, g, dorme


def dorme(D):
    v, g, dm = mesa_sono(); k = Camera(42, g.cab, 3.5)
    def anim(t, u):
        dm(t); q = suave(.45, .65, u); g.olhar(mix(-.8, -.2, q), mix(.1, -.9, q), susto=.3 * q); g.falar(.04, .012); g.cab.rotation_euler = (.14 * q, 0, -.2 * (1 - q))
        k.solta((.1, mix(-4.5, -3.9, suave(0, 1, u)), 2.3), (.03, .1, 1.25), t)
    return anim


def porta(D):
    v, g, dm = mesa_sono(); g.raiz.location.x = -.05; g.raiz.location.y = .65; v.raiz.location.x = -1.1; k = Camera(34, None)
    def anim(t, u):
        dm(t); q = suave(.1, .5, u); g.raiz.rotation_euler.z = .35 * q; g.olhar(.9 * q, 0, susto=.4); g.falar(.045, .02)
        k.solta((mix(-.1, -.5, u), mix(-4.6, -4.3, u), 2.1), (mix(.25, .65, suave(0, 1, u)), .8, 1.3), t)
    return anim


def voto(D):
    v, g, dm = mesa_sono(); k = Camera(58, g.cab, 2.2)
    def anim(t, u):
        dm(t); a = suave(.2, .3, u) - suave(.45, .55, u); b = suave(.5, .6, u) - suave(.75, .85, u)
        g.olhar(-.5 * a + .9 * b, -.8 * a, susto=.2); g.falar(sorriso=u > .86); g.falar(.04, .014) if u <= .86 else None; g.cab.rotation_euler = (.1 * a, 0, -.15 * a + .25 * b)
        k.solta((-.5, mix(-4.3, -3.6, suave(0, 1, u)), 2.35), (.3, .25, 1.17), t)
    return anim


CENAS = dict(nasceu=nasceu, perna=perna, bambu=bambu, redemoinho=redemoinho, crina=crina, regra=regra, peneira=peneira_, leva=leva, ouro=ouro, cafe=cafe, dorme=dorme, porta=porta, voto=voto)
