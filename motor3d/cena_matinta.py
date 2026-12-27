"""Voce nasceu como a Matinta Pereira: 13 planos."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][0] - .06
    def ini(i): return F[i]["ini"] - .05
    c = [("nasceu", 0), ("telhado", ini("passaro")), ("assobio", w("passaro", "assobia")), ("promessa", ini("regra")), ("manha", w("regra", "de")),
         ("grita", ini("rapaz")), ("bate", ini("bate")), ("bolo", ini("bolo")), ("quer", ini("quer")), ("dono", ini("dono")),
         ("asas", ini("asas")), ("sono", w("asas", "não")), ("voto", ini("voto"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas do episodio
NOITE = ((.015, .03, .075), .025)
DIA = ((.5, .36, .24), .016)


def passaro(loc, esc=1):
    """Matinta em forma de ave; devolve (raiz, anim(t, bater, bico))."""
    e = vazio(loc); e.scale = (esc,) * 3; p = mat("pena", (.022, .018, .045), .55, bump=.8, escala=22); p2 = mat("pena2", (.06, .045, .11), .5)
    bola(p, (0, .1, -.38), (.3, .34, .42), pai=e); C = vazio((0, -.02, .08), e); bola(p, (0, 0, 0), (.36, .31, .33), pai=C, seg=48)
    am = mat("olhoave", (1, .7, .04), .25, emis=.75); pre = mat("preto", (.004,) * 3, .1); br = mat("brilho", (1, 1, 1), .1, emis=2.5); olhos = []
    for k in (-1, 1):
        bola(p2, (k * .15, -.24, .04), (.165, .09, .17), pai=C)
        o = vazio((k * .15, -.31, .04), C); olhos.append(o); bola(am, (0, 0, 0), (.115, .055, .12), pai=o); bola(pre, (0, -.052, 0), (.05, .018, .058), pai=o); bola(br, (-.035, -.07, .035), .015, pai=o, seg=12)
        tubo(p2, [(k * .03, -.34, .16), (k * .17, -.33, .23), (k * .36, -.2, .3)], [.03, .035, .004], C)
        for j in (-1, 0, 1): tubo(mat("pata", (.2, .11, .03), .6), [(k * .12, .0, -.72), (k * .12 + j * .06, -.14, -.8)], [.028, .012], e)
    bi = mat("bico", (.55, .3, .04), .35); gota(bi, (0, -.31, -.05), (.06, .05, .2), (2.3, 0, 0), C); baixo = gota(bi, (0, -.3, -.11), (.04, .03, .12), (1.9, 0, 0), C)
    for i in range(7): folha(p2, (0, .03, .25), (.3, .22 + .03 * (i % 3), .35), ((-.1), 0, (i - 3) * .3 + pi), C)
    asas = []
    for k in (-1, 1):
        a = vazio((k * .25, .14, -.25), e); asas.append(a)
        for i in range(5): folha(p if i % 2 else p2, (0, i * .03, -i * .05), (.75, .85 - .08 * i, .5), (0, 0, -k * (pi / 2 + .12 * i)), a)
    for i in range(5): folha(p, (0, .3, -.62), (.55, .7, .4), (-.5, 0, (i - 2) * .22), e)
    def anim(t, bater=.0, bico=0, abre=1):
        for k, a in zip((-1, 1), asas): a.rotation_euler = (0, k * (1.0 - bater * (.7 + .7 * sin(t * 11))), 0)
        baixo.rotation_euler.x = 1.9 - .7 * bico
        for o in olhos: o.scale = (1, 1, max(.08, abre * (0 if sin(t * 2.3) > .985 else 1)))
        C.rotation_euler = (0, .13 * sin(t * 2.1), .05 * sin(t * 1.3))
    return e, anim


def velha(loc, giro=0, esc=1.38):
    g = Gente(loc, giro, esc, pele=(.42, .22, .13), roupa=(.09, .045, .14), calca=(.05, .03, .07), cabeca=.78, descalco=False, iris=(.9, .55, .03), brilho=.45, nome="vel", sobr=(.4, .4, .42))
    g.orelhas(); C = g.cab; cb = mat("grisalho", (.42, .42, .46), .7, bump=.6, escala=30); xa = mat("xale", (.16, .025, .06), .9, bump=.6, escala=24)
    bola(xa, (0, .08, .09), (.43, .39, .37), pai=C, seg=40); bola(cb, (0, -.02, .24), (.33, .3, .15), pai=C); bola(cb, (0, .36, .02), (.16, .15, .15), pai=C)
    for k in (-1, 1):
        bola(cb, (k * .28, -.17, .14), (.1, .13, .14), pai=C)
        tubo(xa, [(k * .34, -.02, -.02), (k * .28, -.19, -.3), (k * .07, -.27, -.4)], [.085, .07, .05], C)
        tubo(mat("ruga", (.22, .09, .06), .7), [(k * .21, -.325, -.06), (k * .26, -.29, -.1), (k * .27, -.27, -.17)], [.004, .007, .003], C)
    tubo(xa, [(0, 0, .5), (0, 0, .3), (0, 0, .2)], [.14, .27, .29], g.corpo, 10)
    tubo(mat("saia", (.06, .03, .1), .9, bump=.4, escala=20), [(0, 0, .2), (0, 0, -.1), (0, 0, -.36)], [.19, .27, .33], g.corpo, 10)
    md = mat("madeira", (.12, .055, .025), .5); ben = vazio((0, 0, 0), g.maos[1]); tubo(md, [(0, -.03, -.5), (0, -.03, .06), (-.02, -.07, .12), (-.09, -.08, .1)], [.022, .026, .024, .02], ben)
    g.bengala = ben; return g


def rapaz(loc, giro=0, esc=1.38):
    g = Gente(loc, giro, esc, pele=(.3, .13, .065), roupa=(.03, .27, .25), calca=(.12, .08, .04), cabeca=.78, descalco=False, iris=(.07, .03, .01), nome="rap")
    g.orelhas(); g.cachos((.025, .012, .006), 9); return g


def bolo(pai, loc, esc=1):
    e = vazio(loc, pai); e.scale = (esc,) * 3
    disco(mat("prato", (.7, .72, .75), .25), (0, 0, 0), (.25, .25, .025), pai=e); disco(mat("massa", (.72, .36, .06), .8, bump=.7, escala=25), (0, 0, .09), (.19, .19, .15), pai=e)
    c = mat("calda", (.14, .045, .01), .25); disco(c, (0, 0, .172), (.195, .195, .022), pai=e)
    for i in range(9): a = i / 9 * 2 * pi; bola(c, (.185 * cos(a), .185 * sin(a), .15 - .02 * (i % 3)), (.028, .028, .045), pai=e, seg=12)
    return e


def casa(y=1.2, porta=0, janela=None, aceso=.9):
    """Parede da frente em y; porta em x=porta; janela=(x,z) acesa."""
    par = mat("parede", (.42, .24, .12), .9, bump=.5, escala=12, cor2=(.5, .3, .15)); md = mat("madporta", (.09, .04, .018), .6, bump=.5, escala=8, estica=(6, 6, .5)); tl = mat("telha", (.28, .06, .025), .8, bump=.6, escala=14)
    caixa(par, (0, y + .15, 1.3), (4.2, .25, 2.6))
    for k in (-1, 1): caixa(tl, (k * 1.2, y + .2, 3.05), (2.75, 1.0, .18), (0, k * .36, 0))
    if porta is not None:
        caixa(md, (porta, y, 1.1), (1.15, .1, 2.2)); bola(mat("latao", (.7, .5, .1), .3), (porta + .38, y - .08, 1.05), .05)
        for k in (-1, 1): caixa(md, (porta + k * .65, y - .02, 1.15), (.12, .16, 2.35))
        caixa(md, (porta, y - .02, 2.33), (1.42, .16, .12))
    if janela:
        x, z = janela; caixa(mat("vao%d" % int(aceso * 10), (1, .55, .16), 1, emis=aceso), (x, y, z), (.9, .08, .95))
        for dx, dz, sx, sz in ((0, .52, 1.1, .1), (0, -.52, 1.2, .13), (-.5, 0, .1, 1.1), (.5, 0, .1, 1.1), (0, 0, .05, .95)): caixa(md, (x + dx, y - .07, z + dz), (sx, .1, sz))


def telha_topo(z=0):
    """Cumeeira de telhado sob a ave."""
    t = mat("telha", (.28, .06, .025), .8, bump=.6, escala=14); par = mat("parede", (.42, .24, .12), .9)
    for k in (-1, 1):
        for i in range(7):
            x = k * (.2 + i * .34); tubo(t, [(x, -.55, z - .07 - i * .15), (x, 1.4, z - .07 - i * .15)], [.17, .17])
    tubo(t, [(0, -.6, z + .02), (0, 1.45, z + .02)], [.16, .16]); caixa(par, (0, .5, z - 2.1), (3.6, 1.4, 2.2))


def noite_(seed, estrelas=True):
    return campo(seed, 1.6, nev=NOITE, forca=1.2, estrelas=estrelas, tufos=250)


def manha_(seed, livre=1.6):
    return campo(seed, livre, nev=DIA, forca=1.1, estrelas=False, tufos=350)


def sol(forca=420):
    luz("AREA", (-4, -2, 5), forca, (1, .72, .42), 2.5, (0, 0, 1)); luz("AREA", (3, -3, 2), 70, (.75, .82, 1), 2.5, (0, 0, 1.2))


# ------------------------------------------------------------ planos
def nasceu(D):
    noite_(3); ceu_lua((1.4, 20, 4.2), 1.5); telha_topo(.6); e, a = passaro((0, 0, 1.45))
    luz("AREA", (-1.6, -2.2, 2.4), 40, (.6, .7, 1), 1.4, (0, 0, 1.5)); luz("AREA", (1.6, -1.8, 1.2), 22, QUENTE, 1, (0, 0, 1.5)); luz("AREA", (1, 2, 3), 180, LUA, 1.2, (0, 0, 1.5)); k = Camera(50, None)
    def anim(t, u):
        q = suave(.15, .5, t); a(t, bater=.9 * (1 - suave(.5, 1.2, t)), bico=suave(.3, .5, t) - suave(1.1, 1.4, t), abre=.15 + .85 * q)
        k.solta((0, mix(-2.9, -2.4, u), 1.45), (0, 0, 1.38), t)
    return anim


def telhado(D):
    noite_(5); ceu_lua((-1.6, 26, 9), 2.4); telha_topo(1.2); e, a = passaro((0, 0, 2.0), .8)
    luz("AREA", (3, 1, 5), 260, LUA, 2, (0, 0, 2)); luz("AREA", (-2, -4, 3), 70, (.55, .65, 1), 2, (0, 0, 1.6)); luz("POINT", (0, -.9, .5), 25, QUENTE, .2); k = Camera(32, None)
    def anim(t, u):
        q = suave(0, .55, u); e.location = (mix(-1.6, 0, q), 0, mix(3.6, 2.0, q)); a(t, bater=1 - suave(.45, .6, u))
        k.solta((.2, mix(-5.4, -4.9, u), 1.7), (0, 0, 2.0), t)
    return anim


def assobio(D):
    noite_(7); casa(1.4, porta=None, janela=(0, 1.35), aceso=.05); e, a = passaro((.55, .9, 3.45), .6); g = rapaz((0, 1.05, -.45), 0, 1.15)
    luz("AREA", (-3, -2, 5), 200, LUA, 2, (0, 1, 2)); luz("POINT", (0, .55, 1.9), 3, QUENTE, .15); luz("AREA", (2, -3, 2), 40, (.5, .6, 1), 2, (0, 1, 1.5)); k = Camera(30, None)
    notas = mat("nota", (.6, .85, 1), .5, emis=1.1, nevoa=False); N = [bola(notas, (0, 0, 0), .001, seg=10) for _ in range(9)]
    def anim(t, u):
        a(t, bico=.5 + .5 * sin(t * 9))
        for i, o in enumerate(N):
            f = (t * .8 + i / 9) % 1; o.location = (.55 - .9 * f + .12 * sin(f * 12), .5, 3.3 - .9 * f); o.scale = (.045 * sin(pi * f) + .0001,) * 3
        ac = suave(.45, .6, u); g.olhar(.3 * ac, .7 * ac, abre=.08 + .92 * ac, susto=ac); g.falar(.04, .008 + .03 * ac); g.cab.rotation_euler = (-.2 * ac, .3 * (1 - ac), 0)
        k.solta((0, mix(-6.4, -5.8, u), 2.0), (0, 1, 2.25), t)
    return anim


def promessa(D):
    noite_(11); casa(1.3, porta=-1.3, janela=(.35, 1.45), aceso=1.0); g = rapaz((.35, 1.05, -.35))
    luz("POINT", (.35, .5, 2.1), 16, QUENTE, .15); luz("AREA", (-3, -3, 4), 110, LUA, 2, (0, 1, 1.3)); k = Camera(38, None)
    def anim(t, u):
        g.olhar(-.2, .5); g.falar(.06, .015 + .035 * abs(sin(t * 10))); g.bracos[0].rotation_euler = (-2.3, .5 + .2 * sin(t * 6), 0); g.cotov[0].rotation_euler.x = -.5
        k.solta((-.1, mix(-4.6, -4.0, u), 1.7), (.15, 1, 1.6), t)
    return anim


def manha(D):
    manha_(13); ceu_lua((3.2, 30, 6), 2.2, (1, .62, .25), 1.1); sol(); g = velha((0, 0, 0)); k = Camera(36, None)
    def anim(t, u):
        y = 1.6 - t * .75; g.raiz.location.y = y; g.andar(t * 6, .35, .1); g.corpo.rotation_euler.x = .2; g.bracos[1].rotation_euler = (-.55 - .15 * sin(t * 6), -.15, 0); g.cotov[1].rotation_euler.x = -.5
        g.olhar(0, 0); g.falar(sorriso=True); g.cab.rotation_euler = (-.15, .06 * sin(t * 3), 0); k.solta((.5, y - 4.3, 1.25), (0, y, 1.25), t)
    return anim


def grita(D):
    noite_(17); casa(1.0, porta=None, janela=(0, 1.55), aceso=.8); g = rapaz((0, .72, -.25))
    luz("AREA", (-1.6, -2, 2.6), 35, (.65, .75, 1), 1.4, (0, .7, 1.6)); luz("POINT", (.5, .3, 2.2), 14, QUENTE, .15); luz("AREA", (3, -2, 4), 90, LUA, 2, (0, 1, 1.5)); k = Camera(48, None)
    def anim(t, u):
        q = suave(.4, .5, u); g.olhar(0, .25, susto=.4 * q); g.falar(.07, .02 + .055 * q * abs(sin(t * 9))); g.cab.rotation_euler = (-.14 * q, .08 * sin(t * 7), 0)
        for i, s in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-1.9 * q, -s * .35 * q, 0); g.cotov[i].rotation_euler.x = -1.3 * q
        k.solta((.15, mix(-3.2, -2.7, u), 1.55), (0, .7, 1.52), t, .018)
    return anim


def bate(D):
    manha_(19, 2.4); sol(380); casa(1.5, porta=0, janela=(-1.35, 1.4), aceso=.3); g = velha((-.75, .35, 0), 2.45); k = Camera(34, None)
    def anim(t, u):
        b = max(0, sin(t * 13)) * (1 - suave(.55, .65, u)); g.bracos[0].rotation_euler = (-1.55 - .25 * b, .1, 0); g.cotov[0].rotation_euler.x = -.9 + .5 * b
        g.bracos[1].rotation_euler = (-.4, -.15, 0); g.cotov[1].rotation_euler.x = -.5; g.corpo.rotation_euler.x = .15; g.olhar(-.4, 0); g.falar(sorriso=True)
        g.cab.rotation_euler = (0, 0, -1.3 * suave(.65, .9, u))
        k.solta((.3, mix(-4.6, -3.9, u), 1.6), (-.25, 1, 1.4), t)
    return anim


def bolo_(D):
    manha_(23); sol(360); casa(1.6, porta=0); g = rapaz((0, .5, 0)); b = bolo(None, (0, -.2, 1.15), 1.25); k = Camera(34, None)
    def anim(t, u):
        q = suave(0, .35, u)
        for i, s in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.75, s * -.12, 0); g.cotov[i].rotation_euler = (-1.0, 0, -s * .25)
        b.location = (0, mix(.1, -.3, q), 1.18 + .012 * sin(t * 4)); g.olhar(0, 0); g.falar(sorriso=True); g.cab.rotation_euler = (0, .12 * sin(t * 2.5), 0)
        k.solta((.1, mix(-4.3, -3.2, suave(0, 1, u)), 1.65), (0, .3, 1.55), t)
    return anim


def quer(D):
    manha_(29); casa(1.8, porta=0); g = rapaz((0, .2, 0)); luz("AREA", (-2, -2.4, 3), 150, (1, .75, .45), 1.6, (0, 0, 1.8)); luz("AREA", (2.2, .4, 2.6), 90, (1, .5, .15), 1, (0, 0, 1.8)); luz("AREA", (1.2, -3, 1.5), 30, (.7, .8, 1), 2, (0, 0, 1.6)); k = Camera(58, g.cab, 2.2)
    def anim(t, u):
        q = suave(.55, .65, u); g.olhar(0, 0, susto=.5 * q); g.cab.rotation_euler = (.1 * q, .05 * sin(t * 2), 0)
        if u < .55: g.falar(sorriso=True)
        else: g.falar(.07, .02 + .045 * abs(sin(t * 10)))
        k.solta((.05, mix(-2.9, -2.2, suave(.5, .7, u)), 1.75), (0, 0, 1.76), t, .006 + .02 * q)
    return anim


def dono(D):
    campo(31, 1.6, nev=((.12, .02, .05), .05), forca=1.0, estrelas=False, tufos=200); g = velha((0, 0, 0))
    fr = luz("AREA", (-1.8, -1.8, 1), 40, (1, .35, .12), 1, (0, 0, 1.8)); luz("AREA", (1.8, 1, 2.8), 150, (.55, .3, 1), 1, (0, 0, 1.8)); luz("AREA", (.8, -2.8, 2.4), 25, (.8, .75, 1), 1.6, (0, 0, 1.8)); k = Camera(62, g.cab, 2)
    def anim(t, u):
        q = suave(.08, .3, u); g.olhar(.25 * sin(t * 2.2), 0, susto=q); g.falar(.03 + .015 * q, .008 + .03 * q); g.cab.rotation_euler = (-.06 * q, .03 * sin(t * 1.5), 0); g.bengala.scale = (.001,) * 3
        k.solta((.08, mix(-2.9, -2.3, u), 1.78), (0, 0, 1.78), t)
    return anim


def asas(D):
    campo(37, 1.8, nev=((.09, .03, .16), .02), forca=1.0, estrelas=True, tufos=200, morros=False); g = rapaz((0, 0, 0)); ceu_lua((2.6, 24, 9), 1.4, (1, .8, .5), 1.0)
    p = mat("penaouro", (.9, .55, .08), .4, emis=.35); A = []
    for s in (-1, 1):
        a = vazio((s * .3, .28, 1.45)); A.append(a)
        for i in range(8): folha(p, (0, i * .015, -i * .08), (1.9, 1.7 - .13 * i, .8), (0, 0, -s * (pi / 2 - .35 + .16 * i)), a)
    sol(300); luz("AREA", (0, 3, 3), 200, (1, .6, .2), 2, (0, 0, 1.6)); k = Camera(33, None)
    def anim(t, u):
        q = suave(0, .5, u); z = .55 * suave(.15, 1, u)
        for s, a in zip((-1, 1), A): a.location.z = 1.45 + z; a.scale = (.2 + .8 * q,) * 3; a.rotation_euler = (0, s * (-.35 + .35 * sin(t * 6)), 0)
        g.raiz.location.z = z
        for i, s in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.3, -s * 1.3 * q, 0); g.cotov[i].rotation_euler.x = -.2
        g.olhar(0, .4); g.falar(sorriso=True); g.cab.rotation_euler = (-.15, 0, 0); k.solta((.1, mix(-5.2, -5.7, u), 1.2), (0, 0, 1.6 + z * .7), t)
    return anim


def sono(D):
    noite_(41); ceu_lua((1.5, 22, 7.5), 1.7, (.75, .85, 1), 1.4); telha_topo(.55); g = rapaz((0, 0, .05))
    luz("AREA", (-1.8, -2.2, 2.6), 45, (.4, .55, 1), 1.4, (0, 0, 1.8)); luz("AREA", (1.4, 2, 3), 170, LUA, 1.2, (0, 0, 1.8)); k = Camera(48, g.cab, 2.2)
    ol = mat("olheira", (.09, .03, .08), .8)
    for s in (-1, 1): bola(ol, (s * .145, -.3, -.085), (.095, .025, .025), pai=g.cab)
    def anim(t, u):
        g.olhar(.7 * sin(t * 3.5), .1, susto=.8); g.falar(.04, .009); g.cab.rotation_euler = (0, .02 * sin(t * 19), .1 * sin(t * 1.7))
        k.solta((.1, mix(-2.6, -3.0, u), 1.75), (0, 0, 1.78), t)
    return anim


def voto(D):
    manha_(43); sol(330); casa(2.2, porta=0); g = velha((-.48, 0, 0), .5, 1.32); r = rapaz((.55, .25, 0), -.6, 1.32); k = Camera(34, None)
    def anim(t, u):
        g.bracos[1].rotation_euler = (-.35, -.15, 0); g.cotov[1].rotation_euler.x = -.5; q = suave(.35, .55, u)
        g.bracos[0].rotation_euler = (-1.1 * q, .1, 0); g.cotov[0].rotation_euler.x = -.5 * q
        g.olhar(.5 - .5 * suave(.75, .9, u), 0, susto=.3); g.falar(.03, .006 + .012 * q * abs(sin(t * 5))); g.cab.rotation_euler = (0, 0, -.45 * suave(.75, .9, u))
        r.bracos[0].rotation_euler = (-1.2, .1, 0); r.cotov[0].rotation_euler.x = -.2; r.olhar(-.5, 0, susto=.4); r.falar(sorriso=True)
        k.solta((0, mix(-5.2, -4.2, u), 1.6), (0, .1, 1.4), t)
    return anim


CENAS = dict(nasceu=nasceu, telhado=telhado, assobio=assobio, promessa=promessa, manha=manha, grita=grita, bate=bate, bolo=bolo_, quer=quer, dono=dono, asas=asas, sono=sono, voto=voto)
