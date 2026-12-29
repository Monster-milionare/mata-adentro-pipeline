"""Voce nasceu como o Cobra Norato: 12 planos (rio, beira, festa, fogueira)."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    ini = lambda i: F[i]["ini"] - .05
    def w(i, pal): return [x[1] for x in F[i]["palavras"] if x[0].rstrip(":.,").lower().startswith(pal)][0] - .06
    vb = [x[1] for x in F["voto"]["palavras"] if x[0].rstrip(":.,") == "B"][0] - .08
    c = [("nasceu", 0), ("cobra", ini("cobra")), ("pele", ini("moco")), ("rapaz", w("moco", "vira")), ("festa", ini("festa")), ("galo", w("festa", "mas")),
         ("pinga", ini("moca")), ("segue", ini("segue")), ("lenha", ini("virada")), ("fogo", ini("fogo")), ("voto_a", ini("voto")), ("voto_b", vb)]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas
def beira(hora="noite", nev=((.014, .032, .058), .022), forca=1, praia=True):
    NEVOA.update(cor=nev[0], k=nev[1]); ceu(hora, forca)
    corre = agua((0, 20, .0), (90, 90) if not praia else (90, 36), onda=.16); R = random.Random(5)
    if praia:
        a = mat("areia", (.2, .14, .075), .9, bump=.9, escala=9, cor2=(.3, .22, .12))
        bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -9, .012)); o = bpy.context.object; o.scale = (50, 22.4, 1); o.data.materials.append(a)
        for i in range(70):
            x, y = R.uniform(-5, 5), R.uniform(-1, 2.1)
            if abs(x) > 1.7: folha(mat("junco", (.04, .11, .03), .7, cor2=(.1, .2, .05), luz_dentro=.35), (x, y, 0), (.2, .3, R.uniform(.8, 1.6)), (R.uniform(.7, 1.15), 0, R.uniform(0, 6.3)))
    m = mat("mato", (.008, .035, .018), 1, bump=1, escala=2, cor2=(.025, .075, .035))
    for i in range(50):
        k = (-1, 1)[i % 2]; bola(m, (k * R.uniform(8, 17), R.uniform(3, 34), R.uniform(0, .9)), (R.uniform(1.2, 2.6), 2, R.uniform(1, 2.8)), seg=18)
    return corre


class Serpente:
    def __init__(s, n=34, r=.3):
        s.n = n; m = mat("norato", (.025, .13, .055), .3, bump=.8, escala=15, cor2=(.11, .27, .07), spec=.6)
        v = mat("noratov", (.55, .42, .13), .45, bump=.5, escala=20)
        s.corpo = tubo(m, [(0, i * .2, 0) for i in range(n)], [r * (1 - .7 * (i / n) ** 2) for i in range(n)], res=10)
        C = s.cab = vazio()
        bola(m, (0, 0, .04), (.4, .45, .31), pai=C, seg=48); bola(m, (0, -.37, -.03), (.3, .34, .19), pai=C, seg=48)
        s.mand = vazio((0, .05, -.13), C); bola(v, (0, -.37, -.05), (.26, .34, .075), pai=s.mand)
        pre = mat("preto", (.004,) * 3, .1); br = mat("brilho", (1, 1, 1), .1, emis=1.5); iri = mat("irisn", (.08, .8, .55), .2, emis=.8); s.olhos = []
        for k in (-1, 1):
            o = vazio((k * .23, -.28, .17), C); o.rotation_euler = (0, 0, k * .4); s.olhos.append(o)
            bola(iri, (0, 0, 0), (.125, .095, .135), pai=o); bola(pre, (0, -.082, 0), (.032, .022, .095), pai=o); bola(br, (-.038, -.095, .046), .018, pai=o, seg=12)
            bola(pre, (k * .09, -.69, .03), (.026, .018, .018), pai=C, seg=12)

    def por(s, t, cab, frente=(0, -1, 0), boca=.06, abre=1):
        c = Vector(cab); s.cab.location = c; s.cab.rotation_euler = Vector(frente).normalized().to_track_quat("-Y", "Z").to_euler()
        for i, p in enumerate(s.corpo.data.splines[0].points):
            q = i * .24; k = suave(0, 1.6, q)
            p.co = (c.x + 1.0 * k * sin(q * 1.25 - t * 1.8), c.y + .12 + q * .7, c.z - (c.z + .02) * suave(0, 2.0, q) + .18 * k * sin(q * 2.1 - t * 2), 1)
        s.mand.rotation_euler.x = boca
        for o in s.olhos: o.scale = (1, 1, max(.05, abre))


def norato(loc, giro=0, esc=1.22, chapeu=True):
    g = Gente(loc, giro, esc, pele=(.42, .22, .11), roupa=(.72, .72, .66), calca=(.6, .6, .55), cabeca=.82, iris=(.02, .32, .2), brilho=.2, nome="nor", sobr=(.01, .008, .006))
    g.orelhas(); C = g.cab; cab = mat("norcab", (.012, .01, .012), .5)
    bola(cab, (0, .07, .09), (.39, .34, .33), pai=C, seg=40)
    verde = mat("lenco", (.02, .3, .14), .6)
    tubo(verde, [(-.1, -.1, .46), (0, -.17, .4), (.1, -.1, .46)], [.02, .045, .02], g.corpo)
    if chapeu:
        pa = mat("palha", (.75, .6, .3), .9, bump=.5, escala=26)
        disco(pa, (0, .02, .25), (.5, .47, .028), (-.14, 0, 0), C); bola(pa, (0, .05, .3), (.31, .29, .22), pai=C); disco(verde, (0, .045, .3), (.315, .295, .055), (-.14, 0, 0), C)
    return g


def moca(loc, giro=0, esc=1.22):
    g = menina(loc, giro, esc); g.olho(0, 1); g.olho(1, 1); return g


def pele(x=0, y=0):
    m = mat("pelecobra", (.3, .55, .32), .35, emis=.12, bump=.9, escala=22, cor2=(.62, .72, .4), luz_dentro=.35)
    e = vazio((x, y, .075)); e.scale = (1, 1, .42)
    pts = [(-1.25 + i * .16, .28 * sin(i * .75), 0) for i in range(17)]
    tubo(m, pts, [.17 * (1 - .75 * (i / 16) ** 2) for i in range(17)], e, 8)
    bola(m, (-1.38, -.02, .01), (.27, .21, .13), pai=e)
    for k in (-1, 1): bola(mat("preto", (.004,) * 3, .1), (-1.43, -.02 + k * .11, .12), (.05, .045, .03), pai=e, seg=12)
    return e


def bracos(g, x=0, z=0, cot=0):
    for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (x, -q * .18 + q * z, 0); g.cotov[i].rotation_euler = (cot, 0, 0)


def lenha_(x, y, z, rz, L=.8):
    m = mat("lenha", (.1, .045, .018), .9, bump=1, escala=12, cor2=(.24, .13, .05))
    return tubo(m, [(x - cos(rz) * L / 2, y - sin(rz) * L / 2, z), (x + cos(rz) * L / 2, y + sin(rz) * L / 2, z + .03)], [.06, .05], res=4)


def fogueira(x, y, en=110):
    for i in range(5): lenha_(x, y, .08 + .02 * i, i * 1.25)
    R = random.Random(3)
    return Labareda([(x + R.uniform(-.25, .25), y + R.uniform(-.2, .2), R.uniform(.35, .65)) for _ in range(6)], en=en)


def bandeirinhas():
    cores = [mat(f"band{i}", c, .7, emis=.25, luz_dentro=.35) for i, c in enumerate(((.8, .05, .04), (.9, .6, .02), (.04, .25, .7), (.05, .5, .15)))]
    lamp = mat("lampada", (1, .7, .25), .5, emis=1.4, nevoa=False); L = []
    for j, (y, z) in enumerate(((1.8, 3.0), (3.4, 3.4), (5, 3.8))):
        P = [(-4 + i * .4, y, z - .45 * sin(pi * i / 20)) for i in range(21)]
        tubo(mat("corda", (.06, .04, .02), .8), P[::4], [.01] * 6, res=2)
        for i, p in enumerate(P[:-1]):
            if i % 4 == 2: bola(lamp, (p[0], p[1], p[2] - .09), .065, seg=10)
            else: L.append(folha(cores[(i + j) % 4], (p[0] + .2, p[1], p[2]), (.8, .3, .2), (-pi / 2, 0, 0)))
    def anda(t):
        for i, o in enumerate(L): o.rotation_euler.y = .25 * sin(t * 4 + i)
    return anda


# ------------------------------------------------------------ planos
def nasceu(D):
    corre = beira(praia=False); c = Serpente(); ceu_lua((-3.2, 30, 10), 1.6)
    luz("AREA", (2.5, 2.5, 3.5), 300, LUA, 1.8, (0, 0, 1.4)); luz("AREA", (-2, -2.6, 1.8), 55, (.35, .85, .6), 1.5, (0, 0, 1.4)); luz("AREA", (1.2, -2.8, .8), 40, QUENTE, 1, (0, 0, 1.4))
    k = Camera(40, c.cab, 2.2); va = particulas("polen", 35)
    def anim(t, u):
        corre(t); va(t); s = suave(0, .5, t)
        c.por(t, (.04 * sin(t * 1.6), 0, mix(1.15, 1.5, s)), (.09 * sin(t * 1.4), -1, -.04), boca=.05 + .28 * suave(.3, .65, t) - .24 * suave(.9, 1.3, t), abre=suave(.05, .3, t))
        k.solta((.1, mix(-3.5, -2.9, u), 1.3), (0, 0, 1.43), t)
    return anim


def cobra(D):
    corre = beira("dia", ((.25, .42, .6), .01), .6, False); c = Serpente(44, .42)
    luz("AREA", (-3, -4, 4), 90, (1, .9, .75), 3, (0, 1, .5))
    k = Camera(27, None)
    def anim(t, u):
        corre(t); c.por(t, (mix(1.1, -.7, u), 1.0, 1.15 + .12 * sin(t * 3)), (-.85, -1, -.1), boca=.1 + .1 * sin(t * 3))
        k.solta((mix(-.5, .5, u), mix(-5.2, -6.4, u), mix(2.0, 3.2, u)), (0, 2.2, .5), t)
    return anim


def pele_(D):
    corre = beira(); p = pele(.15, -.2); ceu_lua((2.6, 30, 9), 1.8); va = particulas("polen", 40)
    luz("AREA", (2, 3, 3), 180, LUA, 2, (0, 0, 0)); luz("AREA", (-2, -2, 2.2), 50, (.4, .9, .7), 1.4, (0, 0, 0))
    facho((2.4, 2.5, 4.5), (-.2, -.2, 0), .15, 1.1, (.55, .7, 1), .22); k = Camera(36, None)
    def anim(t, u):
        corre(t); va(t); p.location.x = .15 - .5 * suave(0, .5, u)
        k.solta((mix(-.6, .2, u), mix(-6.0, -5.0, u), mix(3.4, 2.6, u)), (mix(-.4, -.15, u), 0, .15), t)
    return anim


def rapaz(D):
    corre = beira(); g = norato((0, .1, 0)); pele(.1, -.6); ceu_lua((-2.4, 30, 9), 2.0); va = particulas("polen", 50)
    luz("AREA", (2, 3, 3.5), 260, LUA, 1.8, (0, 0, 1.2)); luz("AREA", (-1.8, -2.8, 2.4), 70, (.9, .85, .7), 1.6, (0, 0, 1.4)); luz("AREA", (1.8, -1.5, .5), 25, (.3, .9, .65), 1, (0, 0, 1))
    k = Camera(34, g.cab, 2.6)
    def anim(t, u):
        corre(t); va(t); s = suave(0, .55, u)
        g.raiz.location.z = -.9 * (1 - s); g.corpo.rotation_euler.x = .5 * (1 - s); g.olhar(.2 * sin(t * 2), 0, abre=suave(.3, .6, u)); g.falar(.07, .02, True)
        bracos(g, -.3 * (1 - s), .35 * sin(pi * s), -.2)
        k.solta((.25, mix(-4.6, -3.9, u), 1.3), (0, 0, mix(.9, 1.15, s)), t)
    return anim


def festa(D):
    NEVOA.update(cor=(.07, .03, .06), k=.022); ceu("noite", .9); piso_molhado((0, 1, 0), (16, 14), (.16, .08, .04), .2, "terreiro")
    g = norato((-.6, 0, 0), .25); m = moca((.7, .35, 0), -.45); b = bandeirinhas(); povo = []
    for i, (x, y) in enumerate(((-2.4, 3), (-1, 4.2), (1.2, 4), (2.5, 2.8))):
        p = Gente((x, y, 0), 0, 1.1, roupa=((.6, .08, .05), (.05, .2, .55), (.6, .4, .03), (.05, .35, .15))[i], cabeca=.82, nome=f"p{i}"); p.cachos(semente=i) if i % 2 else p.orelhas(); povo.append(p)
    luz("AREA", (0, -3, 3), 130, (1, .75, .45), 2, (0, 0, 1)); luz("AREA", (0, 5, 4), 260, (1, .4, .25), 3, (0, 1, 1)); luz("AREA", (-3.5, 0, 2.5), 90, (.5, .4, 1), 1.5, (0, 1, 1))
    po = particulas("polen", 45); k = Camera(29, None)
    def anim(t, u):
        b(t); po(t); f = t * 6.5
        g.andar(f, .4, .2); g.raiz.location = (-.65 + .25 * sin(t * 2.4), 0, .09 * abs(sin(f))); g.raiz.rotation_euler.z = .25 + .5 * sin(t * 2.4)
        bracos(g, -.5, .9 + .35 * sin(f), -.9); g.olhar(.4, 0); g.falar(.07, .02, True)
        m.raiz.location = (.7 + .25 * sin(t * 2.4), .35, .09 * abs(sin(f + 1.5))); m.raiz.rotation_euler.z = -.45 + .5 * sin(t * 2.4 + 2); bracos(m, -.5, .7 + .3 * sin(f + 1), -1.1); m.falar(.06, .02, True)
        for i, p in enumerate(povo): p.andar(f + i * 2, .3, .5); p.falar(.06, .02, True)
        k.solta((mix(-.7, .5, u), mix(-5.8, -4.9, u), 1.9), (0, .8, 1.25), t)
    return anim


def galo(D):
    corre = beira("manha", ((.3, .18, .16), .012), .5); mad = mat("madeira", (.12, .055, .025), .6)
    for x in (-1.5, -.5, .5, 1.5): tubo(mad, [(x, 0, 0), (x, 0, 1.0)], [.07, .06])
    tubo(mad, [(-1.8, 0, .92), (1.8, 0, .92)], [.06, .06])
    br = mat("galobr", (.5, .12, .02), .6, bump=.6, escala=18); am = mat("galoam", (.95, .55, .03), .5); vm = mat("galovm", (.7, .02, .01), .5); pre = mat("preto", (.004,) * 3, .1)
    g = vazio((0, 0, .98)); bola(br, (.05, 0, .36), (.32, .24, .27), pai=g); tubo(br, [(-.1, 0, .45), (-.2, 0, .68), (-.22, 0, .8)], [.16, .11, .1], g)
    cab = vazio((-.23, 0, .85), g); bola(br, (0, 0, 0), (.13, .12, .13), pai=cab)
    for i in range(3): bola(vm, (-.06 + i * .07, 0, .14 - .01 * i), (.05, .025, .07), pai=cab, seg=14)
    bola(vm, (-.08, 0, -.11), (.03, .025, .06), pai=cab, seg=12); bico = gota(am, (-.11, 0, .02), (.045, .04, .15), (0, -pi / 2 - .1, 0), cab); baixo = gota(am, (-.1, 0, -.02), (.03, .03, .11), (0, -pi / 2 - .4, 0), cab)
    for k in (-1, 1): bola(pre, (-.06, k * .11, .03), .024, pai=cab, seg=12); tubo(am, [(k * .1, 0, .15), (k * .1, 0, -.04)], [.025, .022], g)
    for i in range(6): tubo(mat("cauda", (.02, .11, .08), .35), [(.28, 0, .42), (.5 + i * .03, (i - 2.5) * .04, .85 - i * .05), (.75 + i * .03, (i - 2.5) * .08, .55 - i * .08)], [.05, .045, .008], g)
    luz("AREA", (-2.5, -2.5, 2.5), 60, (1, .75, .5), 2, (0, 0, 1.4)); luz("AREA", (2, 2.5, 3), 120, (1, .6, .3), 1.6, (0, 0, 1.4))
    k = Camera(45, cab, 2.4)
    def anim(t, u):
        corre(t); s = suave(.15, .4, u); cab.rotation_euler.y = .55 * s + .04 * sin(t * 20) * s; baixo.rotation_euler.y = -pi / 2 - .4 - .5 * s; cab.location.z = .85 + .05 * s
        k.solta((-.3, mix(-3.9, -3.2, u), 1.55), (-.05, 0, 1.55), t)
    return anim


def pinga(D):
    NEVOA.update(cor=(.08, .035, .05), k=.035); ceu("noite", .9); g = norato((0, 0, 0)); b = bandeirinhas(); poca(.45, -.35, .012, .6); piso_molhado((0, 1, -.01), (14, 12), (.14, .07, .035), .3, "terreiro2")
    ag = mat("pingo", (.45, .75, 1), .05, emis=.7); gotas = [(bola(ag, (0, 0, 0), (.017, .017, .034), pai=g.cab, seg=10), a, i * .29) for i, a in enumerate((-2.6, -1.95, -1.2, -.5, -2.3, -.85))]
    luz("AREA", (-1.5, -2.5, 2.2), 55, (1, .7, .4), 1.4, (0, 0, 1.6)); luz("AREA", (2, 2, 3), 190, (.45, .6, 1), 1.4, (0, 0, 1.6)); luz("AREA", (0, 4, 3), 120, (1, .4, .25), 3, (0, 1, 1))
    k = Camera(52, g.cab, 2)
    def anim(t, u):
        b(t); g.olhar(mix(0, .8, suave(.45, .65, u)), .2, susto=.5 * suave(.5, .7, u)); g.falar(.055, .02, u < .5); g.cab.rotation_euler = (0, -.05, .06 * sin(t * 2))
        for o, a, f in gotas:
            q = (t * .85 + f) % 1; o.location = (.49 * cos(a), .02 + .46 * sin(a), .19 - .75 * q * q)
        k.solta((.2, mix(-3.7, -3.0, u), 1.7), (0, 0, 1.6), t)
    return anim


def segue(D):
    corre = beira(); p = pele(.9, -.1); m = moca((-1.6, 0, 0), 1.2); ceu_lua((3, 30, 9), 1.7); va = particulas("polen", 30)
    e, ar = lanterna(m.maos[1], (0, -.03, -.3), 24)
    luz("AREA", (2, 3, 3.5), 260, LUA, 1.8, (0, 0, .8)); luz("AREA", (-1, -3, 2.2), 45, (.55, .7, 1), 1.6, (0, 0, 1))
    k = Camera(32, None)
    def anim(t, u):
        corre(t); va(t); q = suave(0, .75, u); anda = 1 - suave(.6, .75, u)
        m.raiz.location.x = mix(-1.9, -.55, q); m.andar(t * 8, .5 * anda, .1 * anda); m.bracos[1].rotation_euler = (-.9, -.15, 0); m.cotov[1].rotation_euler.x = -.5
        m.raiz.rotation_euler.z = mix(1.2, .5, suave(.65, .9, u)); m.olhar(.3, -.5, susto=.6 * suave(.6, .8, u)); m.falar(.045, .01 + .03 * suave(.65, .8, u))
        k.solta((.3, mix(-5.2, -4.4, u), 1.8), (mix(-.4, .1, u), 0, .9), t)
    return anim


def lenha(D):
    corre = beira("tarde", ((.3, .12, .08), .018), .9); m = moca((0, .1, 0), 0); p = pele(.9, 1.0)
    T = [lenha_(0, -.34, .93 + .09 * i, .08 * (i - 1), .9) for i in range(3)]
    for i in range(4): lenha_(-1.0 + .12 * i, -.5 + .2 * i, .07, i * 1.1)
    luz("AREA", (-2.5, -3, 2.5), 110, (1, .7, .45), 2, (0, 0, 1)); luz("AREA", (2.5, 2.5, 3), 200, (1, .45, .2), 1.6, (0, 0, 1))
    k = Camera(38, m.cab, 2.6)
    def anim(t, u):
        corre(t); bracos(m, -.75, -.1, -1.1); q = suave(.45, .7, u)
        m.olhar(0, mix(-.6, 0, q), raiva=.7 * q); m.falar(.06, .02, u > .6); m.cab.rotation_euler = (.14 * (1 - q), 0, .06 * sin(t * 2))
        for i, o in enumerate(T): o.hide_render = u < .12 * i
        k.solta((.3, mix(-4.2, -3.2, u), 1.5), (0, 0, 1.25), t)
    return anim


def fogo(D):
    corre = beira(forca=.8); p = pele(.55, -.1); L = fogueira(-.55, .1, 120); m = moca((-1.55, .5, 0), .7); br = particulas("brasa", 70, (-1.4, .4, -.6, .8, .1, 2.8))
    luz("AREA", (2.5, 3, 3.5), 220, LUA, 1.8, (0, 0, .5)); luz("AREA", (1.5, -3, 2), 25, LUA, 1.5, (0, 0, .5))
    k = Camera(31, None)
    def anim(t, u):
        corre(t); br(t); L.arde(t, lambda x, y: .45 + .55 * suave(0, .5, u)); s = suave(.3, .8, u)
        p.location.x = mix(.9, .55, s); m.bracos[1].rotation_euler = (-.9 - .3 * s, -.2, 0); m.cotov[1].rotation_euler.x = -.3; m.olhar(.5, -.3); m.falar(.045, .01)
        k.solta((.2, mix(-5.0, -3.9, u), mix(1.9, 1.5, u)), (-.3, 0, .65), t)
    return anim


def voto_a(D):
    corre = beira(forca=.8); g = norato((.35, -.1, 0), -.25, chapeu=False); L = fogueira(-.75, .15, 100); br = particulas("brasa", 60, (-1.6, .2, -.5, .8, .1, 2.8)); ceu_lua((2.8, 30, 9), 1.6)
    luz("AREA", (2.5, 2.5, 3.5), 250, LUA, 1.8, (0, 0, 1.2)); luz("AREA", (.8, -2.8, 2), 28, (1, .6, .35), 1.4, (0, 0, 1.3))
    k = Camera(36, g.cab, 2.4)
    def anim(t, u):
        corre(t); br(t); L.arde(t); q = suave(.35, .65, u)
        g.olhar(mix(-.8, .7, q), mix(-.4, .1, q), raiva=-.7, susto=.25); g.falar(.045, .012); g.cab.rotation_euler = (.08, 0, mix(-.35, .3, q))
        k.solta((.1, mix(-4.6, -3.8, u), 1.55), (-.1, 0, 1.2), t)
    return anim


def voto_b(D):
    corre = beira(nev=((.02, .045, .075), .03)); c = Serpente(36, .34); m = moca((-.65, .2, 0), -.55); ceu_lua((-2.6, 30, 9), 2.0); va = particulas("polen", 45)
    luz("AREA", (-2, -3, 2.6), 75, (1, .7, .45), 1.6, (-.4, 0, 1.3)); luz("AREA", (3, 3, 5), 420, LUA, 2.4, (0, 1, 1)); luz("AREA", (2.5, -1.5, 1.2), 45, (.3, .85, .65), 1.2, (1, 2, 1.5))
    k = Camera(29, None)
    def anim(t, u):
        corre(t); va(t); q = suave(.45, .95, u)
        c.por(t, (mix(.85, 1.1, q), mix(2.6, 4.5, q), mix(1.9, .7, q) + .07 * sin(t * 1.6)), (-.45, -1, -.25), boca=.04, abre=1 - .5 * suave(.2, .5, u))
        m.olhar(.6, .2, raiva=-.8); m.falar(.045, .012); m.cab.rotation_euler = (-.05, .06 * sin(t), .12); bracos(m, -.25, 0, -.4)
        k.solta((0, mix(-5.4, -6.0, u), 1.9), (.1, .8, 1.2), t)
    return anim


def sem_espelho(fn):
    """Luz de estudio nao aparece refletida na agua."""
    def cena(D):
        anim = fn(D)
        for o in bpy.context.scene.objects:
            if o.type == "LIGHT" and o.data.type == "AREA": o.visible_glossy = False
        return anim
    return cena


CENAS = {n: sem_espelho(f) for n, f in dict(nasceu=nasceu, cobra=cobra, pele=pele_, rapaz=rapaz, festa=festa, galo=galo, pinga=pinga, segue=segue, lenha=lenha, fogo=fogo, voto_a=voto_a, voto_b=voto_b).items()}
