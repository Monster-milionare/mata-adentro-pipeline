"""Voce nasceu como o Lobisomem: quintal de vila, lua cheia e amanhecer."""
from pecas import *

PELO = (.16, .085, .045)


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][n] - .06
    def ini(i): return F[i]["ini"] - .05
    c = [("nasceu", 0), ("setimo", ini("sina")), ("orelhas", w("sina", "primeiro")), ("corre", ini("corre")), ("canta", w("corre", "só")),
         ("irma", ini("irma")), ("rosna", w("irma", "você")), ("busca", ini("busca")), ("sol", ini("galo")), ("rouco", w("galo", "nada") - .5), ("mae", ini("mae")), ("voto", ini("voto"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas
def lobo(loc=(0, 0, 0), giro=0, esc=1.3):
    g = Gente(loc, giro, esc, pele=PELO, roupa=PELO, calca=(.06, .09, .2), cabeca=.95, iris=(.95, .6, .03), brilho=.6, nome="lob", manga=False, sobr=(.03, .015, .008))
    C = g.cab; p = g.pele; cl = mat("lobclaro", (.42, .27, .15), .8, bump=.6, escala=40); pre = mat("preto", (.004,) * 3, .1); R = random.Random(4)
    bola(cl, (0, -.36, -.13), (.17, .21, .11), pai=C); bola(pre, (0, -.565, -.09), (.065, .045, .045), pai=C)
    g.boca.location = (0, -.53, -.19); g.sor.location = (0, -.25, -.01)
    for k in (-1, 1): gota(cl, (k * .055, -.52, -.165), (.018, .014, .06), (pi, 0, 0), C)
    for k in (-1, 1):
        e = vazio((k * .24, .02, .25), C); e.rotation_euler = (0, k * .42, 0)
        gota(p, (0, 0, 0), (.14, .08, .38), pai=e); gota(mat("orelhad", (.5, .2, .14), .8), (0, -.055, .03), (.075, .035, .25), pai=e)
    for i in range(150):
        a = R.uniform(0, 2 * pi); z = R.uniform(-.75, 1); q = math.sqrt(1 - z * z); v = Vector((q * cos(a), q * sin(a), z))
        if v.y < -.3 and z < .7: continue
        d = (v + Vector((0, .5, -.15))).normalized(); gota(p, (v.x * .34, v.y * .31, v.z * .33), (.06, .05, R.uniform(.1, .19)), d.to_track_quat("Z", "Y").to_euler(), C)
    for i in range(60):
        a = R.uniform(0, 2 * pi); z = R.uniform(.05, .45); v = Vector((cos(a) * .18, sin(a) * .16, z))
        gota(p, v, (.045, .04, R.uniform(.09, .15)), Vector((cos(a) * .6, sin(a) * .6, -.8)).to_track_quat("Z", "Y").to_euler(), g.corpo)
    g.rabo = vazio((0, .14, .55), g.raiz)
    tubo(p, [(0, 0, 0), (0, .3, .02), (0, .46, .24), (0, .46, .5)], [.07, .13, .11, .015], g.rabo)
    return g


def abana(g, t, v=9, a=.5): g.rabo.rotation_euler = (0, a * sin(t * v), a * sin(t * v))


def irma(loc, giro=0, esc=.95):
    g = Gente(loc, giro, esc, pele=(.45, .23, .12), roupa=(.05, .35, .4), calca=(.05, .25, .3), nome="irm"); g.orelhas(); g.cachos((.04, .015, .008), 5)
    bola(mat("fitar", (.8, .05, .08), .6), (.22, -.12, .37), (.1, .05, .06), pai=g.cab); return g


def galo(loc, giro=0, esc=1):
    e = vazio(loc); e.rotation_euler = (0, 0, giro); e.scale = (esc,) * 3; b = mat("galob", (.75, .3, .05), .7, bump=.5, escala=30); v = mat("galov", (.75, .02, .02), .5); am = mat("galoa", (.95, .55, .03), .4); pre = mat("preto", (.004,) * 3, .1)
    bola(b, (0, .04, .34), (.2, .28, .21), pai=e); tubo(b, [(0, -.1, .4), (0, -.17, .56), (0, -.18, .66)], [.12, .08, .07], e)
    c = vazio((0, -.18, .68), e); bola(b, (0, 0, 0), .11, pai=c)
    for i in range(3): bola(v, (0, -.05 + i * .06, .12 - abs(i - 1) * .02), (.022, .04, .055), pai=c, seg=14)
    bola(v, (0, -.09, -.1), (.025, .025, .06), pai=c, seg=12)
    for k in (-1, 1): bola(mat("branco", (.92, .9, .86), .18), (k * .075, -.065, .025), .036, pai=c, seg=14); bola(pre, (k * .09, -.092, .025), .018, pai=c, seg=10)
    sup = gota(am, (0, -.09, 0), (.045, .03, .14), (pi / 2, 0, 0), c); inf = gota(am, (0, -.085, -.035), (.035, .022, .11), (pi / 2, 0, 0), c)
    for i in range(7): folha(mat("galorabo", (.015, .08, .09), .35), (0, .25, .4), (.5, .5, .7), (1.3 - i * .1, 0, (i - 3) * .17), e)
    for k in (-1, 1):
        tubo(am, [(k * .08, .02, .2), (k * .08, .02, 0)], [.022, .018], e)
        for d in (-.05, 0, .05): tubo(am, [(k * .08, .02, .012), (k * .08 + d, -.09, .012)], [.014, .008], e, 2)
    def canto(a, inclina=0):
        sup.rotation_euler.x = pi / 2 - a * .35; inf.rotation_euler.x = pi / 2 + a * .7; e.rotation_euler.x = inclina
    return e, canto


def cerca(y=2.6, x0=-4, x1=4, h=.9):
    m = mat("cercam", (.2, .11, .05), .9, bump=.8, escala=8)
    for i in range(int((x1 - x0) / .5) + 1): caixa(m, (x0 + i * .5, y, h / 2), (.1, .08, h))
    for z in (h * .4, h * .8): caixa(m, ((x0 + x1) / 2, y + .06, z), (x1 - x0, .05, .08))


def casa(x, y):
    par = mat("parede", (.55, .42, .26), .9, bump=.4, escala=12); tel = mat("telha", (.3, .06, .03), .8, bump=.6, escala=10)
    caixa(par, (x, y, 1.4), (3.4, 1, 2.8))
    for k in (-1, 1): caixa(tel, (x + k * .95, y - .1, 3.15), (2.2, 1.5, .14), (0, k * .42, 0))
    caixa(mat("vao", (1, .6, .2), .8, emis=.55), (x, y - .5, 1.05), (1.15, .06, 2.1))
    caixa(mat("janela", (1, .65, .2), .5, emis=.7), (x + 1.15, y - .52, 1.6), (.6, .04, .6))


def graveto(pai=None, loc=(0, 0, 0)):
    e = vazio(loc, pai); m = mat("gravm", (.3, .17, .07), .9, bump=.8, escala=20)
    tubo(m, [(-.34, 0, 0), (0, 0, .03), (.34, 0, -.01)], [.035, .04, .03], e); tubo(m, [(.08, 0, .02), (.18, 0, .14)], [.022, .012], e); return e


def noite(sem, lua=(-3, 30, 12), livre=1.4):
    campo(sem, livre, nev=((.02, .04, .09), .03), tufos=380)
    if lua: ceu_lua(lua, 1.9, f=1.1)


def manha(sem, livre=1.4):
    campo(sem, livre, nev=((.7, .32, .18), .014), forca=.9, estrelas=False, tufos=380); ceu_lua((3.5, 30, 6), 2.4, (1, .65, .2), 1.3)


def tres(alvo, en=1.0, frio=LUA, quente=QUENTE):
    x, y, z = alvo
    luz("AREA", (x + 2.2, y + 2.5, z + 2.2), 190 * en, frio, 1.8, alvo); luz("AREA", (x - 1.8, y - 2.8, z + .9), 45 * en, (.6, .72, 1), 1.6, alvo); luz("AREA", (x + 1.4, y - 2.4, z + .2), 28 * en, quente, 1.2, alvo)


# ------------------------------------------------------------ planos
def nasceu(D):
    noite(3, (-1.5, 30, 9.5)); g = lobo(); tres((0, 0, 1.75)); k = Camera(52, g.cab, 2)
    def anim(t, u):
        a = suave(.05, .35, t); g.olhar(0, 0, abre=.1 + .9 * a, raiva=.55 * (1 - suave(1, 1.5, t)), susto=.4 * suave(1, 1.5, t)); g.falar(.08, .02 + .05 * suave(.3, .6, t) * (1 - suave(1.1, 1.4, t)))
        g.cab.rotation_euler = (-.05, .12 * suave(.9, 1.4, t), 0); abana(g, t); k.solta((.15, mix(-3.5, -3.0, u), 1.75), (0, 0, 1.76), t)
    return anim


def setimo(D):
    noite(9, (2.5, 30, 11), 2.2); cerca(2.4)
    m = Gente((0, -.5, 0), 0, 1.05, roupa=(.75, .5, .06), nome="men"); m.orelhas(); m.cachos()
    cores = [(.6, .08, .1), (.1, .35, .1), (.5, .2, .55), (.8, .35, .05), (.05, .2, .55), (.65, .5, .5)]; I = []
    for i, c in enumerate(cores):
        g = Gente(((-1.35, -.92, -.48, .48, .92, 1.35)[i], (.1, .8, 1.5, 1.5, .8, .1)[i], 0), 0, .9 + .07 * ((i * 3) % 5), roupa=c, calca=c, nome=f"ir{i}"); g.orelhas(); g.cachos((.03, .012, .006), i + 2); I.append(g)
    tres((0, .2, 1.2), 1.3); k = Camera(30, m.cab, 3)
    def anim(t, u):
        for i, g in enumerate(I): g.olhar((-1 if i > 2 else 1) * suave(.15, .4, u), -.3); g.falar(.05, .014, sorriso=i % 2 == 0); g.cab.rotation_euler.y = .08 * sin(t * 2 + i)
        m.olhar(sin(t * 3) * suave(.4, .6, u), .2, susto=.6); m.falar(.035, .025); k.solta((0, mix(-5.2, -4.6, u), 1.6), (0, .2, 1.05), t)
    return anim


def orelhas(D):
    noite(11, None); g = Gente((0, 0, 0), 0, 1.15, roupa=(.75, .5, .06), nome="men2"); g.orelhas(); g.cachos(); O = []
    for s in (-1, 1):
        e = vazio((s * .25, -.03, .28), g.cab); e.rotation_euler = (0, s * .45, 0); gota(mat("lobpelo", PELO, .8), (0, 0, 0), (.14, .08, .45), pai=e); gota(mat("orelhad", (.5, .2, .14), .8), (0, -.055, .03), (.075, .035, .3), pai=e); O.append(e)
    tres((0, 0, 1.55)); luz("AREA", (-2.5, .5, 2.5), 90, (.4, 1, .75), 1.2, (0, 0, 1.6)); k = Camera(48, g.cab, 2.4)
    def anim(t, u):
        a = suave(.15, .4, u); b = a + .18 * sin(a * pi)
        for e in O: e.scale = (max(.001, b),) * 3
        v = suave(.35, .5, u); g.olhar(sin(t * 5) * v, v * .8, susto=v); g.falar(.03 + .02 * v, .012 + .03 * v); k.solta((.1, mix(-3.4, -3.1, u), 1.6), (0, 0, 1.64), t)
    return anim


def corre(D):
    noite(21, (-2.5, 30, 11), 2.6); g = lobo((0, 0, 0), pi / 2 - .5, 1.15); tres((0, 0, 1.2), 1.4); k = Camera(32, None)
    t_ = mat("trilha", (.22, .14, .08), .95, bump=.8, escala=10)
    bola(t_, (0, 0, -.02), (7, .7, .05)); bola(t_, (0, 1, -.02), (.7, 7, .05))
    def anim(t, u):
        x = mix(-1.2, 1.0, u); f = t * 11; g.raiz.location = (x, 0, .14 * abs(sin(f))); g.andar(f, .85, .9); g.corpo.rotation_euler.x = .32; g.cab.rotation_euler = (-.25, 0, -.35)
        g.olhar(-.4, 0, raiva=.2); g.falar(.07, .045); abana(g, t, 11, .25); k.solta((.1, -5.2, 1.3), (x * .45, 0, 1.15), t)
    return anim


def canta(D):
    manha(23); cerca(.2, -3, 3, 1.0); c, canto = galo((0, .18, 1.0), .5, 1.15); tres((0, 0, 1.6), .8, (1, .6, .3)); k = Camera(55, c, 2.2)
    def anim(t, u):
        a = suave(.4, .55, u); canto(a * (.7 + .3 * sin(t * 25)), -.4 * a); c.location.z = 1.02 + .02 * sin(t * 6); k.solta((.2, mix(-3.3, -3.0, u), 1.6), (0, 0, 1.52), t)
    return anim


def irma_(D):
    noite(31, (2, 30, 10)); cerca(2.8); g = irma((0, 0, 0)); gr = graveto(g.raiz, (.34, -.2, .65)); gr.rotation_euler = (0, -1.1, 0)
    l = lobo((-.9, 2, 0), .25, 1.2); tres((0, 0, 1.2), 1.1); lanterna(g.maos[0], (0, -.05, -.2), 14); k = Camera(38, g.cab, 2.2)
    def anim(t, u):
        anda = 1 - suave(.65, .75, u); g.raiz.location = (.25, mix(.8, -.1, suave(0, .75, u)), 0); g.andar(t * 7, .35 * anda, .2 * anda); g.bracos[0].rotation_euler.x = -.7
        g.olhar(.3 * sin(t * 2), 0); g.falar(.05, .015, sorriso=True); l.olhar(.5, 0, raiva=.4); abana(l, t, 3, .2); k.solta((.3, mix(-3.8, -3.3, u), 1.4), (0, .2, 1.15), t)
    return anim


def rosna(D):
    noite(33, (-2.5, 30, 11)); cerca(3); l = lobo((-.6, 0, 0), .55, 1.2); g = irma((.75, -.1, 0), -.7); gr = graveto(); tres((0, 0, 1.3), 1.2); k = Camera(33, l.cab, 3.5)
    def anim(t, u):
        r = 1 - suave(.45, .6, u); l.olhar(.2 + .5 * suave(.7, .85, u), .6 * suave(.7, .9, u), raiva=r, susto=.7 * (1 - r)); l.falar(.1, .02 + .04 * r); l.raiz.location.x = -.6 + .025 * sin(t * 40) * r; l.corpo.rotation_euler.x = .2 * r
        g.olhar(.3, 0); g.falar(.05, .016, sorriso=True); g.bracos[1].rotation_euler = (mix(mix(-.5, -2.9, suave(.55, .68, u)), -1.2, suave(.68, .8, u)), -.18, 0)
        v = suave(.72, 1, u)
        if u < .72: bpy.context.view_layer.update(); gr.location = g.maos[1].matrix_world.translation
        else: gr.location = (mix(.7, 2.4, v), -.3, mix(1.6, 1.8, v) + .9 * sin(v * pi))
        gr.rotation_euler = (0, t * 9 * (u > .72), 0); abana(l, t, 4 + 10 * (1 - r), .2 + .4 * (1 - r)); k.solta((.1, -4.6, 1.4), (.05, 0, 1.25), t)
    return anim


def busca(D):
    noite(37, (2.5, 30, 11)); cerca(3.2); l = lobo((0, 1, 0), 0, 1.2); graveto(l.cab, (0, -.57, -.22)); g = irma((1.05, .6, 0), -.4); tres((0, -.2, 1.3), 1.2); k = Camera(36, l.cab, 2.4)
    def anim(t, u):
        v = (u * 3) % 1 if u < .92 else 1; l.raiz.location = (-.15, mix(1.9, -.25, suave(0, .75, v)), .13 * abs(sin(t * 12))); l.andar(t * 12, .6, .4); l.olhar(0, 0, susto=.5); l.falar(.09, .03); l.cab.rotation_euler = (0, .12 * sin(t * 5), 0); abana(l, t, 14, .7)
        g.olhar(-.6, 0); g.falar(.06, .03, sorriso=True); g.corpo.location.z = .5 + .03 * abs(sin(t * 8)); k.solta((.2, -4.0, 1.55), (.15, 0, 1.3), t)
    return anim


def sol(D):
    manha(41); cerca(1.6); c, canto = galo((1.0, 1.58, .9), .3, 1.15); l = lobo((-.55, .2, 0), .25, 1.15); g = irma((.35, -.1, 0), -.15, .9); tres((0, 0, 1.2), 1.1, (1, .62, .3), (1, .7, .4)); k = Camera(38, None)
    def anim(t, u):
        a = suave(.35, .55, u); l.olhar(.8 * a, .5 * a, susto=.4); l.falar(.06, .02); l.cab.rotation_euler.z = .45 * a; g.olhar(.7 * a, .4 * a); g.falar(.04, .015); g.cab.rotation_euler.z = .5 * a
        b = suave(.6, .72, u); canto(b, -.4 * b); abana(l, t, 3, .2); k.solta((0, mix(-5.4, -4.7, u), 1.7), (0, .4, 1.25), t)
    return anim


def rouco(D):
    manha(43); cerca(.2, -3, 3, 1.0); c, canto = galo((0, .18, 1.0), -.25, 1.15); tres((0, 0, 1.6), .8, (1, .65, .35)); k = Camera(70, c, 2.2)
    def anim(t, u):
        a = suave(.05, .2, u) * (1 - suave(.4, .5, u)) + suave(.6, .7, u) * (1 - suave(.85, .95, u)); canto(a, -.4 * a + .3 * suave(.9, 1, u)); c.rotation_euler.z = -.25 + .05 * sin(t * 30) * a
        k.solta((.1, mix(-3.4, -3.1, u), 1.65), (0, -.05, 1.6), t)
    return anim


def mae(D):
    manha(47, 2.4); casa(.75, 2.2); m = Gente((.75, 1.4, 0), 0, 1.4, pele=(.45, .23, .12), roupa=(.35, .06, .2), calca=(.35, .06, .2), cabeca=.75, nome="mae", descalco=False); m.orelhas()
    cab = mat("maecab", (.05, .025, .012), .7); bola(cab, (0, .07, .12), (.4, .36, .32), pai=m.cab); bola(cab, (0, .1, .46), .17, pai=m.cab)
    tubo(mat("saia", (.35, .06, .2), .9), [(0, 0, .08), (0, 0, -.32)], [.2, .34], m.corpo, 10)
    tg = vazio((0, -.42, .12), m.corpo); bola(mat("tigela", (.1, .3, .7), .25), (0, 0, 0), (.2, .2, .1), pai=tg); bola(mat("racao", (.3, .12, .04), .9, bump=1, escala=30), (0, 0, .07), (.16, .16, .06), pai=tg)
    l = lobo((-.75, -.1, 0), .7, .9); tres((0, .3, 1.5), .9, (1, .7, .45), (1, .75, .5)); k = Camera(34, m.cab, 3)
    def anim(t, u):
        for i, s in enumerate((-1, 1)): m.bracos[i].rotation_euler = (-.75, -s * .05, 0); m.cotov[i].rotation_euler = (-.9, 0, -s * .3)
        a = suave(.25, .45, u); m.olhar(-.7 * a, -.6 * a, susto=.5 * suave(.5, .65, u)); m.falar(.05, .012 + .022 * abs(sin(t * 11)) * suave(.35, .45, u)); m.cab.rotation_euler = (.12 * a, 0, -.2 * a)
        l.olhar(.5, .5, susto=.6); l.falar(.05, .015); abana(l, t, 5, .3); k.solta((-.1, mix(-5.0, -4.4, u), 1.75), (0, .4, 1.45), t)
    return anim


def voto(D):
    manha(53); cerca(2.6); l = lobo((0, 0, 0), -.45, 1.25); g = irma((1.0, .9, 0), -.3, .9); tres((0, 0, 1.5), 1.0, (1, .65, .35), (1, .72, .45)); k = Camera(38, l.cab, 2)
    def anim(t, u):
        v = suave(.45, .65, u); abana(l, t, 15, .85); l.cab.rotation_euler = (0, .22 * sin(t * 1.6), .43); l.olhar(-.7 * (1 - v), 0, susto=.5); l.falar(.08, .03 + .02 * sin(t * 12))
        g.olhar(-.5, 0); g.falar(.05, .02, sorriso=True); k.solta((.1, mix(-4.4, -3.5, suave(0, 1, u)), 1.6), (.05, 0, 1.42), t)
    return anim


CENAS = dict(nasceu=nasceu, setimo=setimo, orelhas=orelhas, corre=corre, canta=canta, irma=irma_, rosna=rosna, busca=busca, sol=sol, rouco=rouco, mae=mae, voto=voto)
