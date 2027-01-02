"""Voce nasceu como o Anhanga: veado branco, fotografa no rio e as maquinas. 12 planos."""
from pecas import *

LIVRE = [(0, -6, 0, 2, 1.8), (-2.5, 0, 2.5, 0, 1.2)]
AZUL = (.45, .62, 1)


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].startswith(pal)][n] - .06
    ini = lambda i: F[i]["ini"] - .05
    c = [("nasceu", 0), ("veado", ini("veado")), ("filhote", ini("regra")), ("perdido", w("regra", "Quem")), ("moca", ini("moca")), ("olhos", ini("medo")),
         ("sorri", w("medo", "Ela")), ("maquinas", w("virada", "Semana")), ("foto", ini("prova")), ("mundo", ini("mundo")), ("voto_a", ini("voto")), ("voto_b", w("voto", "B"))]
    # "ela nao quer cacar" continua no rosto da fotografa
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


class Veado:
    """Veado virado para -Y; cab e o foco. olhos(a, brasa) abre e acende."""

    def __init__(s, loc=(0, 0, 0), giro=0, esc=1, galhos=True, fogo=1.0, nome="anh", cor=(.72, .7, .66), pintas=False):
        s.raiz = vazio(loc); s.raiz.rotation_euler = (0, 0, giro); s.raiz.scale = (esc,) * 3; R = s.raiz
        p = mat(nome + "pelo", cor, .8, bump=.6, escala=40, emis=.05 if cor[0] > .5 else 0); esc_ = mat("casco", (.05, .035, .03), .5); rosa = mat("orelharosa", (.6, .25, .2), .7, luz_dentro=.35)
        bola(p, (0, .45, 1.0), (.33, .62, .36), pai=R, seg=48); bola(p, (0, .08, 1.06), (.3, .34, .37), pai=R); bola(p, (0, 1.07, 1.18), (.07, .12, .14), pai=R)
        s.pernas = []
        for x, y in ((-.18, 0), (.18, 0), (-.19, .85), (.19, .85)):
            a = vazio((x, y, .95), R); s.pernas.append(a); tubo(p, [(0, 0, 0), (0, .03, -.45), (0, 0, -.86)], [.1, .05, .038], a); bola(esc_, (0, -.02, -.9), (.055, .075, .055), pai=a)
        s.pesc = vazio((0, -.05, 1.18), R); tubo(p, [(0, .08, -.08), (0, -.14, .25), (0, -.2, .55)], [.21, .13, .12], s.pesc, 10)
        s.cab = vazio((0, -.25, .68), s.pesc); C = s.cab
        bola(p, (0, 0, 0), (.22, .22, .22), pai=C, seg=48); tubo(p, [(0, -.08, -.03), (0, -.27, -.1), (0, -.4, -.14)], [.15, .1, .075], C, 10)
        bola(mat("focinho", (.07, .035, .035), .3), (0, -.45, -.125), (.065, .045, .045), pai=C)
        s.mo = mat(nome + "olho", (1, .24, .01), .3, emis=1.2); pre = mat("preto", (.004,) * 3, .1); s.olho = []
        for k in (-1, 1):
            o = vazio((k * .13, -.17, .045), C); o.rotation_euler = (0, 0, k * .35); s.olho.append(o); bola(s.mo, (0, 0, 0), (.065, .045, .055), pai=o); bola(pre, (0, -.043, 0), (.014, .012, .04), pai=o); bola(mat("brilho", (1, 1, 1), .1, emis=2.5), (-.018, -.048, .018), .008, pai=o, seg=10)
            tubo(p, [(k * .06, -.2, .12), (k * .14, -.2, .125), (k * .21, -.14, .1)], [.012, .026, .012], C)
            gota(p, (k * .17, .03, .09), (.09, .045, .3), (0, k * 1.0, 0), C); gota(rosa, (k * .19, -.012, .105), (.05, .018, .22), (0, k * 1.0, 0), C)
        if galhos:
            g = mat("galho", (.5, .36, .2), .6, bump=.4, escala=20)
            for k in (-1, 1):
                tubo(g, [(k * .08, .02, .17), (k * .22, .06, .42), (k * .42, .05, .55), (k * .46, -.02, .76)], [.035, .03, .022, .008], C)
                tubo(g, [(k * .2, .055, .4), (k * .16, -.03, .6)], [.022, .006], C); tubo(g, [(k * .38, .055, .53), (k * .58, .03, .62)], [.018, .005], C)
        if pintas:
            b = mat("pinta", (.85, .75, .55), .8)
            for x, y, z in ((-.3, .3, 1.15), (-.32, .55, 1.05), (-.26, .75, 1.17), (.3, .3, 1.15), (.32, .55, 1.05), (.26, .75, 1.17), (-.16, .45, 1.32), (.14, .65, 1.31)):
                bola(b, (x, y, z), .045, pai=R, seg=10)
        s.luz = luz("POINT", (0, -.55, .03), 5 * fogo, (1, .4, .05), .15, pai=C) if fogo else None; s.en = 5 * fogo

    def olhos(s, t, abre=1, brasa=1):
        for o in s.olho: o.scale = (1, 1, max(.06, abre))
        if s.luz: s.luz.data.energy = s.en * brasa * (1 + .15 * sin(t * 13))
        next(x for x in s.mo.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = .3 + .9 * min(1.3, brasa)

    def passo(s, fase, amp=.35):
        for i, a in enumerate(s.pernas): a.rotation_euler.x = amp * sin(fase + (0 if i in (0, 3) else pi))


def fotografa(loc=(0, 0, 0), giro=0):
    g = Gente(loc, giro, 1.4, pele=(.24, .11, .055), roupa=(.04, .3, .3), calca=(.22, .15, .07), cabeca=.76, descalco=False, nome="fot"); g.orelhas()
    c = mat("fotcab", (.025, .012, .008), .6); bola(c, (0, .06, .11), (.405, .37, .32), pai=g.cab, seg=40); bola(c, (0, .36, .27), .17, pai=g.cab)
    bola(mat("faixa", (.9, .3, .04), .7), (0, .0, .27), (.335, .3, .07), (-.2, 0, 0), g.cab)
    return g


def maquina_foto(g):
    """Camera presa no corpo; segurar(q) leva as maos ate o rosto."""
    e = vazio((0, -.34, .45), g.corpo); m = mat("camcorpo", (.025, .025, .03), .35); caixa(m, (0, 0, 0), (.27, .11, .17), pai=e)
    disco(m, (0, -.1, 0), (.065, .065, .1), (pi / 2, 0, 0), e); bola(mat("lente", (.03, .1, .2), .05, emis=.1), (0, -.15, 0), (.05, .015, .05), pai=e)
    fl = bola(mat("flash", (1, .97, .9), .3, emis=1.5), (.09, -.07, .1), .001, pai=e); l = luz("POINT", (0, -.4, .1), 0, (1, .97, .92), .1, pai=e)
    def segurar(q=1, flash=0):
        e.location.z = .38 + .34 * q
        for i, k in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.75 - .75 * q, -k * .05, 0); g.cotov[i].rotation_euler = (-1.5 - .35 * q, 0, -k * .8)
        fl.scale = (.05 * flash + .0001,) * 3; l.data.energy = 90 * flash
    segurar(0); return segurar


def noite_mata(semente, forca=1.5):
    mata(semente, LIVRE, nev=((.015, .045, .085), .045), forca=forca)
    luz("AREA", (2.5, 3, 4), 190, AZUL, 2, (0, 0, 1.3)); luz("AREA", (-2, -3, 2.6), 45, (.65, .78, 1), 2, (0, 0, 1.4))


def rio(semente, hora="manha"):
    chao((.08, .055, .025), (.06, .13, .03)); NEVOA.update(cor=(.3, .25, .24), k=.028); ceu(hora, .9); r = random.Random(semente)
    co = mat("copario", (.025, .09, .03), .9, bump=1, escala=3, cor2=(.07, .17, .045))
    for i in range(12):
        x = -7 + i * 1.3 + r.uniform(-.4, .4); y = r.uniform(7.5, 10); arvore(x, y, .22, 4, r, False)
        for _ in range(4): bola(co, (x + r.uniform(-.8, .8), y + r.uniform(-.4, .4), 3.4 + r.uniform(-.8, .8)), r.uniform(.7, 1.1), seg=16)
    for x, y in ((-2.2, 1.5), (2.3, 2.2), (-2.6, 4), (2.8, 4.8), (-1.7, -1), (1.9, -.6)): moita(x, y, .8, r, "v2")
    return r


# ------------------------------------------------------------ planos
def nasceu(D):
    noite_mata(3); v = Veado(); an = particulas("brasa", 35, (-1, 1, -1.4, .6, 1, 2.8)); k = Camera(62, v.cab, 2.0)
    def anim(t, u):
        a = suave(.08, .3, t); v.olhos(t, a, a * (1 + .5 * math.exp(-((t - .45) / .2) ** 2))); v.pesc.rotation_euler = (.1 * (1 - suave(0, .5, t)), 0, .05 * sin(t * 2)); an(t)
        k.solta((.05, mix(-3.5, -2.9, u), 1.9), (0, -.3, 1.94), t)
    return anim


def veado(D):
    noite_mata(5); agua((0, -1.6, .06), (7, 4.4)); v = Veado((0, .5, .05), .45); ceu_lua((.2, 5.5, 3.6), .35); facho((1.6, 3, 5), (0, .4, .3), .1, 1.0, (.6, .75, 1), .25); an = particulas("brasa", 50, (-1.4, 1.4, -1, 1.5, .2, 2.6)); k = Camera(38, v.cab, 2.8)
    def anim(t, u):
        an(t); v.olhos(t); v.pesc.rotation_euler = (0, 0, -.35 * suave(.25, .7, u))
        k.solta((.2, mix(-5.6, -4.8, u), mix(1.7, 1.45, u)), (.1, .3, 1.2), t)
    return anim


def filhote(D):
    r = rio(9, "tarde"); v = Veado((-.55, .6, 0), .55); f = Veado((.55, -.35, 0), -.5, .55, False, 0, "fil", (.45, .2, .07), True); luz("AREA", (-1, -3.5, 2.8), 60, (1, .75, .55), 2, (0, 0, 1)); an = particulas("polen", 50); k = Camera(42, f.cab, 2.6)
    def anim(t, u):
        an(t); v.olhos(t, 1, .6); f.olhos(t, 1, .3); q = suave(.05, .5, u); v.pesc.rotation_euler = (.55 * q, 0, .35 * q); f.pesc.rotation_euler = (-.15 * q, 0, -.1 * sin(t * 3)); f.passo(t * 5, .1 * (1 - q))
        k.solta((.2, mix(-5.4, -4.6, u), 1.6), (0, 0, 1.15), t)
    return anim


def perdido(D):
    noite_mata(13, 1.0); h = homem((0, 0, 0)); ac = olhos_no_escuro(random.Random(4), [(-.75, .5, 2.35), (.8, .7, 1.4), (-.7, .9, 1.15), (.75, .4, 2.5), (.1, 1.0, 2.85), (-.9, .2, 1.75)], (1, .35, .02)); an = particulas("brasa", 30); k = Camera(38, h.cab, 2.4)
    def anim(t, u):
        an(t); ac(suave(0, .8, u), t); h.raiz.rotation_euler.z = 1.1 * sin(t * 2.6); h.andar(t * 7, .35, .5); h.olhar(sin(t * 8), .3 * sin(t * 5), susto=1); h.falar(.06, .05)
        k.mira((.1, mix(-4.2, -3.6, u), 2.0), (0, 0, 1.55), .22 * sin(t * 2.2))
    return anim


def moca(D):
    rio(17); agua((0, .2, .07), (9, 3.4)); g = fotografa((1.7, -2.0, 0), -.3); seg = maquina_foto(g); v = Veado((-.7, 2.4, 0), .5, .9); luz("AREA", (-1.5, -4, 3), 80, (1, .85, .7), 2.2, (0, -1, 1.4)); an = particulas("polen", 45); k = Camera(32, None)
    def anim(t, u):
        an(t); v.olhos(t, 1, .5); q = suave(0, .8, u); g.raiz.location.x = mix(1.6, .38, q); g.raiz.location.y = -2.0
        if q < 1: g.andar(t * 9, .55, 0)
        seg(0); g.olhar(-.7, .2, susto=.3); g.falar(.06, .012, True); k.solta((.1, -7.0, 2.4), (0, 0, 1.2), t)
    return anim


def olhos(D):
    noite_mata(19, .8); v = Veado(); g = fotografa((.95, -1.0, 0), pi * .8); an = particulas("brasa", 80, (-1.2, 1.2, -1, .6, .6, 3)); k = Camera(55, v.cab, 2.2); extra = luz("POINT", (0, -1.1, 1.9), 0, (1, .3, .03), .3)
    def anim(t, u):
        an(t); q = suave(.15, .45, u); v.olhos(t, 1 + .3 * q, .6 + .7 * q); extra.data.energy = 40 * q * (1 + .2 * sin(t * 15)); v.pesc.rotation_euler.x = .18 * q; g.falar(.05, .01)
        k.solta((-.25, mix(-3.9, -3.0, suave(0, .6, u)), 1.75), (.05, -.3, 1.92), t, .012 + .025 * q)
    return anim


def sorri(D):
    rio(23); g = fotografa((0, 0, 0)); seg = maquina_foto(g); luz("AREA", (-1.4, -3, 2.6), 60, (1, .82, .65), 1.8, (0, 0, 1.6)); an = particulas("polen", 35); k = Camera(52, g.cab, 2.2)
    def anim(t, u):
        an(t); seg(0); q = suave(.32, .45, u); g.olhar(0, 0, abre=.8 if q < .5 else 1, susto=.3 * q); g.falar(.06, .01 + .03 * abs(sin(t * 8)) * q, q < .5); g.cab.rotation_euler = (.12 * q, .1 * (1 - q), 0)
        k.solta((.1, mix(-3.4, -2.8, u), 1.9), (0, 0, mix(1.75, 1.85, u)), t)
    return anim


def maquinas(D):
    chao((.16, .08, .03), (.2, .11, .04)); NEVOA.update(cor=(.34, .16, .08), k=.03); ceu("tarde", .9); r = random.Random(5)
    am = mat("maqam", (.85, .45, .01), .45); fe = mat("maqferro", (.04, .035, .035), .5); L = []
    for x, y, e in ((-1.6, 3.2, 1.0), (1.8, 5, 1.1), (-.2, 7.5, 1.2)):
        b = vazio((x, y, 0)); b.scale = (e,) * 3; L.append(b); caixa(fe, (0, 0, .25), (1.5, 1.0, .45), pai=b); caixa(am, (.1, 0, .85), (1.2, .85, .7), pai=b); caixa(am, (.35, 0, 1.5), (.6, .7, .65), pai=b); caixa(fe, (.35, -.36, 1.52), (.46, .03, .45), pai=b)
        tubo(am, [(-.35, -.3, 1.0), (-.9, -.5, 2.0), (-1.4, -.7, .85)], [.14, .12, .09], b); caixa(fe, (-1.45, -.73, .6), (.5, .5, .35), (0, .5, 0), b)
        for k_ in (-.55, 0, .55): disco(fe, (k_, -.52, .22), (.22, .22, .12), (pi / 2, 0, 0), b)
    toco = mat("tocoma", (.15, .08, .035), .9, bump=1, escala=8)
    for i in range(9): x, y = r.uniform(-2.5, 2.5), r.uniform(-1, 2.2); disco(toco, (x, y, .12), (.17, .17, .3), pai=None)
    luz("AREA", (-2, -3, 3), 90, (1, .7, .45), 2.5, (0, 3, 1)); an = particulas("poeira", 110, (-3, 3, -2, 5, 0, 3)); k = Camera(34, None)
    def anim(t, u):
        an(t)
        for i, b in enumerate(L): b.location.y = (3.2, 5, 7.5)[i] - t * .35; b.location.z = .025 * sin(t * 23 + i)
        k.solta((.1, mix(-4.4, -3.7, u), mix(1.0, 1.25, u)), (0, 3, 1.25), t, .025)
    return anim


def foto(D):
    rio(29); g = fotografa((0, 0, 0), .15); seg = maquina_foto(g); luz("AREA", (-1.6, -3, 2.6), 60, (1, .84, .66), 1.8, (0, 0, 1.4)); an = particulas("polen", 35); k = Camera(46, g.cab, 2.6)
    def anim(t, u):
        an(t); q = suave(0, .35, u); seg(q); g.olhar(0, 0); g.falar(.06, .015, True); g.cab.rotation_euler = (0, .1 * q, 0)
        k.solta((.25, mix(-3.9, -3.4, u), 1.8), (0, 0, 1.55), t)
    return anim


def povo(i, loc, giro):
    g = Gente(loc, giro, (1.35, 1.1, 1.42, 1.25)[i % 4], pele=((.46, .23, .12), (.2, .09, .045), (.55, .32, .2), (.3, .14, .07))[i % 4], roupa=((.7, .08, .06), (.85, .5, .03), (.45, .12, .6), (.05, .25, .65))[i % 4],
              calca=(.05, .07, .14), cabeca=.8, descalco=False, nome=f"povo{i}"); g.orelhas(); g.cachos(((.02, .012, .008), (.14, .06, .015))[i % 2], i + 2)
    return g, maquina_foto(g)


def olhando(g, alvo):
    p = g.raiz.location; return math.atan2(alvo[0] - p.x, -(alvo[1] - p.y))


def multidao(pos, alvo):
    L = []
    for i, p in enumerate(pos):
        g, seg = povo(i, p, 0); g.raiz.rotation_euler.z = olhando(g, alvo); L.append((g, seg))
    def anda(t):
        for i, (g, seg) in enumerate(L): seg(1, 1 if (t * 1.7 + i * .37) % 1 < .12 else 0); g.falar(.06, .02 + .03 * abs(sin(t * 8 + i))); g.olhar(0, 0, susto=.5); g.raiz.location.z = .06 * abs(sin(t * 7 + i * 1.6))
    return anda


def mundo(D):
    noite_mata(31, 1.2); v = Veado((0, 1.4, 0)); an_p = multidao([(-1.15, -.3, 0), (1.2, -.2, 0), (-.8, -1.3, 0), (.95, -1.4, 0), (-1.8, .8, 0), (1.8, 1.0, 0)], (0, 1.4)); facho((-2.4, -.5, 3), (0, 1.2, 1.4), .06, .6, (1, .95, .85), .25); an = particulas("faisca", 30); k = Camera(34, v.cab, 3.2)
    def anim(t, u):
        an(t); an_p(t); v.olhos(t, 1, .8); v.pesc.rotation_euler.z = .5 * sin(t * 5)
        k.solta((0, mix(-6.0, -6.8, u), mix(2.9, 3.4, u)), (0, .4, 1.4), t, .02)
    return anim


def voto_a(D):
    rio(37, "dia"); agua((0, -2.4, .07), (9, 3)); v = Veado((0, .5, 0), .3); an_p = multidao([(-1.4, -.2, 0), (1.45, 0, 0), (-1.7, 1.4, 0), (1.75, 1.6, 0)], (0, .3)); luz("AREA", (-1, -3.5, 3), 60, (1, .92, .8), 2, (0, 0, 1.3)); an = particulas("polen", 50); k = Camera(36, v.cab, 3)
    def anim(t, u):
        an(t); an_p(t); v.olhos(t, .55, .3); q = suave(0, .3, u); v.pesc.rotation_euler = (-.15 * q, .18 * q * sin(t * 1.5), -.2 * q)
        k.solta((mix(-.5, .4, u), mix(-6.4, -5.6, u), 2.1), (0, .2, 1.35), t)
    return anim


def voto_b(D):
    noite_mata(41, .9); v = Veado((0, .2, 0), .2); am = mat("farol", (1, .75, .3), .3, emis=1.4, nevoa=False)
    for x in (-1.9, -1.35, 1.4, 1.95): bola(am, (x, 7, 1.5), .11, seg=16); facho((x, 7, 1.5), (x * .5, 1.5, .8), .1, .7, (1, .7, .3), .2)
    an = particulas("brasa", 60, (-1.5, 1.5, -1, 2, .2, 2.8)); k = Camera(38, v.cab, 2.2)
    def anim(t, u):
        an(t); q = suave(.12, .6, u); v.raiz.location.y = .2 + 1.5 * q; v.raiz.rotation_euler.z = .2 + .9 * suave(.05, .25, u) * (1 - suave(.6, .8, u)); v.passo(t * 6, .3 * q * (1 - suave(.6, .7, u)))
        volta = suave(.68, .88, u); v.pesc.rotation_euler.z = -.3 * volta; v.olhos(t, 1 - .5 * suave(.9, 1, u), 1)
        k.solta((.1, mix(-4.6, -4.2, u), 1.7), (0, .6, 1.4), t)
    return anim


CENAS = dict(nasceu=nasceu, veado=veado, filhote=filhote, perdido=perdido, moca=moca, olhos=olhos, sorri=sorri, maquinas=maquinas, foto=foto, mundo=mundo, voto_a=voto_a, voto_b=voto_b)
