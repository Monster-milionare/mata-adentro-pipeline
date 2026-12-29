"""Voce nasceu como o Urutau: 12 planos."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].startswith(pal)][n] - .06
    ini = lambda i: F[i]["ini"] - .05
    c = [("nasceu", 0), ("galho", ini("galho")), ("olhos", w("galho", "E")), ("parado", ini("regra")), ("menino", ini("menino")), ("conta", ini("conta")),
         ("jantar", ini("virada")), ("noite", ini("mae")), ("mae", w("mae", "A")), ("grito", ini("grito")), ("voto_a", ini("voto")), ("voto_b", w("voto", "B"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas do episodio
class Urutau:
    """Ave-galho virada para -Y. Base (pes) na origem; cabeca em z=1.0."""

    def __init__(s, loc, giro=0, esc=1):
        s.raiz = vazio(loc); s.raiz.rotation_euler = (0, 0, giro); s.raiz.scale = (esc,) * 3; R = random.Random(12)
        p = mat("urupena", (.2, .13, .075), .9, bump=1, escala=14, cor2=(.42, .33, .22), estica=(3, 3, .6))
        e = mat("uruesc", (.07, .042, .025), .9, bump=.6, escala=20); c = mat("uruclaro", (.5, .42, .3), .9, bump=.5, escala=20)
        bola(p, (0, .02, .43), (.29, .25, .52), pai=s.raiz, seg=48)
        for i in range(5): folha(e if i % 2 else p, ((i - 2) * .065, .12, .2), (.6, .55, .8), (-1.9, 0, (i - 2) * .12), s.raiz)
        for i in range(90):
            a = R.uniform(-pi, pi); z = R.uniform(.08, .82); q = math.sqrt(max(0, 1 - ((z - .43) / .52) ** 2))
            bola(R.choice((e, e, c)), (.29 * q * sin(a), .02 - .25 * q * cos(a), z), (.016, .012, R.uniform(.045, .085)), (0, 0, a), s.raiz, 8)
        for k in (-1, 1):
            folha(e, (k * .25, .02, .7), (.8, .75, 1), (-1.75, k * .2, -k * .15), s.raiz)
            for j in range(3): tubo(c, [(k * .1 + (j - 1) * .035, -.08, .02), (k * .1 + (j - 1) * .05, -.19, -.05)], [.016, .008], s.raiz, 2)
        C = s.cab = vazio((0, 0, 1.0), s.raiz)
        bola(p, (0, 0, .02), (.39, .31, .28), pai=C, seg=48)
        am = mat("uruiris", (1, .62, .02), .2, emis=.7); pre = mat("preto", (.004,) * 3, .1); br = mat("brilho", (1, 1, 1), .1, emis=2.5)
        s.olhos, s.lid = [], []
        for k in (-1, 1):
            o = vazio((k * .19, -.25, .07), C); s.olhos.append(o); bola(e, (0, .03, 0), (.155, .06, .155), pai=o)
            bola(am, (0, -.015, 0), (.133, .07, .133), pai=o); bola(pre, (0, -.08, 0), (.062, .018, .07), pai=o); bola(br, (-.035, -.1, .035), .017, pai=o, seg=12)
            l = vazio((k * .19, -.262, .07), C); s.lid.append(l); bola(p, (0, 0, 0), (.15, .08, .15), pai=l); tubo(e, [(-.12, -.07, -.01), (0, -.093, -.04), (.12, -.07, -.01)], [.008, .016, .008], l, 3)
            for j in range(4): tubo(c, [(k * (.24 + j * .02), -.19, .16), (k * (.33 + j * .05), -.2, .27 + j * .045)], [.013, .003], C, 2)
        bi = mat("urubico", (.1, .075, .055), .45)
        tubo(bi, [(0, -.29, -.035), (0, -.37, -.06), (0, -.375, -.115)], [.04, .024, .006], C)
        s.boca = bola(mat("urugoela2", (.09, .006, .008), .8, spec=.1), (0, -.235, -.13), (.001,) * 3, pai=C)
        s.mand = vazio((0, -.05, -.1), C); bola(p, (0, -.15, -.035), (.27, .17, .055), pai=s.mand); tubo(e, [(-.25, -.14, -.005), (0, -.325, -.015), (.25, -.14, -.005)], [.008, .016, .008], s.mand, 3)

    def por(s, t, abre=1, bico=0, x=0, z=0, giro=0, inclina=0):
        for o, l in zip(s.olhos, s.lid):
            o.scale = (1, 1, abre) if abre > .1 else (.001,) * 3; l.scale = (1, 1, 1) if abre <= .1 else (.001,) * 3
            o.rotation_euler = (z * .25, 0, x * .3)
        s.mand.location.z = -.1 - .2 * bico; s.mand.rotation_euler.x = .5 * bico
        s.boca.scale = (.22 * min(1, bico * 3) + .001, .08, .16 * bico + .001); s.boca.location.z = -.13 - .08 * bico
        s.cab.rotation_euler = (inclina, 0, giro)


def toco(x, y, alt=1.15):
    m = mat("tococasca", (.09, .052, .028), .9, bump=1, escala=6, cor2=(.22, .16, .09), estica=(3, 3, .5))
    tubo(m, [(x, y, -.2), (x, y, alt * .25), (x + .02, y, alt * .7), (x, y, alt)], [.34, .23, .18, .17], res=10)
    tubo(m, [(x - .1, y + .02, alt * .55), (x - .42, y + .05, alt * .72), (x - .55, y + .05, alt * .98)], [.07, .05, .025])


def agachado(g, z=-.27):
    g.raiz.location.z = z
    for i, k in enumerate((-1, 1)):
        g.pernas[i].rotation_euler.x = -1.45; g.joelhos[i].rotation_euler.x = 2.1
        g.bracos[i].rotation_euler = (-.75, k * -.1, 0); g.cotov[i].rotation_euler = (-1.5, 0, -k * .7)


def bosque(semente, hora, nev):
    """Mata aberta, com ceu e sol da hora pedida."""
    NEVOA.update(cor=nev, k=.025); r = random.Random(semente); chao((.11, .07, .03), (.08, .16, .03)); ceu(hora)
    for i in range(16): arvore((-1) ** i * r.uniform(1.9, 7), r.uniform(2, 11), r.uniform(.18, .36), 8, r)
    for i in range(34): moita(r.choice((-1, 1)) * r.uniform(1.2, 3.8), r.uniform(.4, 7), r.uniform(.6, 1.2), r, r.choice(("v1", "v2", "v3")))
    for i in range(10): moita(r.uniform(-3, 3), r.uniform(3.5, 6), r.uniform(.8, 1.4), r, "v1")
    return r


NOITE = ((.02, .05, .09), .045)
LIVRE = [(0, -5, 0, 1, 1.3)]


def luar(z=1.8, frente=40):
    luz("AREA", (2.2, 2.5, 4), 190, LUA, 1.6, (0, 0, z)); luz("AREA", (-2, -2.6, 2.6), frente, (.55, .7, 1), 1.8, (0, 0, z)); luz("AREA", (1.4, -2.4, 1.6), 18, QUENTE, 1.2, (0, 0, z))


# ------------------------------------------------------------ planos
def nasceu(D):
    mata(4, LIVRE, nev=NOITE); toco(0, 0); b = Urutau((0, 0, 1.15)); luar(2.1, 48); an = particulas("polen", 30); k = Camera(55, b.cab, 2.2)
    def anim(t, u):
        a = suave(.12, .3, t); b.por(t, abre=a * (1 + .12 * suave(.3, .45, t)), bico=.3 * suave(.5, .8, t) * (1 - suave(1.1, 1.4, t)), giro=.08 * sin(t * 2)); an(t)
        k.solta((.05, mix(-2.9, -2.45, suave(0, 1, u)), 2.1), (0, 0, 2.1), t)
    return anim


def galho(D):
    bosque(8, "tarde", (.35, .16, .09)); toco(0, 0); b = Urutau((0, 0, 1.15)); luz("AREA", (-2, -3, 3), 60, (1, .75, .55), 2, (0, 0, 1.8)); an = particulas("polen", 50); k = Camera(40, b.cab, 3)
    def anim(t, u):
        q = suave(.1, .45, u); b.por(t, abre=1 - q, inclina=-.45 * q); an(t)
        k.solta((mix(.5, -.1, u), mix(-4.0, -4.8, u), 1.6), (0, 0, 1.55), t)
    return anim


def olhos(D):
    bosque(8, "tarde", (.35, .16, .09)); toco(0, 0); b = Urutau((0, 0, 1.15)); luz("AREA", (-1.6, -2.4, 2.6), 45, (1, .75, .55), 1.5, (0, 0, 2.1)); k = Camera(56, b.cab, 2.8)
    asa = mat("borbo", (.05, .45, .95), .5, emis=.4, luz_dentro=.35); v = vazio(); A = [folha(asa, (0, 0, 0), (.28, .09, .05), (0, 0, s * pi / 2), v) for s in (-1, 1)]
    def anim(t, u):
        x = mix(-.6, .65, u); v.location = (x, -.6, 2.4 + .06 * sin(t * 7)); b.por(t, abre=0, giro=x * .55, inclina=-.05)
        for a, s in zip(A, (-1, 1)): a.rotation_euler.y = s * .9 * sin(t * 18)
        k.solta((0, mix(-2.9, -2.6, u), 2.15), (0, 0, 2.13), t, .006)
    return anim


def parado(D):
    bosque(11, "manha", (.2, .2, .22)); toco(0, 0); b = Urutau((0, 0, 1.15)); cp = capivara((-1.6, -.5, 0), pi / 2, 1.15); poca(0, -1.3, .05, 1.5); k = Camera(34, None)
    def anim(t, u):
        cp.location.x = mix(-1.3, 1.25, u); cp.location.z = .03 * abs(sin(t * 8)); b.por(t, abre=0, inclina=-.45)
        k.solta((.2, -5.4, 1.9), (0, 0, 1.15), t)
    return anim


def menino_(D):
    bosque(15, "tarde", (.3, .14, .1)); toco(0, 0); b = Urutau((0, 0, 1.15)); g = menino((2, -.2, 0), -pi / 2); luz("AREA", (0, -3.5, 2.6), 80, (1, .78, .6), 2, (.4, 0, 1.2)); k = Camera(35, None)
    def anim(t, u):
        q = suave(0, .62, u); a = suave(.62, .82, u); g.raiz.location.x = mix(2.1, .72, q); g.raiz.rotation_euler.z = mix(-pi / 2, 0, a)
        if a <= 0: g.andar(t * 13, .8 * (1 - suave(.5, .62, u)), .6)
        else:
            agachado(g, -.27 * a)
            for i in range(2): g.pernas[i].rotation_euler.x = -1.45 * a; g.joelhos[i].rotation_euler.x = 2.1 * a
        g.olhar(-.6 * (1 - a), 0); g.falar(.05, .01, True); b.por(t, abre=.3 * suave(.5, .7, u), x=1, inclina=-.3 * (1 - suave(.5, .8, u)))
        k.solta((.35, mix(-5.2, -4.6, u), 1.7), (.35, 0, 1.25), t)
    return anim


def conta(D):
    bosque(19, "tarde", (.2, .09, .1)); toco(-.75, .25); b = Urutau((-.75, .25, 1.15)); g = menino((0, 0, 0)); agachado(g); luz("AREA", (-1.4, -2.6, 1.8), 38, (1, .65, .4), 1.4, (0, 0, 1)); w = bpy.context.scene.world; bg = next(q for q in w.node_tree.nodes if q.type == "BACKGROUND"); f0 = bg.inputs[1].default_value
    s = next(o for o in bpy.context.scene.collection.objects if o.name.startswith("sol")); e0 = s.data.energy; k = Camera(50, g.cab, 2.4)
    def anim(t, u):
        q = suave(.1, 1, u); bg.inputs[1].default_value = f0 * (1 - .65 * q); s.data.energy = e0 * (1 - .8 * q)
        fala = abs(sin(t * 8)); g.falar(.045, .006 + .025 * fala); g.olhar(.2 * sin(t), .2 - .5 * q, abre=1 - .3 * q, susto=.2 * q); g.cab.rotation_euler = (.1 * q, .05 * sin(t * 2), .04 * sin(t * 1.3))
        g.cotov[1].rotation_euler.x = -1.9 + .2 * sin(t * 4); b.por(t, abre=.45, x=1, z=-1, giro=.25)
        k.solta((.15, mix(-3.4, -2.8, u), 1.35), (-.2, 0, 1.3), t)
    return anim


def jantar(D):
    NEVOA.update(cor=(.1, .06, .03), k=.01); w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; cinema.degrade((.08, .05, .03), (.03, .02, .02), 1)
    piso_molhado(cor=(.12, .06, .03), rug=.3); pa = mat("parede", (.55, .28, .12), .9, bump=.3); md = mat("mesa", (.2, .09, .035), .4, bump=.3)
    caixa(pa, (0, 1.6, 2), (7, .2, 4.4)); caixa(md, (0, 1.47, 2.25), (1.25, .06, 1.15)); caixa(mat("janela", (.015, .04, .12), .3, emis=.5), (0, 1.43, 2.25), (1.05, .04, .95)); caixa(md, (0, 1.4, 2.25), (.05, .03, .95))
    caixa(md, (0, -.35, .72), (2.2, .8, .1))
    for x in (-.95, .95): caixa(md, (x, -.35, .35), (.1, .1, .72))
    a = menino((-.62, .15, 0), .35); m = menina((.62, .15, 0), -.35); m.olho(0, 1); m.olho(1, 1)
    prato = mat("prato", (.8, .8, .75), .3); co = mat("comida", (.8, .45, .05), .8, bump=1, escala=30)
    for x in (-.55, .55): disco(prato, (x, -.45, .79), (.25, .25, .03)); bola(co, (x, -.45, .81), (.17, .17, .09))
    disco(mat("lampada", (1, .7, .3), .5, emis=1.3), (0, 0, 2.62), (.24, .24, .14)); facho((0, 0, 2.55), (0, 0, .7), .15, 1.15, (1, .7, .35), .16); luz("POINT", (0, -.1, 2.35), 90, (1, .65, .3), .25); luz("AREA", (-1.5, -3, 2.2), 45, (1, .75, .5), 1.5, (0, 0, 1.2)); k = Camera(34, None)
    def anim(t, u):
        for i, (g, s) in enumerate(((a, 1), (m, -1))):
            q = .5 + .5 * sin(t * 7 + i * 2.4); g.falar(.06, .01 + .04 * q, i == 1 and q < .5); g.olhar(.7 * s, -.2); g.cab.rotation_euler = (.08 * q, .05 * sin(t * 3 + i), s * .25)
            g.bracos[0].rotation_euler = (-.5 - .9 * q, .1, 0); g.cotov[0].rotation_euler.x = -1.2 - .5 * q; g.bracos[1].rotation_euler = (-.6, -.1, 0); g.cotov[1].rotation_euler.x = -1.2
        k.solta((0, mix(-5.0, -4.4, u), 1.75), (0, 0, 1.45), t)
    return anim


def noite(D):
    mata(23, LIVRE, nev=NOITE, sombra=0); toco(-.6, .1); b = Urutau((-.6, .1, 1.15)); g = menino((.45, -.1, 0), -.15); agachado(g); luar(1.4, 36); r = random.Random(3); va = vagalumes(r, 26); k = Camera(40, g.cab, 3)
    def anim(t, u):
        va(t); g.olhar(.7 * sin(t * 2.2), .4, susto=.8); g.falar(.04, .014); g.cab.rotation_euler = (-.05, .02 * sin(t * 23), .25 * sin(t * 1.8)); b.por(t, abre=1, x=1, z=-1, giro=.35, inclina=.15)
        k.solta((.1, mix(-4.3, -3.7, u), 1.6), (-.1, 0, 1.45), t)
    return anim


def mae(D):
    mata(29, [(-3, 0, 3, 0, 1.3), (0, -5, 0, 1, 1.3)], nev=((.012, .035, .075), .05))
    g = Gente((-.7, 0, 0), pi / 2 * .65, 1.3, pele=(.42, .2, .11), roupa=(.45, .08, .2), calca=(.1, .07, .15), cabeca=.74, descalco=False, nome="mae"); g.orelhas()
    cab = mat("maecab", (.04, .018, .01), .6); bola(cab, (0, .07, .09), (.4, .36, .34), pai=g.cab); bola(cab, (0, .34, .22), .17, pai=g.cab)
    lan, ll = lanterna(g.maos[1], (0, -.02, -.3), 45); poca(.2, -.55, altura(.2, -.55) + .03, 1.0); luar(1.6, 22)
    f = facho((-.2, -.25, 1.35), (-2.6, -1.0, .5), .05, .6, (1, .75, .4), .3); k = Camera(34, None); va = vagalumes(random.Random(9), 14)
    def anim(t, u):
        va(t); x = mix(-.1, -.75, u); g.raiz.location.x = x; g.raiz.rotation_euler.z = -1.15; g.andar(t * 6, .4, .1); g.bracos[1].rotation_euler = (-1.25, -.1, 0); g.cotov[1].rotation_euler.x = -.4
        f.location = (x - .55, -.3, 1.45); g.olhar(.4 * sin(t * 3), 0, susto=.6); g.falar(.07, .02 + .05 * abs(sin(t * 5)))
        k.solta((-.2, -4.8, 1.7), (-.5, -.2, 1.15), t)
    return anim


def grito(D):
    mata(31, LIVRE, nev=((.035, .02, .09), .06)); toco(0, 0); b = Urutau((0, 0, 1.15)); ceu_lua((.7, 14, 6.2), 1.5); luz("AREA", (2, 2.5, 4), 220, (.65, .45, 1), 1.5, (0, 0, 2)); luz("AREA", (-2, -2.4, 2.6), 45, (.4, .75, 1), 1.6, (0, 0, 2)); k = Camera(52, b.cab, 2.4)
    def anim(t, u):
        q = suave(.3, .55, u); b.por(t, abre=1 + .15 * q, bico=q * (.85 + .15 * sin(t * 17)), inclina=-.22 * q, z=q)
        k.solta((.1, mix(-3.4, -2.7, suave(0, 1, u)), mix(2.0, 1.85, u)), (0, 0, 2.05), t, .008 + .02 * q)
    return anim


def voto_a(D):
    mata(37, LIVRE, nev=NOITE); toco(-.65, .2); b = Urutau((-.65, .2, 1.15)); g = menino((.4, -.15, 0), -.2); agachado(g); luar(1.4, 30)
    q_ = luz("AREA", (2.6, -.6, 1.8), 0, (1, .6, .25), .8, (.3, 0, 1)); f = facho((2.6, .1, 1.7), (.2, -.1, .9), .05, .7, (1, .72, .35), .3); k = Camera(38, g.cab, 3)
    def anim(t, u):
        q = suave(.3, .6, u); s = suave(.6, .8, u); q_.data.energy = 110 * q; f.scale = (q + .001, q + .001, f.scale.z)
        b.por(t, abre=1, bico=(.75 + .2 * sin(t * 17)) * suave(.04, .15, u) * (1 - suave(.35, .45, u)), giro=.3, x=1)
        g.olhar(mix(-.7, .8, s), .5 * (1 - s), susto=1 - .7 * s); g.falar(.05, .045 * (1 - s) + .008); g.cab.rotation_euler = (-.1, 0, mix(-.5, .35, s))
        k.solta((.2, mix(-4.6, -4.2, u), 1.6), (-.05, 0, 1.45), t)
    return anim


def voto_b(D):
    mata(41, LIVRE, nev=((.02, .05, .09), .04)); toco(-.42, .15); b = Urutau((-.42, .15, 1.15)); g = menino((.45, -.1, 0), -.55); agachado(g); luar(1.6, 42); va = vagalumes(random.Random(5), 30, (-1.6, 1.6, -1, 2, .6, 2.6)); an = particulas("polen", 25); k = Camera(42, g.cab, 2.8)
    def anim(t, u):
        va(t); an(t); g.olhar(-.8, .9); g.falar(.05, .01, True); g.cab.rotation_euler = (-.2, .08, -.15 + .02 * sin(t * 2))
        p = suave(.4, .46, u) - suave(.52, .58, u); b.por(t, abre=1 - .95 * p, giro=.4, x=1, z=-1, inclina=.18)
        k.solta((.1, mix(-4.2, -3.7, u), 1.55), (-.02, 0, 1.55), t)
    return anim


CENAS = dict(nasceu=nasceu, galho=galho, olhos=olhos, parado=parado, menino=menino_, conta=conta, jantar=jantar, noite=noite, mae=mae, grito=grito, voto_a=voto_a, voto_b=voto_b)
