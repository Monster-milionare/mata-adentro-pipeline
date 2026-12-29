"""Voce nasceu como a Boiuna: 10 planos no rio."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    ini = lambda i: F[i]["ini"] - .05
    vb = [x[1] for x in F["voto"]["palavras"] if x[0].rstrip(":.,") == "B"][0] - .08
    c = [("nasceu", 0), ("cobra", ini("cobra")), ("navio", ini("navio")), ("regra", ini("regra")), ("canoa", ini("canoa")), ("pai", ini("pai")),
         ("febre", ini("febre")), ("porto", ini("porto")), ("voto", ini("voto")), ("votob", vb)]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas
def rio(nev=((.012, .03, .055), .022), hora="noite", forca=1, onda=.2):
    NEVOA.update(cor=nev[0], k=nev[1]); ceu(hora, forca)
    corre = agua((0, 20, 0), (90, 90), onda=onda); R = random.Random(5)
    m = mat("margem", (.008, .03, .02), 1, bump=1, escala=2, cor2=(.02, .06, .035))
    for i in range(46):
        k = (-1, 1)[i % 2]; bola(m, (k * R.uniform(9, 17), R.uniform(2, 36), R.uniform(0, .8)), (R.uniform(1.2, 2.6), 2, R.uniform(1, 2.8)), seg=18)
    return corre


class Boiuna:
    def __init__(s, n=30, r=.36):
        s.n = n; m = mat("boiuna", (.012, .022, .03), .28, bump=.8, escala=14, cor2=(.035, .06, .07), spec=.7)
        ventre = mat("ventre", (.12, .14, .12), .4, bump=.5, escala=20)
        s.corpo = tubo(m, [(0, i * .2, 0) for i in range(n)], [r * (1 - .7 * (i / n) ** 2) for i in range(n)], res=10)
        C = s.cab = vazio()
        bola(m, (0, 0, .05), (.52, .56, .38), pai=C, seg=48); bola(m, (0, -.45, -.04), (.38, .42, .23), pai=C, seg=48)
        s.mand = vazio((0, .05, -.17), C); bola(ventre, (0, -.45, -.05), (.33, .42, .09), pai=s.mand)
        pre = mat("preto", (.004,) * 3, .1); br = mat("brilho", (1, 1, 1), .1, emis=1.5); iri = mat("irisbo", (1, .72, .08), .2, emis=1.1); s.olhos = []
        for k in (-1, 1):
            o = vazio((k * .3, -.34, .19), C); o.rotation_euler = (0, 0, k * .4); s.olhos.append(o)
            bola(iri, (0, 0, 0), (.15, .11, .16), pai=o); bola(pre, (0, -.095, 0), (.03, .024, .115), pai=o); bola(br, (-.045, -.11, .055), .022, pai=o, seg=12)
            tubo(m, [(k * .13, -.4, .35), (k * .3, -.42, .42), (k * .48, -.3, .34)], [.04, .075, .04], C)
            bola(pre, (k * .11, -.85, .05), (.035, .022, .025), pai=C, seg=12)

    def por(s, t, cab, frente=(0, -1, 0), boca=.08, abre=1):
        c = Vector(cab); s.cab.location = c; s.cab.rotation_euler = Vector(frente).normalized().to_track_quat("-Y", "Z").to_euler()
        for i, p in enumerate(s.corpo.data.splines[0].points):
            q = i * .24; k = suave(0, 1.6, q)
            p.co = (c.x + 1.25 * k * sin(q * 1.15 - t * 1.6), c.y + .15 + q * .72, c.z - (c.z + .02) * suave(0, 2.2, q) + .22 * k * sin(q * 2 - t * 2), 1)
        s.mand.rotation_euler.x = boca
        for o in s.olhos: o.scale = (1, 1, max(.05, abre))


def navio(loc=(0, 0, 0), giro=0, esc=1):
    e = vazio(loc); e.rotation_euler = (0, 0, giro); e.scale = (esc,) * 3
    casco = mat("casco", (.02, .025, .035), .4); branco = mat("navbr", (.55, .55, .52), .6); verm = mat("navver", (.3, .03, .02), .5)
    jan = mat("janela", (1, .66, .22), .5, emis=1.4, nevoa=False)
    caixa(casco, (0, 0, .45), (6.4, 1.8, .9), pai=e); bola(casco, (-3.1, 0, .45), (1.1, .85, .47), pai=e); caixa(verm, (0, 0, .1), (6.5, 1.86, .2), pai=e)
    for z, w in ((1.3, 5.2), (2.1, 3.8)):
        caixa(branco, (.2, 0, z), (w, 1.4, .72), pai=e); caixa(branco, (.2, 0, z + .4), (w + .3, 1.7, .08), pai=e)
        n = int(w / .55)
        for i in range(n): caixa(jan, (.2 - w / 2 + .45 + i * (w - .9) / (n - 1), -.71, z), (.26, .04, .36), pai=e)
    for x in (-.5, .9): disco(verm, (x, 0, 3.0), (.22, .22, 1.0), pai=e); disco(casco, (x, 0, 3.55), (.25, .25, .16), pai=e)
    for i in range(13): bola(jan, (-3 + i * .5, -.92, 1.0 - .02 * (i % 2)), .045, pai=e, seg=8)
    luz("AREA", (0, -2.2, 1.6), 90, QUENTE, 3, (0, 0, 1), pai=e)
    return e


def canoa(x=0, y=0, doente=True):
    e = vazio((x, y, 0)); m = mat("canoa", (.13, .06, .025), .6, bump=.8, escala=8, cor2=(.24, .12, .05), estica=(.4, 3, 3))
    bola(m, (0, 0, .1), (1.75, .52, .27), pai=e)
    for k in (-1, 1): tubo(m, [(-1.95, 0, .55), (-1.2, k * .44, .37), (0, k * .54, .34), (1.2, k * .44, .37), (1.95, 0, .55)], [.04, .06, .065, .06, .04], e)
    h = homem((-.75, 0, -.3), .12); h.raiz.parent = e
    f = menino((.72, -.05, -.2), -.15, 1.0); f.raiz.parent = e
    cobertor = mat("cobertor", (.1, .22, .3), .95, bump=.6, escala=20)
    bola(cobertor, (0, -.02, .1), (.3, .23, .24), pai=f.corpo)
    if doente:
        for k in (-1, 1): bola(mat("febre", (.55, .08, .05), .6, emis=.25), (k * .23, -.285, -.075), (.06, .02, .038), pai=f.cab, seg=16)
    return e, h, f


def febril(f, t):
    f.olhar(0, -.5, abre=.22, susto=0); f.falar(.035, .014 + .006 * sin(t * 6)); f.cab.rotation_euler = (.14 + .02 * sin(t * 5), .16, .008 * sin(t * 30))
    for i, q in enumerate((-1, 1)): f.bracos[i].rotation_euler = (-.6, -q * .15, 0); f.cotov[i].rotation_euler = (-1.7, 0, -q * .7)


def balanca(e, t, a=1, f=0):
    e.location.z = .04 * a * sin(t * 2.1 + f); e.rotation_euler = (.03 * a * sin(t * 1.7 + f), .035 * a * sin(t * 2.4 + f), e.rotation_euler.z)


# ------------------------------------------------------------ planos
def nasceu(D):
    corre = rio(); c = Boiuna(); ceu_lua((-3.5, 30, 10), 1.6)
    luz("AREA", (2.5, 2.5, 3.5), 260, LUA, 1.8, (0, 0, 1.4)); luz("AREA", (-2, -2.6, 1.8), 45, (.3, .8, .75), 1.5, (0, 0, 1.4)); luz("AREA", (1.2, -2.8, .7), 28, QUENTE, 1, (0, 0, 1.4))
    k = Camera(36, c.cab, 2.2); ch = particulas("chuva", 90)
    def anim(t, u):
        corre(t); ch(t); s = suave(0, .55, t); z = mix(1.05, 1.55, s)
        c.por(t, (.04 * sin(t * 1.6), 0, z), (.08 * sin(t * 1.3), -1, -.05), boca=.05 + .28 * suave(.3, .7, t) - .2 * suave(1, 1.4, t), abre=suave(.05, .35, t))
        k.solta((.1, mix(-4.0, -3.4, u), 1.3), (0, 0, 1.45), t)
    return anim


def cobra(D):
    corre = rio(); c = Boiuna(44, .5); ceu_lua((3, 30, 9), 2.2)
    luz("AREA", (3, 7, 6), 900, LUA, 3, (0, 2, 0)); luz("AREA", (-3, -3, 3), 110, (.3, .7, .8), 2, (0, 1, .5))
    k = Camera(26, None)
    def anim(t, u):
        corre(t); c.por(t, (mix(.9, -.5, u), 1.2, 1.5 + .1 * sin(t * 2)), (-.6, -1, -.15), boca=.06)
        k.solta((mix(-.3, .3, u), mix(-4.6, -6.2, u), mix(1.2, 3.2, u)), (0, 2.5, .7), t)
    return anim


def navio_(D):
    corre = rio(); c = Boiuna(); n = navio((0, 7, -3.5), .06); ceu_lua((-4, 30, 11), 1.4)
    luz("AREA", (3, 3, 5), 300, LUA, 2, (0, 3, 1))
    fl = luz("POINT", (0, 3, 1.4), 0, (.7, .85, 1), .6); k = Camera(27, None)
    def anim(t, u):
        corre(t); q = suave(.1, .42, u); c.por(t, (0, 3.4, mix(2.0, -1.2, q)), (.2, -1, -.1 - .5 * q), boca=.2 * (1 - q))
        for o in (c.corpo, *c.cab.children_recursive): o.hide_render = q > .9
        n.location.z = mix(-3.5, 0, suave(.2, .55, u)); fl.data.energy = 250 * math.exp(-((u - .4) / .1) ** 2)
        k.solta((.3, mix(-5.4, -6.4, u), 1.6), (0, 4, 1.5), t, .02)
    return anim


def regra(D):
    NEVOA.update(cor=(.04, .06, .09), k=.04); ceu("noite", .8); piso_molhado((0, 0, 0), (7, 16), (.09, .05, .025), .16, "conves")
    par = mat("navbr", (.45, .45, .42), .7); mad = mat("madeira", (.12, .055, .025), .5); jan = mat("janela", (1, .66, .22), .5, emis=.9, nevoa=False)
    caixa(par, (-2.3, 3, 1.5), (.3, 12, 3)); caixa(par, (-.4, 3, 3.2), (4, 12, .12))
    for i in range(6):
        y = -.6 + i * 1.6; caixa(jan, (-2.13, y, 1.6), (.04, .75, .9)); caixa(mad, (-2.1, y, 1.6), (.04, .06, .95))
        tubo(mad, [(1.5, y, 0), (1.5, y, 1.05)], [.05, .05]); bola(jan, (1.5, y, 2.9), .08, seg=12)
    tubo(mad, [(1.5, -2, 1.05), (1.5, 9, 1.05)], [.06, .06])
    cad = vazio((-.5, 1.6, 0))
    for p, e in (((0, 0, .5), (.7, .6, .08)), ((0, .28, .95), (.7, .08, .7))): caixa(mad, p, e, pai=cad)
    for x in (-.28, .28):
        for y in (-.23, .23): tubo(mad, [(x, y, 0), (x, y, .5)], [.035, .035], cad)
        tubo(mad, [(x * 1.2, -.45, .09), (x * 1.2, 0, .02), (x * 1.2, .45, .09)], [.03] * 3, cad)
    luz("AREA", (-1.6, 0, 2.8), 60, QUENTE, 1.2, (0, 1, 0)); luz("AREA", (-1.4, 5, 2.8), 90, QUENTE, 1.2, (0, 5, 0)); luz("AREA", (3, 6, 4), 220, LUA, 2, (0, 3, 0))
    facho((-2.1, 2.6, 1.8), (.8, 1.8, 0), .2, .8, (1, .7, .35), .25); po = particulas("poeira", 60); k = Camera(28, None)
    def anim(t, u):
        po(t); cad.rotation_euler.x = .13 * sin(t * 3)
        k.solta((.35, mix(-4.2, -2.6, u), 1.5), (-.4, 2.5, 1.1), t, .02)
    return anim


def tempestade():
    corre = rio(((.02, .035, .055), .045), forca=.8, onda=.45); ch = particulas("chuva", 240, (-3, 3, -3, 4, 0, 4))
    def tudo(t): corre(t); ch(t)
    return tudo


def canoa_(D):
    tempo = tempestade(); e, h, f = canoa(0, 0); n = navio((3.2, 13, 0), -.15)
    luz("AREA", (2, 6, 3.5), 380, QUENTE, 2, (0, 0, .8)); luz("AREA", (-3, -3, 3), 100, LUA, 2, (0, 0, .8)); k = Camera(29, None)
    fa = facho((2.4, 11, 3), (-.3, 0, .2), .15, 1.3, (1, .75, .4), .3)
    def anim(t, u):
        tempo(t); balanca(e, t, 2); e.location.x = mix(-1.0, .15, suave(0, 1, u)); febril(f, t); h.olhar(.5, .2, susto=.4)
        h.bracos[1].rotation_euler = (-1.0 + .45 * sin(t * 4), -.2, 0); h.cotov[1].rotation_euler.x = -.6; h.falar(.05, .02)
        k.solta((-.9, mix(-6.2, -5.4, u), 2.1), (.3, 1.5, 1.0), t, .035)
    return anim


def pai(D):
    tempo = tempestade(); e, h, f = canoa(0, 0)
    fr = luz("AREA", (.8, -2.6, 2.4), 80, (1, .68, .3), 1.4, (-.7, 0, 1.6)); luz("AREA", (-2.5, 2.5, 3.5), 220, LUA, 1.6, (-.7, 0, 1.5)); k = Camera(42, h.cab, 2.4)
    def anim(t, u):
        tempo(t); balanca(e, t, .8); febril(f, t); fr.data.energy = 65 + 45 * suave(.3, .7, u)
        h.bracos[0].rotation_euler = (-.2, 2.45 + .4 * sin(t * 9), 0); h.cotov[0].rotation_euler = (0, .35 * sin(t * 9 - 1), 0)
        h.olhar(.1, .15, abre=1, susto=.45); h.falar(.07, .03, u > .28); h.cab.rotation_euler = (-.08, .06 * sin(t * 4.5), 0)
        k.solta((.3, mix(-3.9, -3.3, u), 1.75), (-.78, 0, 1.55), t, .02)
    return anim


def febre(D):
    tempo = tempestade(); e, h, f = canoa(0, 0)
    luz("AREA", (-1, -2.4, 2), 48, (1, .62, .3), 1.2, (.7, 0, 1.0)); luz("AREA", (2.6, 2.4, 3), 200, LUA, 1.6, (.7, 0, 1)); luz("AREA", (2.4, -2, 1.4), 18, LUA, 1.4, (.7, 0, 1)); k = Camera(48, f.cab, 2)
    def anim(t, u):
        tempo(t); balanca(e, t, .6); febril(f, t); h.olhar(.6, -.6, raiva=-.6); h.falar(.045, .012)
        k.solta((mix(.3, .85, suave(.1, .7, u)), mix(-4.2, -2.9, suave(0, .7, u)), 1.35), (mix(.1, .72, suave(.1, .6, u)), 0, 1.0), t)
    return anim


def porto(D):
    NEVOA.update(cor=(.2, .09, .07), k=.018); ceu("tarde", .9); corre = agua((0, 0, 0), (90, 90), onda=.16)
    mad = mat("madeira", (.12, .055, .025), .5); R = random.Random(9); tel = mat("telha", (.35, .07, .03), .8, bump=.6, escala=12)
    jan = mat("janela", (1, .66, .22), .5, emis=1.3, nevoa=False); cores = [mat(f"casa{i}", c, .8) for i, c in enumerate(((.55, .35, .12), (.1, .3, .4), (.45, .12, .1), (.5, .48, .38)))]
    caixa(mad, (0, 6.6, .15), (14, 2.6, .3))
    for i in range(15): tubo(mad, [(-7 + i, 5.3, -.3), (-7 + i, 5.3, .65)], [.09, .09])
    for i in range(7):
        x = -6 + i * 2 + R.uniform(-.3, .3); h = R.uniform(1.6, 2.8); caixa(cores[i % 4], (x, 9, h / 2), (1.7, 1.4, h))
        for k in (-1, 1): caixa(tel, (x + k * .46, 9, h + .3), (1.15, 1.6, .14), (0, k * .55, 0))
        for dx in (-.4, .4): caixa(jan, (x + dx, 8.27, h * .62), (.36, .04, .44))
    povo = []
    for i in range(7):
        g = Gente((-3 + i + R.uniform(-.2, .2), 6 + R.uniform(-.3, .5), .3), R.uniform(-.2, .2), R.uniform(.9, 1.2), roupa=(R.uniform(.05, .7), R.uniform(.05, .4), R.uniform(.05, .5)), cabeca=.8, nome=f"p{i}")
        g.cachos(semente=i) if i % 2 else g.orelhas(); povo.append(g)
    e, h, f = canoa(-.4, .2)
    luz("AREA", (-4, -4, 4), 260, (1, .6, .35), 3, (0, 2, 1)); luz("AREA", (0, 4, 3), 130, QUENTE, 3, (0, 7, 1)); k = Camera(28, None)
    def anim(t, u):
        corre(t); balanca(e, t, .7); febril(f, t); h.olhar(.3, .1); h.falar(.045, .012)
        for i, g in enumerate(povo): g.olhar(0, -.2, susto=.6 * suave(.4, .7, u)); g.falar(.04, .008 + .03 * suave(.45, .7, u))
        k.solta((.5, mix(-4.6, -6, u), mix(1.7, 2.7, u)), (0, mix(2, 4.5, suave(.2, .7, u)), 1.0), t)
    return anim


def voto(D):
    corre = rio(((.02, .045, .07), .025)); e, h, f = canoa(-.2, 0); c = Boiuna(36, .42); ceu_lua((-3, 30, 10), 1.6)
    luz("AREA", (-2.4, -3, 2.6), 90, (1, .65, .35), 1.6, (0, 0, 1)); luz("AREA", (3, 3, 5), 420, LUA, 2.4, (0, 1, 1)); luz("AREA", (2.5, -1.5, 1.2), 40, (.3, .8, .75), 1.2, (1, 1.5, 2))
    k = Camera(29, None); va = particulas("polen", 30)
    def anim(t, u):
        corre(t); va(t); balanca(e, t, .6); febril(f, t); h.olhar(.6, .7, susto=.3); h.falar(.05, .018)
        h.cab.rotation_euler = (-.22, 0, .25); c.por(t, (.75, 1.3, 2.55 + .08 * sin(t * 1.5)), (-.35, -1, -.38), boca=.04, abre=1 - .9 * math.exp(-((u - .6) / .04) ** 2))
        k.solta((0, mix(-6.4, -5.8, u), 1.6), (0, .4, 1.55), t)
    return anim


def votob(D):
    tempo = rio(((.008, .018, .035), .05), forca=.55); e, h, f = canoa(0, 0); c = Boiuna(); ch = particulas("chuva", 120)
    luz("AREA", (-2, -2.6, 2.4), 62, LUA, 1.4, (0, 0, 1)); luz("AREA", (2, 4, 4), 240, LUA, 2, (0, 0, 1)); k = Camera(31, None)
    br = bola(mat("janela", (1, .66, .22), .5, emis=1.3, nevoa=False), (0, 3, .2), .001)
    def anim(t, u):
        tempo(t); ch(t); balanca(e, t, 1.1); febril(f, t); q = suave(.3, .8, u)
        c.por(t, (.05, 1.8, mix(2.5, -1.0, q)), (-.2, -1, -.2 - .6 * q), abre=1 - .8 * q)
        br.scale = (.09 * (1 - suave(.5, .75, u)) + .0001,) * 3
        h.olhar(.3, -.2 * q, raiva=-.8); h.falar(.045, .012); h.cab.rotation_euler = (.14 * q, 0, .2 * (1 - q))
        k.solta((.1, mix(-5.2, -6.2, u), 1.7), (0, .5, 1.05), t)
    return anim


def sem_espelho(fn):
    """Luz de estudio nao aparece refletida na agua."""
    def cena(D):
        anim = fn(D)
        for o in bpy.context.scene.objects:
            if o.type == "LIGHT" and o.data.type == "AREA": o.visible_glossy = False
        return anim
    return cena


CENAS = {n: sem_espelho(f) for n, f in dict(nasceu=nasceu, cobra=cobra, navio=navio_, regra=regra, canoa=canoa_, pai=pai, febre=febre, porto=porto, voto=voto, votob=votob).items()}
