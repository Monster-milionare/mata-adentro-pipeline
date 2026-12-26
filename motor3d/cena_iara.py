"""Voce nasceu como a Iara: 13 planos no rio."""
from pecas import *

SOL = (1, .55, .25); FRIO = (.45, .65, 1)


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][n] - .06
    def ini(i): return F[i]["ini"] - .05
    c = [("nasceu", 0), ("cauda", ini("peixe")), ("canto", w("peixe", "e")), ("mergulho", ini("regra")), ("canoa", ini("canoa")), ("canta", w("canoa", "você")),
         ("nada", ini("nada")), ("surdo", ini("alto")), ("queda", ini("queda")), ("rosto", ini("rosto")), ("um", ini("voto")), ("dois", w("voto", "dois")), ("qual", w("voto", "qual"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas
def ceu(cor, forca=1.0, k=.02):
    NEVOA.update(cor=cor, k=k); w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True
    bg = next(q for q in w.node_tree.nodes if q.type == "BACKGROUND"); bg.inputs[0].default_value = (*cor, 1); bg.inputs[1].default_value = forca


def rio(cor=(.32, .13, .09), semente=1):
    ceu(cor); R = random.Random(semente)
    caixa(mat("agua", (.012, .06, .07), .12, bump=.25, escala=2.2, spec=.6), (0, 10, -.3), (40, 46, .6))
    m = mat("mata_longe", (.012, .045, .025), .9, bump=1, escala=3, cor2=(.035, .09, .035))
    for k in (-1, 1):
        for i in range(26): bola(m, (k * R.uniform(4.6, 7), -2 + i * .9, R.uniform(0, 1.1)), R.uniform(.8, 1.6), seg=16)
    for i in range(18): bola(m, (-9 + i * 1.1, 22 + R.uniform(-1, 1), R.uniform(0, .9)), R.uniform(1.2, 2.2), seg=16)


def ondas(x, y, n=4, r0=.45):
    m = mat("onda", (.6, .75, .8), .2, emis=.3); L = []
    for i in range(n):
        o = tubo(m, [(cos(a * pi / 12), sin(a * pi / 12), 0) for a in range(26)], [1] * 26, res=2); o.location = (x, y, .012); L.append(o)
    def anda(t):
        for i, o in enumerate(L): q = (t * .45 + i / n) % 1; r = r0 + q * 1.5; o.scale = (r, r, r); o.data.bevel_depth = .012 * max(.05, 1 - q) / r
    return anda


def iara(loc, giro=0, esc=1):
    g = Gente(loc, giro, esc, pele=(.43, .2, .1), roupa=(.02, .2, .16), calca=(.02, .2, .16), iris=(.02, .5, .42), brilho=.5, nome="iara", manga=False, sobr=(.012, .012, .01))
    g.orelhas()
    for p in g.pernas: p.scale = (.001,) * 3
    cab = mat("iaracab", (.006, .018, .014), .35); R = random.Random(9)
    bola(cab, (0, .075, .09), (.41, .35, .345), pai=g.cab, seg=40)
    for i in range(30):
        a = -2.0 + 4.0 * i / 29; x, y = .375 * sin(a), .06 + .31 * cos(a)
        tubo(cab, [(x * .7, y * .7, .32), (x * 1.08, y, .02), (x * 1.12 + R.uniform(-.03, .03), y * .9 + .06, -.4), (x * .9, y * .7 + .1, -.75 - R.uniform(0, .2))], [.05, .07, .055, .008], g.cab, 3)
    for k in (-1, 1): tubo(cab, [(0, -.27, .27), (k * .19, -.27, .24), (k * .33, -.2, .1), (k * .37, -.15, -.15)], [.02, .055, .045, .012], g.cab, 4)
    flor = mat("flor", (.95, .85, .8), .6, emis=.25); miolo = mat("miolo", (1, .65, .05), .5, emis=.5)
    for i in range(6): a = i * pi / 3; bola(flor, (.3 + .06 * cos(a), -.2, .22 + .06 * sin(a)), (.05, .025, .032), (0, -a, 0), g.cab, 14)
    bola(miolo, (.3, -.23, .22), .03, pai=g.cab, seg=12)
    co = mat("concha", (.8, .6, .45), .25, emis=.1)
    for i in range(9): a = -1.2 + 2.4 * i / 8; bola(co, (.13 * sin(a), -.15 * cos(a) - .04, .45 - .09 * cos(a)), .024, pai=g.corpo, seg=10)
    g.falar(.05, .012, True); return g


def canta(g, t, forte=1):
    a = abs(sin(t * 5.2)) * .6 + .4 * abs(sin(t * 8.1)); g.falar(.045 + .012 * forte, .016 + .045 * a * forte); g.cab.rotation_euler = (-.1 * forte, .1 * sin(t * 1.9), .08 * sin(t * 1.3))


def notas(n=10):
    m = mat("nota", (.3, 1, .8), .4, emis=1.2, nevoa=False); L = []
    for i in range(n):
        e = vazio(); bola(m, (0, 0, 0), (.045, .03, .033), (0, -.4, 0), e, 12); tubo(m, [(.038, 0, 0), (.038, 0, .15), (.1, 0, .1)], [.008] * 3, e, 2); L.append(e)
    def anda(t, x, y, z):
        for i, e in enumerate(L):
            q = (t * .42 + i / n) % 1; k = (-1, 1)[i % 2]; e.location = (x + k * (.3 + q * .55) + .08 * sin(t * 3 + i), y - .1, z + q * .9 - .2); e.scale = (max(.001, sin(pi * q)),) * 3
    return anda


def cauda(pts, raios):
    m = mat("escama", (.015, .22, .18), .25, emis=.08, bump=1, escala=22, cor2=(.08, .45, .3)); tubo(m, pts, raios, res=10)
    f = vazio(pts[-1]); b = mat("barbatana", (.1, .55, .42), .3, emis=.2)
    for k in (-1, 1): bola(b, (k * .17, 0, .08), (.24, .025, .09), (0, -k * .6, 0), f)
    return f


def canoa(loc):
    e = vazio(loc); m = mat("canoa", (.16, .065, .025), .6, bump=.6, escala=10, cor2=(.27, .12, .04))
    V, F, N = [], [], 16
    for i in range(N + 1):
        u = i / N * 2 - 1; w = .5 * (1 - abs(u) ** 2.4) + .02; z = .2 * u * u
        V += [(u * 1.7, -w, .3 + z), (u * 1.65, -w * .7, .02 + z), (u * 1.6, 0, -.08 + z), (u * 1.65, w * .7, .02 + z), (u * 1.7, w, .3 + z)]
    for i in range(N):
        for j in range(4): a = i * 5 + j; F.append((a, a + 5, a + 6, a + 1))
    me = bpy.data.meshes.new("canoa"); me.from_pydata(V, [], F); me.materials.append(m); o = bpy.data.objects.new("canoa", me); bpy.context.scene.collection.objects.link(o); o.parent = e
    for k in (0, 4): tubo(m, [V[i * 5 + k] for i in range(N + 1)], [.04] * (N + 1), e, 3)
    return e


def pescador(barco):
    g = Gente((0, 0, -.25), 0, 1.25, pele=(.34, .17, .09), roupa=(.55, .42, .25), calca=(.1, .07, .05), cabeca=.76, nome="pes", sobr=(.55, .55, .52), corpo=1.1)
    g.raiz.parent = barco; g.orelhas()
    for p in g.pernas: p.scale = (.001,) * 3
    pa = mat("palha", (.55, .36, .1), .8, bump=.8, escala=30); disco(pa, (0, .03, .25), (.55, .52, .03), (-.15, 0, 0), g.cab); bola(pa, (0, .05, .29), (.33, .31, .2), pai=g.cab)
    br = mat("grisalho", (.55, .54, .5), .9, bump=.8, escala=40); bola(br, (0, -.1, -.27), (.24, .2, .14), pai=g.cab)
    for k in (-1, 1): bola(br, (k * .07, -.335, -.13), (.085, .035, .032), (0, k * .35, 0), g.cab)
    g.boca.location = (0, -.352, -.185)
    rede = mat("rede", (.45, .4, .28), .9)
    for i in range(7):
        x = -.3 + i * .1; tubo(rede, [(x, -.5, .1), (x * .9, -.42, .34), (x * .7, -.22, .24)], [.007] * 3, g.corpo, 2)
        z = .08 + i * .042; tubo(rede, [(-.32, -.47, z), (0, -.5, z + .04), (.32, -.47, z)], [.006] * 3, g.corpo, 2)
    return g


def remenda(g, t):
    g.cab.rotation_euler = (.3, .03 * sin(t * 1.4), .05 * sin(t * .9)); g.olhar(0, -.8, abre=.6); g.falar(.045, .012, True)
    for i, k in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.9 + .16 * sin(t * 4 + i * pi), -k * .05, 0); g.cotov[i].rotation_euler = (-.9, 0, -k * .5)


def queda(y):
    pedra = mat("pedra", (.05, .045, .05), .9, bump=1, escala=3); R = random.Random(6)
    for i in range(14):
        x = -5 + i * .77
        if abs(x) > 2.2: bola(pedra, (x, y + R.uniform(-.2, .3), R.uniform(-.1, .25)), (R.uniform(.25, .5), .5, R.uniform(.25, .6)), seg=16)
    esp = mat("espuma", (.85, .93, 1), .7, emis=.6); B = [(bola(esp, (0, 0, 0), 1, seg=8), R.uniform(-2.3, 2.3), R.uniform(0, 1), R.uniform(.03, .09)) for i in range(220)]
    fu = fumaca(10, (-2.2, 2.2, y, y + 1, 0, .3), (.7, .78, .85), op=.22)
    for i in range(24): x = -2.3 + i * .2; tubo(esp, [(x, y - 3 - R.random() * 2, .01), (x * 1.05, y - 1.5, .015), (x * 1.08, y, .02)], [.004, .015, .035], res=2)
    def anda(t):
        fu(t)
        for o, x, f, r in B: q = (f + t * .9) % 1; o.location = (x, y - .3 * q, .75 * sin(pi * q) * (.4 + f)); o.scale = (r * (1 - .5 * q),) * 3
    return anda


def luzes(z=1.2, y=0, q=SOL, e=1.0):
    luz("AREA", (3, y + 4, 3.5), 280 * e, q, 2, (0, y, z)); luz("AREA", (-2.2, y - 3, 2.4), 60 * e, FRIO, 2, (0, y, z)); luz("AREA", (1.4, y - 2.8, 1.6), 30 * e, (1, .72, .5), 1.4, (0, y, z))


def sol(loc=(-2.5, 30, 3.4), r=1.6): bola(mat("sol", (1, .5, .12), 1, emis=1.4, nevoa=False), loc, r)


# ------------------------------------------------------------ planos
def nasceu(D):
    rio(); sol((-4, 30, 4.5)); g = iara((0, 0, -.5)); luzes(.8); o = ondas(0, 0); k = Camera(55, g.cab, 2)
    def anim(t, u):
        o(t); a = suave(.05, .35, t); g.olhar(0, 0, abre=a, susto=.3 * suave(.4, .7, t)); g.falar(.05, .014, True); g.cab.rotation_euler = (.12 * (1 - a), .08 * sin(t * 1.6), 0)
        g.raiz.location.z = -.62 + .12 * suave(0, .6, t); k.solta((.05, mix(-3.6, -3.0, u), .9), (0, 0, .72), t)
    return anim


def pedra_sentada():
    bola(mat("pedra", (.05, .045, .05), .9, bump=1, escala=3), (0, .1, .05), (.75, .6, .42))
    g = iara((0, .05, .03)); f = cauda([(0, .05, .57), (0, -.45, .52), (.25, -.75, .28), (.6, -.75, .12), (.85, -.65, .42)], [.2, .19, .15, .09, .045]); return g, f


def cauda_(D):
    rio(semente=3); sol(); g, f = pedra_sentada(); luzes(.8); o = ondas(.4, -.6); k = Camera(38, g.cab, 3.5)
    def anim(t, u):
        o(t); f.rotation_euler = (0, .35 * sin(t * 3.2), 0); g.olhar(.6 * suave(.4, .6, u), -.5 * suave(.4, .6, u)); g.cab.rotation_euler = (.1 * suave(.4, .6, u), .08 * sin(t * 1.5), 0)
        q = suave(0, .9, u); k.solta((.2, -4.6, mix(.9, 1.5, q)), (.15, 0, mix(.45, .9, q)), t)
    return anim


def canto_(D):
    rio((.1, .06, .16), semente=4); ceu_lua((2.6, 28, 8), 1.1); g, f = pedra_sentada(); luzes(1.1, q=(.7, .45, 1)); o = ondas(0, 0, 5, .8); n = notas(12); k = Camera(40, g.cab, 2.8)
    def anim(t, u):
        o(t); canta(g, t); g.olhar(0, .2, abre=.25 + .75 * suave(.6, .9, u)); n(t, 0, 0, 1.3); f.rotation_euler = (0, .25 * sin(t * 2.4), 0); k.solta((mix(-.5, .5, u), -3.9, 1.35), (0, 0, 1.02), t)
    return anim


def mergulho(D):
    ceu((.004, .085, .1), 1.0, .11); R = random.Random(3); g = iara((0, .2, -.6)); f = cauda([(0, .2, -.1), (.05, .28, -.5), (.35, .35, -.85), (.75, .3, -.85), (1.0, .2, -.55)], [.2, .19, .14, .085, .045])
    luz("AREA", (0, 1, 4), 220, (.4, 1, .85), 1.2, (0, 0, 0)); luz("AREA", (-2, -3, 1), 55, (.2, .6, 1), 2, (0, 0, .4)); luz("AREA", (2, 2.5, 1), 90, (.3, 1, .6), 1, (0, 0, .4))
    luz("AREA", (.8, -2.5, 1.2), 45, (1, .75, .55), 1.2, (0, .2, .2))
    bol = mat("bolha", (.6, .95, 1), .1, emis=.5); B = [(bola(bol, (0, 0, 0), R.uniform(.012, .045), seg=10), R.uniform(-1.3, 1.3), R.uniform(-.5, 1.8), R.random()) for i in range(45)]
    alga = mat("alga", (.015, .13, .05), .7)
    for i in range(22): x = R.uniform(-2, 2); y = R.uniform(1, 3.5); tubo(alga, [(x, y, -2), (x + .2, y, -1.1), (x - .1, y, -.3), (x + .1, y, R.uniform(0, .9))], [.05, .045, .03, .005], res=3)
    k = Camera(34, g.cab, 2.8)
    def anim(t, u):
        for o, x, y, q in B: p = (q + t * .3) % 1; o.location = (x + .06 * sin(t * 3 + q * 9), y, -1.6 + p * 3.6)
        g.olhar(0, 0); g.falar(.05, .012, True); f.rotation_euler = (0, .4 * sin(t * 3), 0)
        g.bracos[1].rotation_euler = (-1.1 - .5 * sin(t * 2.6), -.35, 0); g.cotov[1].rotation_euler.x = -.5 - .5 * suave(.3, .7, u); g.cab.rotation_euler = (0, .15 * sin(t * 2), 0); g.raiz.location.z = -.6 - .25 * suave(.4, 1, u)
        k.solta((.1, mix(-4.2, -3.6, u), .3), (.15, .2, mix(.25, .05, u)), t, .03)
    return anim


def canoa_(D):
    rio((.42, .17, .08), semente=5); sol((1.8, 30, 4)); b = canoa((0, 1.5, 0)); g = pescador(b); iara((-.8, -.6, -.62), .8, .75); luzes(1, 1.5); o = ondas(0, 1.5, 4, 1.2); k = Camera(32, g.cab, 4)
    def anim(t, u):
        o(t); remenda(g, t); b.location = (mix(.5, -.1, u), 1.5, .012 * sin(t * 2)); b.rotation_euler = (.015 * sin(t * 1.7), 0, .18); k.solta((-.3, mix(-4.8, -4.3, u), 1.9), (-.05, .8, .65), t)
    return anim


def canta_(D):
    rio((.3, .12, .12), semente=7); b = canoa((.6, 4, 0)); g = pescador(b); b.rotation_euler.z = .25; i = iara((-.35, 0, -.45), .25); luzes(.9); o = ondas(-.35, 0); n = notas(); k = Camera(45, i.cab, 1.8)
    def anim(t, u):
        o(t); remenda(g, t); canta(i, t); i.olhar(.7, 0, abre=.9); n(t, -.35, 0, 1.0); k.solta((-.55, mix(-3.4, -3.0, u), 1.15), (-.05, .5, .8), t)
    return anim


def nada(D):
    rio((.34, .15, .1), semente=8); b = canoa((0, 0, 0)); g = pescador(b); luzes(1.1); n = notas(7); k = Camera(52, g.cab, 2.4)
    def anim(t, u):
        remenda(g, t); b.location.z = .012 * sin(t * 2); n(t, .1, -.3, 1.0); k.solta((.3, mix(-3.7, -3.3, u), 1.75), (0, 0, .92), t)
    return anim


def surdo(D):
    rio((.22, .08, .11), semente=9); b = canoa((.55, 2.2, 0)); g = pescador(b); i = iara((-.4, 0, -.4), .55); luzes(.9, q=(1, .35, .3)); o = ondas(-.4, 0, 6, .4); n = notas(16); k = Camera(34, i.cab, 3)
    def anim(t, u):
        o(t); remenda(g, t); s = 1 - suave(.55, .68, u); n(t * 1.6, -.4, 0, 1.05)
        if s > .5: canta(i, t, 1.7); i.olhar(.6, 0, abre=.5, raiva=.4)
        else: i.falar(.05, .03); i.olhar(.8, 0, susto=1); i.cab.rotation_euler = (0, .12, .1)
        i.bracos[0].rotation_euler = (-1.0, .5 * s, 0); i.cotov[0].rotation_euler.x = -1.1; k.solta((-.5, mix(-3.7, -3.3, u), 1.3), (.05, .8, .8), t, .012 + .02 * s)
    return anim


def queda_(D):
    ceu((.09, .11, .22)); ceu_lua((-2.8, 30, 9), 1.3); R = random.Random(11)          # de lado: o rio acaba e a agua despenca
    agua = mat("agua2", (.02, .13, .17), .2, bump=.25, escala=2.2); caixa(agua, (-9, 3, -.3), (20, 8, .6))
    pedra = mat("pedra", (.05, .045, .05), .9, bump=1, escala=3)
    caixa(pedra, (-9.6, 3, -3.7), (20, 7.6, 6.2)); caixa(agua, (0, 3, -3.9), (30, 12, .6))
    for i in range(60): bola(pedra, (R.uniform(-4, .2), R.uniform(-.9, -.6), R.uniform(-4, -.9)), R.uniform(.3, .6), seg=16)
    for i in range(16): bola(pedra, (R.uniform(-.2, .7), R.uniform(-.6, 4), R.uniform(-3.5, -.8)), R.uniform(.4, .8), seg=16)
    esp = mat("espuma", (.85, .93, 1), .7, emis=.6); fio = mat("veu", (.35, .65, .8), .3, emis=.4); W = []
    for i in range(55):
        y = R.uniform(-1, 5); d = R.uniform(0, .3); tubo(fio if i % 3 else esp, [(.4, y, -.02), (1.05 + d, y, -.05), (1.35 + d, y, -.8), (1.5 + d, y, -4.5)], [.02, .07, .08, .1], res=3)
    for i in range(130): W.append((bola(esp, (0, 0, 0), R.uniform(.02, .07), seg=8), R.uniform(-1, 4), R.random()))
    fu = fumaca(14, (1, 2.4, -.5, 3, -3.2, -2), (.6, .7, .8), op=.35)
    m = mat("mata_longe", (.012, .045, .025), .9, bump=1, escala=3, cor2=(.035, .09, .035))
    for i in range(20): bola(m, (-10 + i * .8, 14 + R.uniform(-1, 1), R.uniform(-.2, .7)), R.uniform(.9, 1.6), seg=16)
    b = canoa((0, 0, 0)); g = pescador(b); luz("AREA", (3, 3, 3.5), 260, FRIO, 2, (0, 0, 0)); luz("AREA", (-3, -4, 3), 160, SOL, 2, (-.5, 0, .7)); luz("AREA", (3.5, -3, 0), 120, (.6, .8, 1), 2, (1.2, 0, -1.5)); k = Camera(29, g.cab, 6)
    def anim(t, u):
        fu(t); remenda(g, t); b.location = (mix(-1.6, -.7, u), 0, .02 * sin(t * 4)); b.rotation_euler = (.04 * sin(t * 3), .02 * sin(t * 2), 0)
        for o, y, f in W: q = (f + t * .8) % 1; o.location = (.7 + .9 * q, y, -3 * q * q)
        k.solta((mix(-.1, .2, u), mix(-8.4, -7.6, u), 1.7), (.1, 0, -.1), t)
    return anim


def rosto(D):
    rio((.03, .05, .11), semente=12); ceu_lua((2.4, 28, 8.5), 1.0); g = iara((0, 0, -.55)); b = canoa((-.6, 5, 0)); p = pescador(b); luz("AREA", (2.5, 3, 3), 200, FRIO, 1.6, (0, 0, .8)); fr = luz("AREA", (-1.6, -2.4, 1.6), 25, (1, .72, .55), 1.2, (0, 0, .8)); luz("AREA", (0, 3, 3), 150, SOL, 2, (-.6, 5, .8)); o = ondas(0, 0); k = Camera(52, g.cab, 2)
    def anim(t, u):
        o(t); remenda(p, t); s = suave(.3, .45, u); q = suave(.62, .8, u); g.olhar(.7 * (1 - s), -.4 * (1 - s), susto=.2 * q); g.falar(.045, .012)
        g.cab.rotation_euler = (.16 * (1 - s), .06 * sin(t * 1.4), .3 * (1 - s)); fr.data.energy = 18 + 55 * q; k.solta((.1, mix(-3.4, -2.6, suave(0, 1, u)), .95), (0, 0, .76), t)
    return anim


def um(D):
    rio((.45, .2, .08), semente=13); sol((0, 30, 4.2), 2); g = iara((0, 0, -1)); luzes(1.2, e=1.2); o = ondas(0, 0, 5, .5); k = Camera(38, g.cab, 2.5); br = mat("faisca", (1, .85, .3), .4, emis=1.3, nevoa=False); R = random.Random(2)
    C = [(bola(br, (0, 0, 0), R.uniform(.01, .024), seg=8), R.uniform(-1, 1), R.uniform(-.5, 1), R.random()) for i in range(35)]
    def anim(t, u):
        o(t); q = suave(0, .75, u); g.raiz.location.z = -1 + .85 * q; g.olhar(0, 0); canta(g, t, .5)
        for i, s in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.3, -s * (.2 + 1.0 * q), 0)
        for c, x, y, f in C: p = (f + t * .5) % 1; c.location = (x, y, p * 2.2)
        k.solta((.1, -3.9, 1.1), (0, 0, mix(.6, 1.05, q)), t)
    return anim


def dois(D):
    rio((.025, .045, .09), semente=14); g = iara((0, 0, -1.3)); luz("AREA", (2, 3, 3), 180, FRIO, 1.6, (0, 0, .3)); luz("AREA", (-1.2, -2.5, 1.4), 40, (1, .75, .6), 1.2, (0, 0, .2)); o = ondas(0, 0, 3, .5); k = Camera(58, g.cab, 2)
    folhas = mat("junco", (.02, .1, .03), .7)
    for x in (-.85, -.7, -.58, .66, .8, .95): tubo(folhas, [(x, -.7, -.2), (x * 1.02, -.7, .35), (x * 1.12, -.7, .8)], [.025, .018, .003], res=3)
    def anim(t, u):
        o(t); g.raiz.location.z = -.9 - .22 * suave(0, .5, u); g.olhar(.7 * sin(t * 2.2), 0, susto=.5); k.solta((.05, mix(-3.4, -3.0, u), .7), (0, 0, .25), t)
    return anim


def qual(D):
    rio((.18, .07, .13), semente=15); e = queda(8.5); b = canoa((.35, 3.4, 0)); p = pescador(b); g = iara((-.45, 0, -.55), .15); luzes(.8); luz("AREA", (0, 6, 4), 220, (.85, .8, 1), 2, (0, 8.5, 0)); o = ondas(-.45, 0); k = Camera(34, g.cab, 3.2)
    def anim(t, u):
        e(t); o(t); remenda(p, t); b.location.y = 3.4 + .9 * u; b.rotation_euler.z = .7; g.olhar(.7 * sin(t * 2), 0, susto=.6); g.falar(.04, .02); g.raiz.location.z = -.55 + .03 * sin(t * 2.5)
        g.cab.rotation_euler = (0, .05 * sin(t * 2), .22 * sin(t * 1.8)); k.solta((-.4, mix(-3.6, -3.9, u), 1.7), (0, 1.2, .65), t)
    return anim


CENAS = dict(nasceu=nasceu, cauda=cauda_, canto=canto_, mergulho=mergulho, canoa=canoa_, canta=canta_, nada=nada, surdo=surdo, queda=queda_, rosto=rosto, um=um, dois=dois, qual=qual)
