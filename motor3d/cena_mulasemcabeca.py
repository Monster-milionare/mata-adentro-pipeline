"""Voce nasceu como a Mula sem Cabeca: 12 planos."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][n] - .06
    def ini(i): return F[i]["ini"] - .05
    c = [("nasceu", 0), ("fogo", ini("fogo")), ("regra", ini("regra")), ("menino", ini("menino")), ("avanca", ini("milho")), ("milho", w("milho", "ele")), ("escuro", ini("escuro")),
         ("freio", ini("freio")), ("encanto", w("freio", "segundo")), ("moca", ini("voto")), ("leva", w("voto", "b")), ("comenta", w("voto", "comenta"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas da cena
class Mula:
    """Mula virada para -Y. No lugar da cabeca, fogo e o freio de ferro."""

    def __init__(s, loc=(0, 0, 0), giro=0, en=60, freio=True):
        s.raiz = vazio(loc); s.raiz.rotation_euler = (0, 0, giro)
        p = mat("mulapelo", (.14, .06, .03), .75, bump=.8, escala=30, cor2=(.23, .11, .05)); esc_ = mat("mulaescuro", (.025, .012, .008), .6); casco = mat("casco", (.02, .015, .012), .3)
        s.piv = vazio((0, .45, 1.05), s.raiz); v = lambda x, y, z: (x, y - .45, z - 1.05)
        tubo(p, [v(0, .72, 1.12), v(0, .5, 1.17), v(0, .05, 1.08), v(0, -.35, 1.15), v(0, -.55, 1.14)], [.17, .36, .31, .34, .18], s.piv, 10)
        tubo(p, [v(0, -.4, 1.18), v(0, -.62, 1.45), v(0, -.8, 1.78)], [.23, .175, .14], s.piv, 10)
        bola(esc_, v(0, -.8, 1.79), (.135, .135, .05), (.5, 0, 0), s.piv)
        s.pernas, s.joelhos = [], []
        for i, (x, y) in enumerate(((-.2, -.38), (.2, -.38), (-.2, .5), (.2, .5))):
            frente = i < 2; a = vazio(v(x, y, 1.05) if frente else (x, y, 1.05), s.piv if frente else s.raiz); s.pernas.append(a)
            tubo(p, [(0, 0, .08), (0, 0, -.2), (0, 0, -.5)], [.15, .095, .07], a); j = vazio((0, 0, -.5), a); s.joelhos.append(j)
            tubo(p, [(0, 0, .02), (0, 0, -.44)], [.066, .048], j); disco(casco, (0, -.01, -.49), (.085, .095, .11), pai=j)
        R = random.Random(6); m = mat_fogo(); s.l = []
        for i in range(70):                                  # fogo do pescoco
            a = R.uniform(0, 2 * pi); r = math.sqrt(R.random()) * .13; alt = R.uniform(.28, .8) * (1 - r * 3)
            o = gota(m, v(r * cos(a), -.81 + r * sin(a) * .8, 1.78), 1, pai=s.piv); s.l.append((o, Vector((cos(a) * r * 2, sin(a) * r * 2 - .12, 1)), alt, R.uniform(.05, .09), R.uniform(0, 9), R.uniform(5, 9), 1))
        for i in range(36):                                  # crina e rabo
            q = R.random()
            if i < 20: pos, d, alt = v(0, -.4 - .36 * q, 1.38 + .36 * q), Vector((0, .8, .7)), R.uniform(.18, .32)
            else: pos, d, alt = v(R.uniform(-.05, .05), .74 + .12 * q, 1.2 - .4 * q), Vector((0, 1, -.5 - q)), R.uniform(.25, .48)
            o = gota(m, pos, 1, pai=s.piv); s.l.append((o, d, alt, R.uniform(.04, .07), R.uniform(0, 9), R.uniform(5, 9), 0))
        s.luz = luz("POINT", v(0, -1.0, 2.3), en, (1, .42, .1), .25, pai=s.piv); s.en = en
        s.freio = vazio(v(0, -.76, 1.66), s.piv); s.freio.rotation_euler = (.5, 0, 0)
        if freio:
            f = mat("freioferro", (.17, .18, .21), .3)
            tubo(f, [(.19 * cos(i / 16 * 2 * pi), .19 * sin(i / 16 * 2 * pi), 0) for i in range(17)], [.022] * 17, s.freio)
            for k in (-1, 1):
                tubo(f, [(k * .2 + .07 * cos(i / 10 * 2 * pi) * .25, -.05 + .07 * cos(i / 10 * 2 * pi), .07 * sin(i / 10 * 2 * pi)) for i in range(11)], [.014] * 11, s.freio)
                tubo(mat("redea", (.11, .045, .02), .6), [(k * .21, -.06, -.04), (k * .33, .12, -.42), (k * .26, .45, -.3)], [.016] * 3, s.freio)

    def arde(s, t, vento=0, vida=1):
        for o, d, alt, g, f, v, _ in s.l:
            q = Vector((d.x + .2 * sin(t * v + f), d.y + .14 * sin(t * v * .8 + f * 2) + vento, d.z)).normalized()
            o.rotation_euler = q.to_track_quat("Z", "Y").to_euler(); o.scale = (g, g, max(.01, alt * vida * (1 + .28 * sin(t * v * 1.3 + f))))
        s.luz.data.energy = s.en * vida * (1 + .14 * sin(t * 13) + .09 * sin(t * 23.7))

    def parada(s, t):
        for i, a in enumerate(s.pernas): a.rotation_euler.x = 0; s.joelhos[i].rotation_euler.x = 0
        s.piv.location.z = 1.05 + .008 * sin(t * 2.2)

    def galope(s, fase, amp=.7):
        for i, a in enumerate(s.pernas):
            f = fase + (0, .7, pi, pi + .7)[i]; a.rotation_euler.x = -amp * sin(f); s.joelhos[i].rotation_euler.x = amp * 1.5 * max(0, sin(f + 1.9)) * (-1 if i < 2 else -.6) * -1
        s.piv.location.z = 1.05 + .09 * abs(sin(fase)); s.piv.rotation_euler.x = .07 * sin(fase)

    def empina(s, a, t):
        s.piv.rotation_euler.x = -a; q = min(1, a * 2)
        for i in (0, 1): s.pernas[i].rotation_euler.x = -q * (.6 + .35 * sin(t * 9 + i * 2)); s.joelhos[i].rotation_euler.x = q * (1.3 + .3 * sin(t * 9 + i * 2))


def luar(forca=1, frente=30):
    luz("AREA", (2.5, 4, 4.5), 260 * forca, LUA, 2, (0, 0, 1)); luz("AREA", (-2.4, -3.5, 2.6), frente, (.5, .65, 1), 2, (0, 0, 1.2))


def maos_a_mostra(g, t):
    for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-1.25 + .05 * sin(t * 3 + i), -q * .3, 0); g.cotov[i].rotation_euler.x = -1.35


# ------------------------------------------------------------ planos
def nasceu(D):
    campo(3, .9); m = Mula(en=55); luar(1, 45); an = particulas("brasa", 60, (-1.2, 1.2, -1.8, .4, .8, 3)); k = Camera(40, m.freio, 2.4)
    def anim(t, u):
        v = .5 + .7 * suave(0, .45, t) - .15 * suave(.6, 1.2, t); m.parada(t); m.empina(.06 * sin(t * 3) * suave(.3, .8, t), t); m.arde(t, vida=v); an(t)
        k.solta((-.7, mix(-3.5, -2.9, suave(0, 1, u)), 1.55), (0, -.78, 1.88), t)
    return anim


def fogo(D):
    campo(7, 1.3, estrelas=False); ceu("tarde"); NEVOA.update(cor=(.3, .14, .1), k=.02); m = Mula((0, 0, 0), .8, en=45); luz("AREA", (-2, -4, 2.5), 60, (1, .75, .6), 2, (0, 0, 1.2)); an = particulas("brasa", 45, (-1.5, 1.5, -1.2, 1, .5, 3.2)); k = Camera(30, m.freio, 4)
    def anim(t, u):
        a = .5 * suave(.45, .68, u) - .08 * suave(.85, 1, u); m.parada(t); m.empina(a, t); m.arde(t, .2 * a, 1 + .5 * suave(.55, .7, u)); an(t)
        k.solta((.3, mix(-4.9, -4.4, u), .85), (-.1, -.1, 1.5), t, .014 + .02 * suave(.55, .65, u) * (1 - u))
    return anim


def regra(D):
    campo(11, 1.2); h = homem((.55, 1.0, 0), -.15); m = Mula((-2.6, 2.7, 0), pi / 2, en=80); luar(.8, 26); luz("AREA", (.4, -2.4, 2), 24, (.6, .7, 1), 1.4, (.5, 1, 1.6)); k = Camera(38, h.cab, 2.4)
    def anim(t, u):
        esconde = suave(.3, .5, u)
        for i, q in enumerate((-1, 1)): h.bracos[i].rotation_euler = (mix(-.2, .75, esconde), q * mix(-.18, .3, esconde), 0); h.cotov[i].rotation_euler.x = mix(-.2, .5, esconde)
        h.olhar(mix(-.9, .9, suave(.45, .95, u)), 0, susto=.4); h.falar(.035, .008)
        m.raiz.location.x = mix(-2.9, 2.6, u); m.galope(t * 11, .6); m.arde(t, .8); k.solta((.15, -4.3, 1.45), (.15, .5, 1.45), t)
    return anim


def menino_(D):
    campo(13, 1.1, nev=((.03, .05, .09), .035)); g = menino((0, 0, 0), 0, 1.05); ceu_lua((-4, 30, 12), 1.8); luar(1, 34); luz("AREA", (.9, -2.2, 1.5), 26, QUENTE, 1.2, (0, 0, 1.2)); poca(.55, -.5, .035, .55); an = particulas("polen", 30); k = Camera(38, g.cab, 2.4)
    def anim(t, u):
        maos_a_mostra(g, t); s = suave(.45, .65, u); g.olhar(0, .1 * s, abre=1, susto=.1); g.falar(.05, .012, s > .5); g.cab.rotation_euler = (0, .07 * sin(t * 2), 0); an(t)
        k.solta((.1, mix(-4.3, -3.1, suave(0, 1, u)), 1.2), (0, 0, 1.12), t)
    return anim


def avanca(D):
    campo(17, 1.1); g = menino((.95, -1.0, 0), pi - .7, 1.0); m = Mula((-.25, 3.5, 0), 0, en=130); luar(.9, 22); an = particulas("faisca", 60, (-1.4, 1, -.5, 3, .1, 1.6)); k = Camera(40, None)
    def anim(t, u):
        y = mix(3.0, -.1, u); m.raiz.location.y = y; m.galope(t * 14, .85); m.arde(t, 1.3, 1.15); an(t); g.cab.rotation_euler.x = -.2
        k.solta((.5, -4.7, 1.5), (.1, 0, 1.35), t, .015 + .035 * u)
    return anim


def milho(D):
    campo(19, 1.4); m = Mula((-.72, 0, 0), pi / 2, en=45); g = menino((1.3, 0, 0), -pi / 2, 1.05); luar(1, 40); luz("AREA", (.5, -2.5, 1.4), 24, QUENTE, 1.4, (.5, 0, 1.3))
    tubo(mat("madeira", (.12, .055, .025), .5), [(.92, -.12, .92), (.3, -.3, 1.75)], [.022, .018])
    am = mat("milhoam", (.9, .62, .04), .5, bump=1, escala=45, emis=.12); tost = mat("milhotost", (.35, .13, .02), .6)
    esp = vazio((.3, -.3, 1.75)); esp.rotation_euler = (0, -.67, 0); bola(am, (0, 0, 0), (.13, .13, .3), pai=esp)
    R = random.Random(5); manchas = [bola(tost, (.12 * cos(a), .12 * sin(a), R.uniform(-.18, .18)), .035, pai=esp, seg=10) for a in [R.uniform(0, 6.28) for _ in range(12)]]
    an = particulas("brasa", 30, (-.3, .6, -.4, .4, 1.6, 3)); k = Camera(34, esp, 3.5)
    def anim(t, u):
        m.parada(t); m.arde(t, .1); an(t)
        g.bracos[0].rotation_euler = g.bracos[1].rotation_euler = (-1.35, 0, 0); g.cotov[0].rotation_euler.x = g.cotov[1].rotation_euler.x = -.15; esp.rotation_euler.z = t * 1.6
        g.olhar(0, .5); g.falar(.05, .01, True); g.cab.rotation_euler = (-.12, .05 * sin(t * 3), .25)
        k.solta((.45, mix(-5.0, -4.5, u), 1.35), (.3, 0, 1.45), t)
    return anim


def escuro(D):
    r = campo(23, .9, nev=((.004, .008, .018), .08), forca=1.0, estrelas=False); g = menino((.55, -.3, 0), 0, 1.0); m = Mula((-.75, .9, 0), .5, en=85); luz("AREA", (2, 3, 4), 180, LUA, 2, (0, 0, 1)); luz("AREA", (-1.2, -3, 2.2), 30, (.55, .68, 1), 1.6, (.2, 0, 1.1)); luz("AREA", (1.4, -1.6, 1.4), 14, QUENTE, 1, (.5, -.3, 1.2))
    ac = olhos_no_escuro(r, [(1.6, 2.6, .9), (-2.1, 3.2, 1.6), (1.1, 4.0, 2.0), (2.2, 3.4, .6)], (.5, .8, .9)); k = Camera(31, g.cab, 2.8)
    def anim(t, u):
        m.parada(t); m.arde(t, .1); ac(suave(.05, .5, u), t); perdido = 1 - suave(.55, .75, u)
        g.cab.rotation_euler = (0, 0, .5 * sin(t * 2.6) * perdido - .6 * (1 - perdido)); g.olhar(.6 * sin(t * 2.6) * perdido, 0, susto=.4 * perdido); g.falar(.035, .02, perdido < .4)
        maos_a_mostra(g, t); k.solta((.2, mix(-4.3, -3.8, u), 1.5), (-.05, .2, 1.3), t)
    return anim


def freio(D):
    campo(29, 1.0); m = Mula(en=40); g = menino((-2.2, -.95, 0), 2.45, 1.0); luar(1.1, 30); luz("AREA", (1.2, -2.4, 1.5), 34, (.7, .8, 1), .8, (0, -.8, 1.65)); k = Camera(52, m.freio, 2.2)
    def anim(t, u):
        m.parada(t); m.arde(t, 0, .85); g.olhar(0, .5, susto=.3 * u); g.cab.rotation_euler.x = -.25; g.falar(.035, .022)
        k.solta((mix(.9, .55, u), mix(-3.5, -2.8, u), 1.6), (-.12, -.76, 1.64), t, .006)
    return anim


def encanto(D):
    campo(31, 1.2, nev=((.02, .04, .08), .04)); m = Mula((-.62, 0, 0), pi / 2, en=40); g = menino((.95, 0, 0), -pi / 2, 1.1); luar(.9, 40); poca(.15, -.55, .035, .9)
    facho((2.6, 2.5, 6), (.2, -.1, 0), .1, .8, (.55, .72, 1), .25); an = particulas("polen", 40, (-1, 1.4, -1, 1, .3, 2.6)); k = Camera(33, m.freio, 3.5)
    def anim(t, u):
        m.parada(t); m.arde(t, .1, .9); an(t); q = suave(.35, .85, u)
        g.bracos[0].rotation_euler = g.bracos[1].rotation_euler = (mix(-.3, -2.35, q), 0, 0); g.cotov[0].rotation_euler.x = g.cotov[1].rotation_euler.x = -.2
        g.olhar(0, .6); g.falar(.04, .012); g.cab.rotation_euler.x = -.2; k.solta((.15, mix(-4.9, -4.3, u), 1.2), (.1, 0, 1.25), t)
    return anim


def moca(D):
    campo(37, 1.0, nev=((.32, .2, .18), .03), estrelas=False); ceu("manha"); g = menina((0, 0, 0), 0, 1.3); luz("AREA", (-1.8, -3, 2.4), 60, (1, .85, .72), 2, (0, 0, 1.2)); an = particulas("polen", 60); k = Camera(38, g.cab, 2.2)
    f = mat("freioferro", (.17, .18, .21), .3); e =vazio((.34, -.45, .9)); tubo(f, [(.15 * cos(i / 16 * 2 * pi), 0, .15 * sin(i / 16 * 2 * pi)) for i in range(17)], [.018] * 17, e)
    def anim(t, u):
        a = suave(.12, .3, u); g.olho(0, a); g.olho(1, a); g.falar(.045, .012, u > .5); an(t)
        g.cab.rotation_euler = (-.05 * a, .06 * sin(t * 1.5), 0); e.location.z = .9 - .9 * suave(.3, .8, u); e.rotation_euler = (t * 3 * suave(.3, .5, u), t, 0)
        k.solta((.1, mix(-2.8, -3.7, suave(0, 1, u)), 1.35), (0, 0, 1.25), t)
    return anim


def leva(D):
    campo(41, 1.3); m = Mula((-.4, .2, 0), pi / 2 - .45, en=90); g = menino((.95, -.65, 0), pi / 2 - .45, 1.0); ceu_lua((4, 30, 12), 1.8); luar(1, 30); vg = vagalumes(random.Random(3), 24); an = particulas("brasa", 35, (-1.5, 1, -.8, 1, .5, 2.8)); k = Camera(30, g.cab, 4)
    def anim(t, u):
        x = -.5 + .28 * t; m.raiz.location.x = x; g.raiz.location.x = x + 1.25; m.galope(t * 6, .3); g.andar(t * 7, .5, .35); m.arde(t, .5); vg(t); an(t)
        g.olhar(-.5, .2); g.falar(.05, .012, True); g.cab.rotation_euler = (-.05, 0, -.55); k.solta((x + .9, -4.7, 1.3), (x + .45, -.1, 1.15), t)
    return anim


def comenta(D):
    campo(43, 1.1, nev=((.05, .035, .06), .04)); m = Mula((.25, .5, 0), .25, en=55); g = menino((-.62, -.85, 0), .2, 1.0); luar(1, 34); luz("AREA", (-1.4, -2.8, 1.6), 30, QUENTE, 1.4, (-.4, -.6, 1.2)); poca(.3, -.9, .035, .6); an = particulas("brasa", 50, (-1.2, 1.4, -1, 1, .6, 3)); k = Camera(31, g.cab, 3.5)
    def anim(t, u):
        m.parada(t); m.arde(t, 0, 1.1); an(t); q = suave(.45, .55, (t * .55) % 1)
        g.bracos[0].rotation_euler = (-.3, .2, 0); g.bracos[1].rotation_euler = (-2.1, -.4, 0); g.cotov[1].rotation_euler.x = -.5
        g.olhar(mix(0, .8, q), .2 * q, susto=.25); g.falar(.045, .012); g.cab.rotation_euler = (0, .05 * sin(t * 2), 0); k.solta((-.05, mix(-4.9, -4.4, u), 1.3), (-.1, 0, 1.35), t)
    return anim


CENAS = dict(nasceu=nasceu, fogo=fogo, regra=regra, menino=menino_, avanca=avanca, milho=milho, escuro=escuro, freio=freio, encanto=encanto, moca=moca, leva=leva, comenta=comenta)
