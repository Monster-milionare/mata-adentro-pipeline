"""Voce nasceu como o Boitata: 11 planos."""
from pecas import *



def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][n] - .06
    c = [("nasceu", 0), ("noite", F["olhos"]["ini"] - .05), ("luz", [x[1] for x in F["olhos"]["palavras"] if x[0] == "E"][0] - .06), ("corre_campo", F["regra"]["ini"] - .05), ("cego", w("regra", "quem")),
         ("tocha", F["fogo"]["ini"] - .05), ("engole", F["come"]["ini"] - .05), ("foge", w("come", "ele") - .12), ("menina", F["menina"]["ini"] - .05), ("treme", F["treme"]["ini"] - .05), ("voto", F["voto"]["ini"] - .05)]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ planos
def nasceu(D):
    campo(3, .6); c = Cobra(5, luz_en=55); luz("AREA", (2, 3, 3), 170, LUA, 1.6, (0, 0, 1.4)); luz("AREA", (-1.8, -2.6, 2), 26, (.5, .8, .7), 1.6, (0, 0, 1.4)); luz("AREA", (.7, -2.8, 1.8), 30, QUENTE, 1.2, (0, 0, 1.4)); k = Camera(38, c.cab, 2.0); f = cobra_s(1.45, .5)
    def anim(t, u):
        a = suave(.1, .4, t); v = .45 + .55 * suave(.05, .5, t) + .3 * math.exp(-((t - .5) / .16) ** 2); c.por(t, lambda s, q: Vector(f(s, q)) + Vector((0, .5 - .5 * suave(0, .7, t), 0)), (.1 * sin(t * 1.8), -1, -.02 - .1 * (1 - a)), v, boca=.06 + .3 * suave(.35, .7, t) - .16 * suave(1.1, 1.5, t), abre=a, raiva=.7, inclina=.06 * sin(t * 2)); k.solta((.05, mix(-2.9, -2.35, suave(0, 1, u)), 1.5), (0, 0, 1.52), t)
    return anim


def noite(D):
    r = campo(7, .7, nev=((.006, .014, .03), .045), forca=1.0, estrelas=False); c = Cobra(5.5, luz_en=10); luz("AREA", (2.5, 4, 4), 150, LUA, 2, (0, 0, 1)); luz("AREA", (-2, -3, 2.4), 34, (.4, .55, 1), 2, (0, -.3, 1)); k = Camera(32, c.cab, 3)
    pts = [(-1.5, 1.6, .55), (1.45, 1.2, .4), (-1.05, 3.2, 1.0), (1.2, 3.0, .85), (-1.7, .1, .35), (1.65, .2, .75), (.55, 4.0, .6), (-.35, 4.6, 1.3)]; m = mat("olhosesc", (1, .8, .2), .4, emis=1.5, nevoa=False); L = []
    for i, p in enumerate(pts):
        e = [bola(m, p, (.042, .03, .05), seg=14) for _ in (0, 1)]; L.append((e, Vector(p), .1 + .085 * i, i)); 
    f = cobra_s(1.25, .5, vel=1.2)
    def anim(t, u):
        c.por(t, f, (.55 * sin(t * 1.5), -1, -.05), 0, boca=.38 + .14 * sin(t * 5), abre=.95, raiva=.1, acende=0); alvo = c.cab.location + Vector((0, -.45, -.02))
        for (a, b), p, q, i in L:
            v = suave(q, q + .22, u); w = p.lerp(alvo, v) + Vector((.25 * sin(v * pi) * sin(i * 2.1 + v * 5), 0, .55 * sin(v * pi))); z = (1 - suave(.93, 1, v)) * suave(0, .1, u + .06); g = .09 * (1 - .8 * v)
            for o, sg in ((a, -1), (b, 1)): o.location = w + Vector((sg * g, 0, 0)); o.scale = (.042 * z + .0001, .03 * z + .0001, .05 * z + .0001)
        k.solta((.15, mix(-3.6, -3.1, u), 1.15), (0, .2, 1.08), t)
    return anim


def luz_(D):
    campo(9, .7, nev=((.012, .028, .055), .04), estrelas=False); c = Cobra(6.2, luz_en=60); luz("AREA", (-2, 4, 4), 200, LUA, 2, (0, 1, .8)); luz("AREA", (2, -3, 3), 26, LUA, 2, (0, 0, 1)); k = Camera(27, None)
    def f(s, t): a = -.3 + s * .92; R = 1.15 + .06 * s; z = .24 + 1.15 * (1 - suave(0, 1.3, s)); return (-.1 + R * sin(a) * .8 + .03 * sin(t * 2 + s), .9 - R * cos(a) * .75, z)
    def anim(t, u):
        q = suave(.05, .75, u); c.por(t, f, (.12, -1, .05 + .3 * q), .35 + .75 * q, boca=.05 + .3 * suave(.6, .9, u), abre=.55 + .5 * q, raiva=.2, acende=q); k.solta((.3, mix(-3.4, -3.8, u), mix(1.5, 1.75, u)), (0, .5, .8), t)
    return anim


def corre_campo(D):
    campo(13, .9, nev=((.025, .055, .1), .03)); ceu_lua((-3.4, 30, 11.5), 1.9); c = Cobra(7, luz_en=80); luz("AREA", (3, 6, 5), 420, LUA, 2.4, (0, 0, .6)); k = Camera(27, None); cp = [capivara((1.35, 2.4, altura(1.35, 2.4)), .5, .85), capivara((1.95, 3.0, altura(1.95, 3)), .2, .7)]
    def anim(t, u):
        x0 = 2.0 - t * 1.7
        def f(s, q): x = x0 + s * .9; y = .55 + .42 * sin(x * 2.1) * suave(0, .8, s) ; return (x, y, .3 + .55 * (1 - suave(0, 1, s)) + .05 * sin(x * 3))
        c.por(t, f, (-1, -.55, -.05), 1.15, boca=.12, raiva=.6); k.solta((.2, -4.4, 1.1), (mix(.35, -.15, u), .4, .95), t)
        for i, e in enumerate(cp): e.location.z = altura(1.4, 2.6) + .05 * abs(sin(t * 9 + i)); e.rotation_euler.z = .5 + 1.2 * suave(.1, .4, u)
    return anim


def cego(D):
    campo(17, .5, nev=((.02, .04, .075), .04)); h = homem((0, 0, 0)); br = mat("olhobranco", (1, .93, .75), .4, emis=1.3); B = [bola(br, (0, 0, 0), .001, pai=o) for o in h.olhos]; fr = luz("AREA", (.3, -2.2, 1.6), 10, (1, .5, .14), 1, (0, 0, 1.75)); luz("AREA", (1.6, 2.4, 3), 160, LUA, 1.6, (0, 0, 1.6)); luz("AREA", (-1.6, -2.4, 2), 22, LUA, 1.6, (0, 0, 1.6)); k = Camera(46, h.cab, 2)
    def anim(t, u):
        s = suave(.12, .4, u); w = suave(.42, .56, u); fr.data.energy = 14 + 85 * s * (1 + .15 * sin(t * 14)) * (1 - .45 * w); h.olhar(.35 * sin(t * 9) * w, 0, abre=1, susto=.3 * s); h.falar(.055, .012 + .045 * s)
        for b in B: b.scale = (.12 * w + .0001, .105 * w + .0001, .133 * w + .0001)
        h.cab.rotation_euler = (-.12 * s, .05 * sin(t * 12) * w, .16 * sin(t * 6) * w)
        for i, q in enumerate((-1, 1)): h.bracos[i].rotation_euler = (-1.35 * w, q * .15, 0); h.cotov[i].rotation_euler.x = -1.5 * w
        k.solta((.1, mix(-2.55, -2.15, u), 1.62), (0, 0, 1.66), t, .012 + .02 * s)
    return anim


def tocha_(D):
    r = campo(19, 1.2, nev=((.03, .045, .075), .035)); h = homem((-.55, .7, 0), .55); e, ar = tocha(h.maos[1], (0, -.05, -.02), 60); luz("AREA", (2.5, 5, 4.5), 300, LUA, 2.2, (0, 0, 1)); luz("AREA", (-2.6, -2.6, 2.4), 40, LUA, 2, (0, .5, 1)); R = random.Random(4)
    L = Labareda([(.15 + i * .28 + R.uniform(-.1, .1), .25 + R.uniform(-.5, 1.2), R.uniform(.5, .95)) for i in range(9)], en=130); k = Camera(28, None); fu = fumaca(8, (-.5, 2.8, 1.2, 3, 1.2, 2.6), (.16, .1, .08), op=.22)
    def anim(t, u):
        s = suave(.02, .3, u); q = suave(.3, .95, u); h.corpo.rotation_euler = (.42 * s, 0, 0); h.bracos[1].rotation_euler = (-1.2 - .25 * s, -.1, 0); h.cotov[1].rotation_euler.x = -.1; e.rotation_euler.x = 1.75 + .5 * s; ar(t); h.olhar(.5, -.5 * s, raiva=1); h.falar(.05, .01, q > .35)
        h.pernas[0].rotation_euler.x = -.25 * s; L.arde(t, lambda x, y: suave(0, .35, q * 1.5 - (x + .1) * .42)); fu(t); k.solta((.45, mix(-3.9, -4.3, u), 1.15), (.2, .4, 1.0), t)
    return anim


def engole(D):
    campo(23, 1.3, nev=((.05, .045, .06), .035)); luz("AREA", (-2.5, 6, 4.5), 330, LUA, 2.2, (0, 0, 1)); c = Cobra(6, luz_en=60); R = random.Random(8); L = Labareda([(R.uniform(-1.5, 1.5), R.uniform(-1.5, .7), R.uniform(.55, 1.05)) for i in range(16)], en=170); k = Camera(27, c.cab, 5); fu = fumaca(9, (-2, 2, 1.8, 3.4, 1, 2.8), (.2, .12, .09), op=.2)
    def anim(t, u):
        q = suave(.02, .3, u); z = suave(.3, .85, u); base_ = cobra_s(1.75 - .35 * q + .25 * z, .6, y0=1.5 - 1.0 * q)
        c.por(t, base_, (.25 * sin(t * 4), -1, -.55 * q + .35 * z), .9 + .45 * z, boca=.75 * q - .55 * suave(.88, 1, u), raiva=1); a = c.cab.location + Vector((0, -.4, 0))
        L.arde(t, lambda x, y: 1 - suave(0, .4, z * 1.45 - .35 * math.hypot(x, y)), a); fu(t); k.solta((.1, mix(-4.5, -4.1, u), 1.35), (0, 0, 1.15), t, .02 + .03 * q)
    return anim


def foge(D):
    campo(29, .9, nev=((.045, .045, .065), .035)); h = homem((0, 1.2, 0)); c = Cobra(5, luz_en=110); luz("AREA", (-2, 5, 4), 200, LUA, 2, (0, 0, 1)); luz("AREA", (1.2, -4, 2.2), 60, QUENTE, 2, (0, 0, 1.2)); k = Camera(30, h.cab, 3)
    def anim(t, u):
        y = 1.1 - t * 1.25; h.raiz.location.y = y; h.andar(t * 13, .85, .3); h.corpo.rotation_euler.x = .2
        for i, q in enumerate((-1, 1)): h.bracos[i].rotation_euler = (-2.7 + .25 * sin(t * 14 + i * 2), q * .5, 0); h.cotov[i].rotation_euler.x = -.3
        h.olhar(.2 * sin(t * 8), .3, susto=.3); h.falar(.075, .065); h.cab.rotation_euler = (-.12, .08 * sin(t * 13), 0); c.por(t, cobra_s(2.5, .7, y0=y + 1.5, dx=.95), (-.45, -1, -.3), 1.1, boca=.55, raiva=1); k.solta((-.1, y - 3.3, .8), (.08, y, 1.5), t, .03)
    return anim


def menina_(D):
    campo(31, .9, nev=((.13, .075, .05), .04), estrelas=False); g = menina((0, 0, 0), 0, 1.12); luz("AREA", (.5, 4, 3.4), 260, (1, .5, .25), 2, (0, 0, .9)); luz("AREA", (-2, -3, 2.6), 90, (.75, .8, 1), 2, (0, 0, .9)); fu = fumaca(16, (-2.4, 2.4, .9, 3.4, .3, 2.4), (.3, .15, .08), op=.24); k = Camera(33, g.cab, 2.6); br = mat("brasinha", (1, .3, .03), 1, emis=1.3, nevoa=False); R = random.Random(2); C = [(bola(br, (0, 0, 0), R.uniform(.008, .017), seg=6), R.uniform(-1.5, 1.5), R.uniform(-1.2, 2), R.uniform(0, 1), R.uniform(.25, .5)) for _ in range(40)]
    def anim(t, u):
        fu(t)
        for o, x, y, f, v in C: q = (f + t * v) % 1; o.location = (x + .15 * sin(t * 2 + f * 9), y, q * 2.6)
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.75, q * -.1, 0); g.cotov[i].rotation_euler = (-1.75, 0, -q * .75)
        g.falar(.045, .009); g.cab.rotation_euler = (.12, .012 * sin(t * 22), .03 * sin(t * 2)); g.corpo.location.x = .003 * sin(t * 40); k.solta((.1, mix(-4.0, -2.75, suave(0, 1, u)), mix(1.05, 1.2, u)), (0, 0, mix(.85, 1.1, u)), t)
    return anim


def treme(D):
    campo(37, .6, nev=((.09, .06, .05), .06), estrelas=False); g = menina((0, 0, 0), .15, 1.12); fr = luz("AREA", (-1.2, -2.2, 2), 20, (1, .45, .12), 1.1, (0, 0, 1.45)); luz("AREA", (1.8, 2.6, 2.6), 130, (.5, .65, 1), 1.6, (0, 0, 1.4)); luz("AREA", (1.6, -2.6, 1.6), 20, (.6, .7, 1), 1.6, (0, 0, 1.4)); fu = fumaca(9, (-1.8, 1.8, .8, 3, .8, 2.2), (.2, .13, .1), op=.26); k = Camera(45, g.cab, 1.9); la = mat("lagrima", (.7, .85, 1), .05, emis=.15); lg = bola(la, (0, 0, 0), .001, pai=g.cab)
    def anim(t, u):
        fu(t); fr.data.energy = 18 + 80 * suave(.1, .9, u) * (1 + .12 * sin(t * 13)); tr = .5 + .5 * u; g.cab.rotation_euler = (.05 + .012 * sin(t * 31) * tr, .02 * sin(t * 37) * tr, .015 * sin(t * 29) * tr)
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.8, q * -.1, 0); g.cotov[i].rotation_euler = (-1.9, 0, -q * .75); g.sobr[i].location = (q * .145, -.33, .2 + .012 * sin(t * 25)); g.sobr[i].rotation_euler = (0, q * .3, 0)
        g.falar(.05, .01 + .006 * abs(sin(t * 19))); a = suave(.68, .76, u) * .2 - suave(.79, .84, u) * .2 + suave(.88, 1, u) * .34; g.olho(1, a); d = suave(.25, .62, u); lg.location = (-.17, -.335 + .02 * d, -.03 - .13 * d); lg.scale = (.011 * suave(.2, .28, u) + .0001,) * 3
        k.solta((.12, mix(-2.35, -1.75, suave(0, 1, u)), 1.42), (.02, 0, 1.43), t)
    return anim


def voto(D):
    campo(41, 1.4, nev=((.06, .055, .07), .05), estrelas=False); g = menina((-.62, -.1, 0), 1.25, 1.0); c = Cobra(6.5, luz_en=70); luz("AREA", (0, 5, 4.2), 330, LUA, 2.4, (0, 0, 1)); luz("AREA", (-1.4, -3.4, 2), 44, (.65, .75, 1), 1.8, (-.3, 0, 1)); fu = fumaca(8, (-2, 2, 1.8, 3.6, .8, 2.4), (.18, .13, .12), op=.22); k = Camera(29, g.cab, 4)
    def f(s, t): z = .24 + 1.42 * (1 - suave(0, 1.7, s)); return (.62 + .5 * sin(min(s, 1.7) / 1.7 * pi) + max(0, s - 1.5) * .12 + .35 * suave(1.2, 2.4, s) * sin(s * 1.6 - t * .8), .15 + max(0, s - .7) * .8, z + .03 * sin(t * 1.6))
    def anim(t, u):
        fu(t); q = suave(.3, .5, u) * .72 - suave(.62, .72, u) * .6 + suave(.84, .97, u) * .62; v = 1 - q; c.por(t, f, (-1, -.5 + .1 * sin(t * 1.3), -.42), v, boca=.04, abre=1 - .25 * q, raiva=-.5, acende=1)
        for i, w in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.75, w * -.1, 0); g.cotov[i].rotation_euler = (-1.75, 0, -w * .75)
        g.falar(.045, .012); g.cab.rotation_euler = (-.16, .012 * sin(t * 26), -.1); a = .25 + .15 * sin(t * 6) * (1 - suave(.8, .9, u)) + .6 * suave(.86, .96, u); g.olho(0, a * .9); g.olho(1, a); g.pup[0].location = g.pup[1].location = (.02, 0, .02); k.solta((.1, mix(-4.1, -3.6, u), 1.15), (.08, 0, 1.05), t)
    return anim


CENAS = dict(nasceu=nasceu, noite=noite, luz=luz_, corre_campo=corre_campo, cego=cego, tocha=tocha_, engole=engole, foge=foge, menina=menina_, treme=treme, voto=voto)
