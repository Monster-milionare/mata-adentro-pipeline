"""Voce nasceu como o Boi da Cara Preta: 13 planos."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal): return [x[1] for x in F[i]["palavras"] if x[0].strip(".,:!?").lower() == pal][0] - .06
    def ini(i): return F[i]["ini"] - .05
    c = [("nasceu", 0), ("cantiga", ini("cantiga")), ("regra", ini("regra")), ("susto", w("regra", "e")), ("mae", ini("mae")), ("janela", ini("janela")), ("mugido", w("janela", "solta")),
         ("capim", ini("capim")), ("sono", ini("sono")), ("pede", ini("pede")), ("voto_a", ini("voto")), ("voto_b", w("voto", "b")), ("comenta", w("voto", "comenta"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas
def bloco(m, x0, x1, y0, y1, z0, z1):
    V = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new("bloco"); me.from_pydata(V, [], F); me.materials.append(m)
    o = bpy.data.objects.new("bloco", me); bpy.context.scene.collection.objects.link(o); return o


class Boi:
    """Boi claro de cara preta, virado para -Y. Cabeca a 1.7 de altura."""

    def __init__(s, loc=(0, 0, 0), giro=0, esc=1, corpo=True):
        s.raiz = vazio(loc); s.raiz.rotation_euler = (0, 0, giro); s.raiz.scale = (esc,) * 3
        preto = mat("caraboi", (.028, .023, .032), .55, bump=.6, escala=30, cor2=(.055, .045, .058))
        foc = mat("focinho", (.36, .19, .17), .42, sss=.2); couro = mat("couroboi", (.62, .45, .26), .8, bump=.6, escala=24, cor2=(.78, .62, .4))
        chifre = mat("chifre", (.82, .7, .45), .35); escuro = mat("boca", (.09, .012, .012), .5)
        bra = mat("branco", (.92, .9, .86), .18); pre = mat("preto", (.004,) * 3, .1); br = mat("brilho", (1, 1, 1), .1, emis=2.5); iri = mat("irisboi", (.55, .24, .02), .2, emis=.4)
        C = s.cab = vazio((0, 0, 1.7), s.raiz)
        bola(preto, (0, 0, 0), (.42, .4, .46), pai=C, seg=48); bola(foc, (0, -.34, -.24), (.33, .25, .22), pai=C, seg=48)
        for k in (-1, 1): bola(escuro, (k * .13, -.575, -.19), (.055, .03, .042), (0, k * .5, 0), C)
        s.mand = vazio((0, -.08, -.34), C); bola(foc, (0, -.26, -.08), (.26, .24, .09), pai=s.mand); bola(escuro, (0, -.26, -.02), (.21, .2, .05), pai=s.mand)
        s.olhos, s.pup, s.sobr = [], [], []
        for k in (-1, 1):
            o = vazio((k * .2, -.345, .1), C); s.olhos.append(o); bola(bra, (0, 0, 0), (.12, .08, .13), pai=o)
            q = vazio((0, 0, 0), o); s.pup.append(q); bola(iri, (0, -.068, 0), (.066, .022, .074), pai=q); bola(pre, (0, -.084, 0), (.036, .014, .045), pai=q); bola(br, (-.025, -.097, .03), .013, pai=q, seg=12)
            v = vazio((k * .2, -.41, .26), C); s.sobr.append(v); tubo(preto, [(-.13, .03, 0), (0, -.02, .03), (.13, .03, 0)], [.022, .045, .022], v)
            tubo(chifre, [(k * .26, 0, .32), (k * .55, 0, .42), (k * .62, -.03, .62), (k * .52, -.06, .8)], [.09, .07, .045, .008], C, 8)
            bola(preto, (k * .53, .03, .12), (.2, .065, .095), (0, k * .3, 0), C); bola(foc, (k * .55, -.025, .12), (.13, .025, .055), (0, k * .3, 0), C)
        for i in range(7): gota(preto, (-.15 + i * .05, -.2, .39), (.05, .04, .15 + .05 * (i % 2)), (.5, (i - 3) * .2, 0), C)
        s.pernas = []
        if corpo:
            tubo(couro, [(0, .12, 1.55), (0, .45, 1.35), (0, .75, 1.15)], [.27, .35, .42], s.raiz, 10); bola(couro, (0, 1.15, 1.1), (.55, .85, .52), pai=s.raiz, seg=48)
            tubo(mat("fitaboi", (.65, .03, .03), .6), [(-.33, .28, 1.45), (0, .06, 1.2), (.33, .28, 1.45)], [.035] * 3, s.raiz)
            bola(mat("sino", (.95, .62, .08), .25, emis=.25), (0, .02, 1.1), (.09, .09, .11), pai=s.raiz)
            for x in (-.3, .3):
                for y in (.7, 1.65):
                    p = vazio((x, y, .9), s.raiz); s.pernas.append(p); tubo(couro, [(0, 0, .1), (0, 0, -.4), (0, 0, -.8)], [.17, .11, .09], p); disco(preto, (0, -.02, -.84), (.11, .12, .12), pai=p)
            tubo(couro, [(0, 1.95, 1.3), (0, 2.2, 1.0), (.05, 2.25, .6)], [.05, .035, .025], s.raiz); gota(preto, (.05, 2.25, .62), (.09, .09, .3), (pi, 0, 0), s.raiz)

    def cara(s, t, boca=0, abre=1, raiva=0, x=0, z=0):
        s.mand.rotation_euler.x = boca
        for o, p, v, k in zip(s.olhos, s.pup, s.sobr, (-1, 1)):
            o.scale = (1, 1, max(.07, abre)); p.location = (x * .045, 0, z * .05)
            v.location.z = .26 - .045 * raiva - .14 * (1 - min(1, abre)); v.rotation_euler = (0, k * -.45 * raiva, 0)

    def trote(s, fase, amp=.6):
        for i, p in enumerate(s.pernas): p.rotation_euler.x = amp * sin(fase + (0 if i in (0, 3) else pi))


def ar(cor=(.02, .03, .07), k=.012): NEVOA.update(cor=cor, k=k)


def quarto(manha=False):
    """Quarto: parede com janela em x=.55, cama a esquerda, chao encerado que espelha."""
    ar((.035, .025, .05), .012); ceu("manha" if manha else "noite", 1)
    pa = mat("parede", (.2, .24, .38), .9, bump=.25, escala=6, cor2=(.24, .29, .44)); ma = mat("madq", (.2, .09, .035), .5, bump=.4, escala=10, cor2=(.3, .15, .06), estica=(1, 1, .2))
    for x0, x1, z0, z1 in ((-4, -.3, 0, 4.2), (1.4, 4, 0, 4.2), (-.3, 1.4, 0, .95), (-.3, 1.4, 2.75, 4.2)): bloco(pa, x0, x1, 1.6, 1.8, z0, z1)
    for x0, x1, z0, z1 in ((-.38, -.28, .9, 2.8), (1.38, 1.48, .9, 2.8), (-.38, 1.48, .87, .97), (-.38, 1.48, 2.74, 2.84)): bloco(ma, x0, x1, 1.54, 1.68, z0, z1)
    piso_molhado((0, -1, 0), (9, 5.4), cor=(.09, .04, .018), rug=.16, nome="assoalho")
    bloco(ma, -1.55, -.05, -.35, .95, 0, .38); bloco(ma, -1.6, -.0, .9, 1.05, 0, 1.3)
    co = mat("colcha", (.08, .3, .32), .95, bump=.5, escala=14, cor2=(.11, .4, .4)); bloco(co, -1.52, -.08, -.38, .55, .34, .66)
    tubo(mat("lencol", (.85, .82, .72), .9), [(-1.5, -.34, .67), (-.1, -.34, .67)], [.06, .06])
    bola(mat("travesseiro", (.85, .82, .75), .9), (-.8, .75, .75), (.5, .22, .2))
    bloco(ma, -2.1, -1.65, .5, .95, 0, .75); bola(mat("abajur", (1, .55, .18), .8, emis=1.2), (-1.87, .72, 1.0), (.17, .17, .2))
    luz("POINT", (-1.75, .2, 1.3), 38, (1, .55, .22), .3)
    luz("AREA", (1.4, 3, 3.2), 150, LUA, 1.4, (.4, .5, 1.2))
    luz("AREA", (.8, -3, 2.4), 34, (.55, .65, 1), 2, (0, 0, 1.2))
    if not manha:
        facho((1.3, 2.3, 3.0), (-.2, -.3, 0), .2, .8, (.5, .68, 1), .12)
        ceu_lua((-.6 + 1.3, 14, 5.6), .55, f=1.4)
    return particulas("poeira", 60, (-1.8, 1.8, -1, 1.4, .2, 2.8))


def menina_na_cama(loc=(-.7, .2, .1), giro=.1):
    g = menina(loc, giro, 1.05); g.olho(0, 1); g.olho(1, 1); return g


def bracos(g, x, q=-1.0, lado=.1):
    for i, k in enumerate((-1, 1)): g.bracos[i].rotation_euler = (x, k * -lado, 0); g.cotov[i].rotation_euler = (q, 0, -k * .3)


def mamae(loc=(1.05, -.15, -.0), giro=-.45):
    g = Gente(loc, giro, 1.3, pele=(.42, .2, .11), roupa=(.5, .14, .2), calca=(.07, .06, .12), cabeca=.76, nome="mae"); g.orelhas(); C = g.cab
    ca = mat("maecab", (.035, .015, .008), .6); bola(ca, (0, .08, .09), (.41, .35, .34), pai=C, seg=40); bola(ca, (0, .2, .42), (.18, .18, .16), pai=C)
    for k in (-1, 1): bola(ca, (k * .33, .02, .04), (.09, .14, .25), pai=C)
    for i, k in enumerate((-1, 1)): g.pernas[i].rotation_euler.x = -1.5; g.joelhos[i].rotation_euler.x = 1.5
    ma = mat("madcad", (.14, .06, .025), .5); a = vazio(loc); a.rotation_euler = (0, 0, giro)
    for o in (caixa(ma, (0, .08, .52), (.62, .55, .09), pai=a), caixa(ma, (0, .34, 1.0), (.62, .08, .9), pai=a)): pass
    for x in (-.26, .26):
        for y in (-.12, .28): tubo(ma, [(x, y, .5), (x, y, 0)], [.035, .03], a)
    bracos(g, -.55, -1.0); return g


def capinzinho(g):
    m = mat("feixe", (.16, .4, .04), .7, cor2=(.4, .55, .08), escala=8, luz_dentro=.35); e = vazio((0, -.36, .3), g.corpo)
    for i in range(22): folha(m, ((i % 5 - 2) * .018, 0, 0), (.16, .12, .5), (1.25 + (i % 4) * .12, 0, (i - 11) * .28 + pi), e)
    return e


def nota(m, x, y, z):
    e = vazio((x, y, z)); bola(m, (0, 0, 0), (.1, .05, .075), (0, -.4, 0), e); tubo(m, [(.085, 0, .02), (.085, 0, .36), (.19, 0, .25)], [.015, .015, .012], e, 3); return e


def pasto(hora, semente):
    ar((.2, .09, .09) if hora == "tarde" else (.025, .045, .1), .012); ceu(hora); chao((.06, .1, .025), (.12, .17, .035)); R = random.Random(semente)
    g = mat("capimb", (.08, .16, .025), .7, cor2=(.2, .27, .05), escala=5, luz_dentro=.3)
    for i in range(420):
        x, y = R.uniform(-6, 6), R.uniform(-2.5, 9); e = R.uniform(.3, .7)
        if abs(x) < .9 and y < 1.5: e *= .4
        folha(g, (x, y, altura(x, y) - .01), (.2 * e, .3 * e, 1.3 * e), (R.uniform(.6, 1.15), 0, R.uniform(0, 6.28)))
    for x, y in ((-5, 9), (4.5, 11), (-2.8, 14), (7, 8)): arvore(x, y, .25, 4.5, R, False); bola(mat("copab", (.02, .06, .02), .9, bump=1, escala=3, cor2=(.04, .11, .03)), (x, y, 4.3), 1.4)
    return R


# ------------------------------------------------------------ planos
def nasceu(D):
    pasto("noite", 3); b = Boi(); luz("AREA", (2, 2, 3), 190, LUA, 1.5, (0, 0, 1.7)); luz("AREA", (-2, 1.5, 2.4), 120, (.3, .8, 1), 1.2, (0, 0, 1.7)); luz("AREA", (.6, -2.6, 2.3), 70, (1, .72, .45), 1.2, (0, 0, 1.6))
    k = Camera(48, b.cab, 2.2); an = particulas("polen", 30, (-1.5, 1.5, -1, 2, .5, 2.8))
    def anim(t, u):
        a = suave(.08, .35, t); b.cara(t, .05 + .2 * suave(.6, .9, t) - .2 * suave(1.3, 1.7, t), a, .35, 0, 0); b.cab.rotation_euler = (.1 - .1 * a, .05 * sin(t * 2), .03 * sin(t * 1.4)); an(t)
        k.solta((.1, mix(-3.9, -3.4, suave(0, 1, u)), 1.65), (0, 0, 1.54), t)
    return anim


def cantiga(D):
    pasto("tarde", 5); b = Boi((0, .3, 0), .35); m = mat("notam", (1, .8, .25), .4, emis=1.3); N = [(nota(m, 0, 0, 0), i) for i in range(9)]
    luz("AREA", (-2.5, -3, 2.5), 80, (1, .75, .55), 2, (0, 0, 1.2)); an = particulas("polen", 80, (-2.5, 2.5, -2, 3, .2, 3.2)); k = Camera(33, b.cab, 3)
    def anim(t, u):
        an(t); b.cara(t, .04, .12 + .05 * sin(t), 0); b.cab.rotation_euler = (.12, .13 * sin(t * 2.6), 0)
        for o, i in N: q = (i / 9 + t * .16) % 1; a = i * 2.4 + t * .7; o.location = (1.0 * cos(a), .35 * sin(a) - .2, 1.1 + 2.0 * q); o.scale = (suave(0, .15, q) * (1 - suave(.85, 1, q)) + .001,) * 3; o.rotation_euler.y = .25 * sin(t * 3 + i)
        k.solta((mix(1.0, .3, u), mix(-6.2, -5.4, u), 1.5), (0, .3, 1.35), t)
    return anim


def regra(D):
    pasto("noite", 9); b = Boi((0, 0, 0), -pi / 2 + .75); luz("AREA", (-3, 2, 3.5), 260, LUA, 2, (0, 0, 1)); luz("AREA", (1.5, -3.5, 2), 90, (.7, .75, 1), 2, (0, 0, 1.2))
    ceu_lua((-4, 30, 10), 1.6); [poca(x, y, altura(x, y) + .03, r) for x, y, r in ((-.3, -1.2, 1.0), (1.6, -.4, .7))]
    an = particulas("polen", 50, (-3, 3, -2, 3, .2, 2.6)); k = Camera(30, b.cab, 4)
    def anim(t, u):
        x = 2.0 - 1.15 * t; b.raiz.location = (x, .3, .1 * abs(sin(t * 9))); b.trote(t * 9, .7); b.cara(t, .1, 1, .2); an(t)
        k.solta((.2, -5.8, 1.2), (x * .6 - .1, 0, 1.35), t, .03)
    return anim


def susto(D):
    ar((.09, .006, .004), .05)
    w =bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; degrade((.2, .025, .006), (.012, 0, .006), 1)
    b = Boi(); luz("AREA", (.2, -1.4, .5), 55, (1, .22, .04), .5, (0, -.2, 1.6)); luz("AREA", (-1.8, 1.2, 2.6), 130, (1, .08, .05), 1, (0, 0, 1.7)); luz("AREA", (1.8, 1.2, 2.4), 110, (.35, .2, 1), 1, (0, 0, 1.7))
    an = particulas("brasa", 60, (-1.4, 1.4, -1, 1.5, .4, 3)); k = Camera(45, b.cab, 2.4)
    def anim(t, u):
        a = suave(0, .25, u); an(t); b.cara(t, .45 * a, 1, a, .15 * sin(t * 3), -.2); b.cab.rotation_euler = (.18 * a, .06 * sin(t * 11) * a, 0)
        k.solta((0, mix(-4.2, -3.1, suave(0, .7, u)), 1.3), (0, -.1, 1.55), t, .02)
    return anim


def mae(D):
    an = quarto(); g = menina_na_cama(); m = mamae((.65, -.05, 0), -.35); n = mat("notam", (1, .8, .25), .4, emis=1.3); N = [nota(n, 0, 0, 0) for i in range(4)]; k = Camera(34, m.cab, 3)
    def anim(t, u):
        an(t); m.olhar(-.7, -.2, abre=.45 - .2 * sin(t * 1.3) ** 2); m.falar(.045, .02 + .025 * abs(sin(t * 7))); m.cab.rotation_euler = (.06, .12 * sin(t * 2.4), -.15)
        g.olhar(.8, .3, susto=.2); g.falar(0, 0, True); g.cab.rotation_euler.z = .35; bracos(g, -.8, -1.3)
        for i, o in enumerate(N): q = (i / 4 + t * .3) % 1; o.location = (.45 - .9 * q, -.3, 1.8 + .75 * q + .1 * sin(t * 4 + i)); o.scale = (.55 * suave(0, .2, q) * (1 - suave(.8, 1, q)) + .001,) * 3
        k.solta((.1, mix(-4.9, -4.4, u), 1.75), (-.05, .1, 1.25), t)
    return anim


def janela(D):
    an = quarto(); b = Boi((.55, 1.75, 0), 0, .95); g = menina_na_cama(); luz("AREA", (-.6, .2, 2.6), 24, (.7, .75, 1), .8, (.55, 1.2, 1.7)); k = Camera(34, b.cab, 3)
    def anim(t, u):
        an(t); q = suave(0, .5, u); b.raiz.location = (.55 + 1.3 * (1 - q), 1.85 - .55 * suave(.35, .8, u), 0); b.cab.rotation_euler = (.04, -.2 * (1 - q), 0); b.cara(t, .03, 1, .5 * q, -.6, -.4)
        g.olhar(.9, .5, susto=.6); g.falar(.04, .03); g.cab.rotation_euler = (-.1, 0, .7 * suave(.3, .6, u)); bracos(g, -.8, -1.3)
        k.solta((-.2, mix(-4.6, -4.1, u), 1.6), (0, .7, 1.45), t)
    return anim


def mugido(D):
    an = quarto(); b = Boi((.45, 1.15, 0), 0, 1); luz("AREA", (-.8, -.8, 1), 34, (1, .5, .2), .7, (.45, .8, 1.7)); k = Camera(46, b.cab, 2.4); av = particulas("poeira", 90, (-.4, 1.3, -.6, .8, .9, 2.2), 3)
    def anim(t, u):
        a = suave(.15, .4, u); an(t); av(t * 8); b.cara(t, .08 + .65 * a, 1 - .8 * a, 1); b.cab.rotation_euler = (-.14 * a, .07 * sin(t * 22) * a, .04 * sin(t * 17) * a)
        k.solta((.2, mix(-3.4, -2.7, suave(0, .6, u)), 1.4), (.45, .9, 1.52), t, .015 + .035 * a)
    return anim


def capim(D):
    an = quarto(); b = Boi((.55, 1.25, 0), .1, .95); g = menina_na_cama((-.35, .05, .15), .25); f = capinzinho(g); luz("AREA", (-.3, -2, 2), 26, (1, .7, .45), 1, (-.3, 0, 1.3)); k = Camera(40, g.cab, 2.8)
    def anim(t, u):
        an(t); q = suave(.45, .75, u); bracos(g, -1.0 - .45 * q, -.8 + .3 * q, .05); f.location = (0, -.38 - .1 * q, .28 + .2 * q); g.olhar(.3 * q, .2 * q); g.falar(0, 0, True); g.cab.rotation_euler = (-.05, .08 * sin(t * 2.5), .2 * q)
        b.cara(t, .1 * abs(sin(t * 5)) * q, 1, -.2, -.7, -.5); b.cab.rotation_euler = (.1, -.22 * q, 0)
        k.solta((-.2, mix(-4.0, -3.6, u), 1.5), (.05, .3, 1.28), t)
    return anim


def sono(D):
    an = quarto(); m = mamae((.25, -.1, 0), -.15); b = Boi((1.0, 1.6, 0), 0, .9); luz("AREA", (-.8, -2, 2.2), 26, (1, .65, .4), 1, (.3, 0, 1.5))
    z = mat("zzz", (.75, .85, 1), .5, emis=1.1); Z = [tubo(z, [(-.09, 0, .09), (.09, 0, .09), (.09, 0, .09), (-.09, 0, -.09), (-.09, 0, -.09), (.09, 0, -.09)], [.018] * 6, vazio(), 3) for _ in range(3)]
    k = Camera(40, m.cab, 2.8)
    def anim(t, u):
        an(t); q = suave(.0, .5, u); m.olhar(0, 0, abre=.5 * (1 - q)); m.falar(.035, .025 + .012 * sin(t * 4)); m.cab.rotation_euler = (.2 * q, .45 * q, -.1); m.corpo.rotation_euler = (.1 * q, .1 * q, 0); bracos(m, -.4, -.7)
        b.cara(t, 0, 1, -.3, -.8, -.3)
        for i, o in enumerate(Z): p = (i / 3 + t * .45) % 1; o.parent.location = (-.1 - .25 * p, -.45, 1.85 + .7 * p); o.parent.scale = (.3 + p,) * 3 if q > .3 else (.001,) * 3
        k.solta((-.1, mix(-4.0, -3.6, u), 1.65), (.3, 0, 1.45), t)
    return anim


def pede(D):
    an = quarto(); b = Boi((.35, .95, -.2), .12, .95); g = menina_na_cama((-.3, .12, .2), .75); luz("AREA", (-1, -2, 2.4), 36, (1, .65, .4), 1, (0, .3, 1.3)); k = Camera(46, g.cab, 2.6)
    def anim(t, u):
        an(t); q = suave(0, .3, u); p = suave(.55, .7, u); bracos(g, -1.45, -.3, -.15); g.olho(0, 1 - q + p); g.olho(1, 1 - q + p); g.olhar(-.2 * p, .4 * p, susto=.3 * p)
        g.falar(.045, .012 + .02 * abs(sin(t * 9)) * p) if p > .5 else g.falar(0, 0, True); g.cab.rotation_euler = (-.05, .18 * q * (1 - p), -.3 * p)
        b.cara(t, 0, 1 - .2 * q, -.4, -.7, -.2); b.cab.rotation_euler = (.14 * q, -.08, 0)
        k.solta((-.45, mix(-3.4, -2.9, u), 1.55), (.02, .2, 1.4), t)
    return anim


def voto_a(D):
    an = quarto(); b = Boi((.55, .75, -.05), -.15, .9); m = mamae((-.55, -.35, 0), .5); n = mat("notam", (1, .8, .25), .4, emis=1.3); N = [nota(n, 0, 0, 0) for i in range(5)]
    luz("AREA", (-.2, -2.4, 2.2), 30, (1, .65, .4), 1, (0, 0, 1.4)); k = Camera(34, b.cab, 3.5)
    def anim(t, u):
        an(t); w = suave(.62, .7, u); b.cara(t, .15 + .25 * abs(sin(t * 6)) * (1 - w), .15 + .85 * w, -.3, -.8 * w); b.cab.rotation_euler = (-.08 * (1 - w), .14 * sin(t * 3) * (1 - w), 0)
        m.olhar(.8 * w, .3 * w, abre=.05 + .95 * w, susto=w); m.falar(.05, .008 + .06 * w); m.cab.rotation_euler = (.2 * (1 - w), .35 * (1 - w), .45 * w); bracos(m, -.55 - .7 * w, -1.0)
        for i, o in enumerate(N): q = (i / 5 + t * .35) % 1; o.location = (.3 - .8 * q, -.1, 1.7 + .9 * q); o.scale = (.6 * suave(0, .2, q) * (1 - suave(.8, 1, q)) * (1 - w) + .001,) * 3
        k.solta((0, mix(-4.6, -4.1, u), 1.7), (0, .2, 1.42), t)
    return anim


def voto_b(D):
    pasto("noite", 17); pa = mat("casaf", (.2, .17, .24), .9, bump=.3, escala=6); te = mat("telha", (.22, .06, .03), .8, bump=.6, escala=12)
    for x0, x1, z0, z1 in ((-3.2, -2.0, 0, 3), (-.6, 0, 0, 3), (-2.0, -.6, 0, 1.0), (-2.0, -.6, 2.4, 3)): bloco(pa, x0, x1, 2.0, 2.2, z0, z1)
    bloco(te, -3.4, .25, 1.8, 2.4, 3.0, 3.3); bloco(mat("jan", (1, .55, .18), .8, emis=.7), -2.0, -.6, 2.8, 2.84, .6, 2.8)
    g = menina((-1.3, 2.55, .55), 0, 1.0); g.olho(0, 1); g.olho(1, 1); facho((-1.3, 1.98, 1.8), (-.6, -.4, 0), .5, 1.2, (1, .65, .3), .14)
    b = Boi((.65, 0, 0), .15, .85); luz("AREA", (3, 1, 3.5), 220, LUA, 2, (0, 0, 1)); luz("AREA", (.3, -3.5, 2), 60, (.6, .7, 1), 2, (0, 0, 1.2)); luz("POINT", (-1.3, 1.7, 2.1), 30, (1, .55, .2), .2)
    an = particulas("polen", 40, (-2.5, 2.5, -2, 2, .2, 2.6)); k = Camera(32, b.cab, 4)
    def anim(t, u):
        an(t); b.raiz.location = (.55 + .25 * u, -.2 - .35 * u, .025 * abs(sin(t * 7))); b.trote(t * 7, .25); b.cara(t, 0, 1, -.4, -.9 * suave(.3, .5, u), .3 * suave(.3, .5, u)); b.cab.rotation_euler = (.1, 0, -.15 * suave(.3, .5, u))
        bracos(g, -.9, -1.2); g.bracos[0].rotation_euler = (-2.5, .5 + .3 * sin(t * 9), 0); g.falar(.05, .015 + .03 * abs(sin(t * 8))); g.olhar(.5, -.2)
        k.solta((.1, mix(-6.0, -6.5, u), 1.6), (-.3, .6, 1.4), t)
    return anim


def comenta(D):
    an = quarto(); b = Boi((.3, .7, 0), 0, 1); g = menina_na_cama((-.6, .15, .1), .2); m = mamae((1.05, -.1, 0), -.6); luz("AREA", (-.4, -2.4, 2.2), 40, (1, .7, .5), 1.2, (0, 0, 1.4)); k = Camera(33, b.cab, 3.5)
    def anim(t, u):
        an(t); x = sin(t * 3); b.cara(t, .03, 1, -.3, .9 * x, 0); b.cab.rotation_euler = (0, .12 * x, 0); g.olhar(.6, .4); g.falar(0, 0, True); g.cab.rotation_euler.z = .25; bracos(g, -.8, -1.3)
        m.olhar(0, 0, abre=.05); m.falar(.035, .02); m.cab.rotation_euler = (.2, .4, -.1)
        k.solta((0, mix(-4.5, -5.0, u), 1.8), (.05, .3, 1.38), t)
    return anim


CENAS = dict(nasceu=nasceu, cantiga=cantiga, regra=regra, susto=susto, mae=mae, janela=janela, mugido=mugido, capim=capim, sono=sono, pede=pede, voto_a=voto_a, voto_b=voto_b, comenta=comenta)
