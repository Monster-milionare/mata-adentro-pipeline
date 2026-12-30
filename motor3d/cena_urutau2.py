"""Urutau parte 2: o menino volta com a escola. 12 planos."""
from pecas import *
from cena_urutau import Urutau, toco, agachado, bosque, luar, LIVRE, NOITE


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].startswith(pal)][n] - .06
    ini = lambda i: F[i]["ini"] - .05
    c = [("nasceu", 0), ("correu", ini("correu")), ("volta", ini("volta")), ("escola", w("volta", "Com")), ("fama", ini("fama")), ("parado", ini("parado")),
         ("riem", w("parado", "Começam")), ("menina", ini("menina")), ("pisca", w("menina", "pisca")), ("sabe", ini("sabe")), ("voto_a", ini("voto")), ("voto_b", w("voto", "B"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


def colega(i, loc, giro=0, esc=1):
    pano = ((.7, .08, .06), (.06, .42, .2), (.45, .12, .6), (.85, .35, .03))[i % 4]
    pele = ((.46, .23, .12), (.2, .09, .045), (.55, .32, .2), (.3, .14, .07))[i % 4]
    g = Gente(loc, giro, esc, pele=pele, roupa=pano, calca=(.05, .07, .16), nome=f"col{i}"); g.orelhas(); g.cachos(((.02, .012, .008), (.12, .05, .015))[i % 2], i + 3); return g


def rir(g, t, i):
    q = abs(sin(t * 11 + i * 1.7)); g.falar(.085, .025, True); g.olhar(0, 0, abre=.45); g.raiz.location.z = .07 * q; g.cab.rotation_euler = (-.22 * q, .09 * sin(t * 6 + i), 0)


def turma(t, L, olhar=0):
    for i, g in enumerate(L): g.olhar(olhar if g.raiz.location.x < 0 else -olhar, .5); g.falar(.05, .008 + .025 * abs(sin(t * 7 + i * 2))); g.cab.rotation_euler = (-.1, .06 * sin(t * 2 + i), 0)


def aponta(g, t, q=1):
    g.bracos[0].rotation_euler = (-.3 * q, .18 + 2.0 * q + .06 * sin(t * 9) * q, 0); g.cotov[0].rotation_euler.x = -.1


def base(semente, hora, nev, y=0):
    r = bosque(semente, hora, nev); toco(0, y); return r, Urutau((0, y, 1.15))


# ------------------------------------------------------------ planos
def nasceu(D):
    r, b = base(51, "manha", (.22, .2, .2)); luz("AREA", (-1.8, -2.6, 2.8), 55, (1, .8, .6), 1.6, (0, 0, 2.1)); an = particulas("polen", 40); k = Camera(58, b.cab, 2.2)
    def anim(t, u):
        a = suave(.1, .3, t); b.por(t, abre=a * (1 + .15 * suave(.3, .5, t)), bico=.5 * abs(sin(t * 9)) * suave(.3, .5, t), giro=.07 * sin(t * 2.4)); an(t)
        k.solta((.05, mix(-2.9, -2.4, u), 2.12), (0, 0, 2.1), t)
    return anim


def correu(D):
    mata(53, [(-3.5, 0, 3.5, 0, 1.2), (0, -6, 0, 1, 1.3)], nev=NOITE)
    g = menino((0, -.2, 0), pi / 2); m = Gente((-1.4, .5, 0), pi / 2 * .5, 1.3, pele=(.42, .2, .11), roupa=(.45, .08, .2), calca=(.1, .07, .15), cabeca=.74, descalco=False, nome="mae2"); m.orelhas()
    cab = mat("maecab", (.04, .018, .01), .6); bola(cab, (0, .07, .09), (.4, .36, .34), pai=m.cab); bola(cab, (0, .34, .22), .17, pai=m.cab)
    lanterna(m.maos[1], (0, -.02, -.3), 45); m.bracos[1].rotation_euler = (-1.25, -.1, 0); facho((-.9, .2, 1.3), (1.6, -.5, .4), .05, .6, (1, .75, .4), .3)
    poca(.5, -.6, altura(.5, -.6) + .03, 1.1); luar(1.4, 40); an = particulas("polen", 25); k = Camera(34, None)
    def anim(t, u):
        an(t); m.raiz.location.x = mix(-1.15, -.5, u); x = mix(-.2, 1.7, u); g.raiz.location.x = x; g.raiz.rotation_euler.z = 1.05; g.andar(t * 17, 1.0, 1.3); g.olhar(0, 0, susto=1); g.falar(.08, .06); m.olhar(.6, 0, susto=.4); m.falar(.06, .03)
        k.solta((.1, -6.0, 1.6), (mix(0, .3, u), 0, 1.05), t, .02)
    return anim


def volta(D):
    r, b = base(57, "manha", (.24, .22, .22), 1.2); g = menino((2, -.3, 0), -pi / 2); poca(-.3, -1.0, .05, 1.2); luz("AREA", (-1, -3.5, 2.8), 70, (1, .82, .62), 2, (.3, 0, 1.2)); an = particulas("polen", 40); k = Camera(36, None)
    def anim(t, u):
        an(t); q = suave(0, .6, u); g.raiz.location.x = mix(2.0, .35, q); g.raiz.rotation_euler.z = mix(-1.25, 0, suave(.55, .75, u))
        if q < 1: g.andar(t * 10, .7, .6)
        g.olhar(-.6 * (1 - u), 0); g.falar(.06, .02 + .03 * abs(sin(t * 8))); b.por(t, abre=.25, x=1, z=-1)
        k.solta((.2, mix(-5.0, -4.4, u), 1.7), (.2, 0, 1.35), t)
    return anim


def escola(D):
    r, b = base(57, "manha", (.24, .22, .22), 1.6); g = menino((0, -.6, 0)); L = [colega(i, p, gi) for i, (p, gi) in enumerate((((-1.05, -.1, 0), .25), ((1.05, -.1, 0), -.25), ((-.65, .55, 0), .12), ((.75, .6, 0), -.12)))]
    luz("AREA", (-1, -3.5, 3), 90, (1, .84, .65), 2.2, (0, 0, 1.2)); an = particulas("polen", 40); k = Camera(34, None)
    def anim(t, u):
        an(t); turma(t, L, .5); g.olhar(0, .2); g.falar(.08, .02 + .05 * abs(sin(t * 9))); aponta(g, t, suave(.1, .4, u)); b.por(t, abre=.2)
        for i, c in enumerate(L): c.andar(t * 9 + i, .25 * (1 - suave(.4, .7, u)), .2)
        k.solta((0, mix(-5.2, -6.2, suave(0, 1, u)), 2.0), (0, 0, 1.35), t)
    return anim


def fama(D):
    r, b = base(61, "dia", (.3, .38, .45)); g = menino((.78, -.35, 0), -.25); luz("AREA", (-1.6, -3, 2.6), 60, (1, .95, .85), 2, (.4, 0, 1.4)); an = particulas("polen", 30); k = Camera(42, g.cab, 2.6)
    def anim(t, u):
        an(t); aponta(g, t); g.olhar(.1, 0, susto=.7); g.falar(.08, .02 + .06 * abs(sin(t * 9))); g.cab.rotation_euler = (-.1, -.08, .05 * sin(t * 4)); b.por(t, abre=0)
        k.solta((.6, mix(-4.5, -4.0, u), 1.55), (.3, 0, 1.6), t)
    return anim


def parado(D):
    r, b = base(61, "dia", (.3, .38, .45)); L = [colega(0, (-.9, -.3, 0), .5), colega(1, (.92, -.3, 0), -.5)]; luz("AREA", (1.6, -3, 3), 55, (1, .95, .88), 2, (0, 0, 1.8)); an = particulas("polen", 35); k = Camera(44, b.cab, 3)
    def anim(t, u):
        an(t); turma(t, L, .8); b.por(t, abre=0, inclina=-.45 * suave(0, .2, u))
        k.solta((0, mix(-4.9, -4.3, u), 1.7), (0, 0, 1.6), t, .006)
    return anim


def riem(D):
    r, b = base(63, "dia", (.3, .38, .45), 1.8); g = menino((0, .1, 0)); L = [colega(0, (-.82, -.45, 0), .45), colega(1, (.82, -.45, 0), -.45), colega(2, (-.55, .75, 0), .2), colega(3, (.65, .75, 0), -.2)]
    luz("AREA", (0, -3.5, 3), 80, (1, .95, .88), 2.2, (0, 0, 1.1)); k = Camera(40, g.cab, 2.4)
    def anim(t, u):
        b.por(t, abre=0, inclina=-.4)
        for i, c in enumerate(L): rir(c, t, i); aponta(c, t + i, .55) if i == 1 else None
        g.olhar(.5 * sin(t * 3), -.6, abre=.6, susto=.3); g.falar(.04, .01); g.cab.rotation_euler = (.28 * suave(0, .5, u), 0, 0)
        k.solta((.1, mix(-4.6, -4.0, u), 1.75), (0, 0, 1.15), t)
    return anim


def chegou(semente):
    r, b = base(semente, "tarde", (.32, .16, .1)); g = menina((.75, -.3, 0), -.45); g.olho(0, 1); g.olho(1, 1); luz("AREA", (-1.8, -2.8, 2.6), 55, (1, .72, .5), 1.6, (.3, 0, 1.6)); poca(-.2, -1.2, .05, 1.1); return b, g


def menina_(D):
    b, g = chegou(67); an = particulas("polen", 45); k = Camera(42, g.cab, 2.8)
    def anim(t, u):
        an(t); q = suave(0, .65, u); g.raiz.location.x = mix(1.9, .72, q)
        if q < 1: g.andar(t * 8, .55, .4)
        g.olhar(-.7, .8 * q); g.falar(.05, .01, True); g.cab.rotation_euler = (-.18 * q, -.12 * q, 0); b.por(t, abre=0, inclina=-.4 * (1 - suave(.5, .9, u)))
        k.solta((.3, mix(-4.8, -4.0, u), 1.65), (.25, 0, 1.6), t)
    return anim


def pisca(D):
    b, g = chegou(67); g.raiz.location.x = .62; an = particulas("polen", 30); k = Camera(52, g.cab, 2.4)
    def anim(t, u):
        an(t); p = suave(.12, .2, u) - suave(.38, .46, u); g.olho(1, 0 if p > .5 else 1); g.falar(.05, .01, True); g.olhar(-.5, .6); g.cab.rotation_euler = (-.12, -.15, -.1)
        q = suave(.55, .63, u) - suave(.82, .92, u); b.por(t, abre=1 - .97 * q if u > .5 else suave(0, .2, u), x=1, z=-1, inclina=.15)
        k.solta((.2, mix(-4.2, -3.7, u), 1.75), (.3, 0, 1.75), t, .006)
    return anim


def sabe(D):
    mata(71, LIVRE, nev=((.07, .035, .03), .05), ceu=(.12, .05, .06), forca=1.6); toco(-.6, .2); b = Urutau((-.6, .2, 1.15)); g = menina((.35, -.15, 0), -.15); agachado(g); g.olho(0, 1); g.olho(1, 1)
    moita(.9, -.7, .75, random.Random(4), "v2"); moita(-1.0, -.6, .7, random.Random(5), "v1"); luz("AREA", (2, 2, 3.5), 160, (1, .5, .2), 1.5, (0, 0, 1.2)); luz("AREA", (-1.5, -2.8, 2), 45, (1, .75, .6), 1.6, (0, 0, 1.2)); va = vagalumes(random.Random(6), 20); k = Camera(46, g.cab, 2.6)
    def anim(t, u):
        va(t); g.olhar(-.6 * suave(.4, .6, u), .5, susto=.4); g.falar(.04, .008 + .02 * abs(sin(t * 7))); g.cab.rotation_euler = (-.08, -.1, -.1)
        q = suave(.45, .7, u); g.bracos[1].rotation_euler = (-1.0 * q, -.1 + .5 * q, 0); g.cotov[1].rotation_euler = (-2.0 * q - .3, 0, 0); b.por(t, abre=.7, x=1, z=-1, giro=.3)
        k.solta((.1, mix(-4.0, -3.4, u), 1.5), (-.1, 0, 1.4), t)
    return anim


def voto_a(D):
    r, b = base(73, "dia", (.35, .4, .45), .7); g = menino((0, -.55, 0)); L = [colega(0, (-1.0, -.1, 0), .3), colega(1, (1.0, -.1, 0), -.3), colega(2, (-1.2, .9, 0), .2), colega(3, (1.25, .9, 0), -.2)]
    luz("AREA", (-1, -3.5, 3), 90, (1, .9, .7), 2.2, (0, 0, 1.2)); an = particulas("faisca", 60, (-2, 2, -1.5, 1.5, .4, 3.4)); po = particulas("polen", 70); k = Camera(34, None)
    def anim(t, u):
        an(t); po(t); b.por(t, abre=1.1, bico=.8 + .2 * sin(t * 17))
        for i, c in enumerate(L):
            q = abs(sin(t * 7 + i * 1.4)); c.raiz.location.z = .14 * q; c.falar(.08, .05); c.olhar(0, .5, susto=.5)
            for j, s in enumerate((1, -1)): c.bracos[j].rotation_euler = (0, s * (2.4 + .2 * q), 0)
        g.raiz.location.z = .1 * abs(sin(t * 8)); g.falar(.09, .02, True); g.olhar(0, 0)
        for j, s in enumerate((1, -1)): g.bracos[j].rotation_euler = (0, s * (2.3 + .15 * sin(t * 8)), 0)
        k.solta((mix(-.4, .4, u), mix(-5.0, -4.5, u), 2.0), (0, 0, 1.5), t)
    return anim


def voto_b(D):
    mata(79, LIVRE, nev=((.02, .05, .09), .045)); toco(-.65, .3); b = Urutau((-.65, .3, 1.15)); g = menino((.55, -.25, 0), -.25); agachado(g); m = menina((-.35, -.55, 0), .3, .9); m.olho(0, 1); m.olho(1, 1)
    ceu_lua((-.2, 9, 4.9), .55); facho((1.6, 3, 5), (.4, -.2, .3), .1, .8, (.55, .7, 1), .22); luar(1.4, 45); va = vagalumes(random.Random(8), 30, (-1.6, 1.6, -1, 2, .5, 2.6)); k = Camera(40, g.cab, 2.6)
    def anim(t, u):
        va(t); g.olhar(-.3, -.7, abre=.65, susto=.3); g.falar(.045, .007); g.cab.rotation_euler = (.2, .1, -.1 + .02 * sin(t * 2)); g.sor.scale = (.001,) * 3
        m.olhar(.6, 0); m.falar(.05, .01, True); m.bracos[1].rotation_euler = (-1.0, .4, 0); m.cotov[1].rotation_euler.x = -2.2
        p = suave(.55, .62, u) - suave(.7, .78, u); b.por(t, abre=.8 * (1 - p), x=1, z=-1, giro=.3)
        k.solta((0, mix(-4.8, -4.2, u), 1.55), (-.05, 0, 1.4), t)
    return anim


CENAS = dict(nasceu=nasceu, correu=correu, volta=volta, escola=escola, fama=fama, parado=parado, riem=riem, menina=menina_, pisca=pisca, sabe=sabe, voto_a=voto_a, voto_b=voto_b)
