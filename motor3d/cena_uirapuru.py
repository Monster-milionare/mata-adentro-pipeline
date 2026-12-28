"""Voce nasceu como o Uirapuru: 14 planos."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][0] - .06
    def i(n): return F[n]["ini"] - .05
    c = [("nasceu", 0), ("pequeno", i("pequeno")), ("cala", w("pequeno", "quando")), ("regra", i("regra")), ("moca", i("moca")), ("esconde", w("moca", "você")),
         ("foto", i("foto")), ("avo", i("avo")), ("canto", w("avo", "menos")), ("pede", i("pede")), ("lacasa", w("pede", "todo")), ("voto", i("voto")), ("voto_b", w("voto", "b")), ("final", w("voto", "comenta"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas
def cone(m, loc, r, alt, rot=(0, 0, 0), pai=None):
    return _cone(m, loc, (r, r, alt), rot, pai)


def _cone(m, loc, esc, rot, pai):
    me = bpy.data.meshes.new("cone"); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=1, radius2=.04, depth=1)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, .5)); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new("cone", me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.scale = esc; o.rotation_euler = rot
    if pai: o.parent = pai
    return o


class Passaro:
    """Passarinho virado para -Y, com os pes na origem."""

    def __init__(s, loc=(0, 0, 0), giro=0, esc=1, nome="ui", costas=(.23, .07, .018), peito=(.62, .25, .06), asa=(.13, .045, .015)):
        s.raiz = vazio(loc); s.raiz.rotation_euler = (0, 0, giro); s.raiz.scale = (esc,) * 3
        c = mat(nome + "c", costas, .7, bump=.6, escala=40, sss=.15); p = mat(nome + "p", peito, .7, bump=.6, escala=40, sss=.2)
        a = mat(nome + "a", asa, .6, luz_dentro=.35); bi = mat(nome + "bico", (.55, .3, .05), .35); pe = mat(nome + "pe", (.16, .07, .04), .5)
        br = mat("branco", (.92, .9, .86), .18); pr = mat("preto", (.004,) * 3, .1); luzinha = mat("brilho", (1, 1, 1), .1, emis=1.5)
        s.corpo = vazio((0, 0, 0), s.raiz)
        bola(c, (0, .03, .22), (.165, .2, .165), (-.35, 0, 0), s.corpo); bola(p, (0, -.045, .2), (.14, .15, .145), pai=s.corpo)
        s.cab = vazio((0, -.05, .42), s.corpo); C = s.cab
        bola(c, (0, 0, 0), (.15, .14, .14), pai=C, seg=48); bola(p, (0, -.04, -.04), (.125, .115, .09), pai=C)
        s.olhos, s.pup = [], []
        for k in (-1, 1):
            o = vazio((k * .066, -.11, .025), C); s.olhos.append(o); bola(br, (0, 0, 0), (.05, .034, .056), pai=o)
            q = vazio((0, 0, 0), o); s.pup.append(q); bola(pr, (0, -.028, 0), (.03, .013, .035), pai=q); bola(luzinha, (-.01, -.042, .013), .007, pai=q, seg=10)
        cone(bi, (0, -.13, -.028), .036, .12, (pi / 2 - .08, 0, 0), C)
        s.mand = vazio((0, -.12, -.05), C); cone(bi, (0, 0, -.006), .028, .095, (pi / 2 + .08, 0, 0), s.mand)
        for i in range(3): folha(a, ((i - 1) * .025, -.02, .13), (.13, .15, .3), (.35 + .08 * i, (i - 1) * .4, 0), C)
        s.asas = []
        for k in (-1, 1):
            w = vazio((k * .15, 0, .27), s.corpo); s.asas.append(w); bola(a, (k * .012, .07, -.04), (.035, .15, .085), (-.45, 0, 0), w)
            for i in range(3): folha(a, (k * .02, .1, -.04 - i * .025), (.22, .2 + .03 * i, .2), (-.25 - .15 * i, k * .9, 0), w)
        for i in range(5): folha(a, ((i - 2) * .025, .18, .19), (.28, .27, .2), (.25, 0, -(i - 2) * .2), s.corpo)
        for k in (-1, 1):
            tubo(pe, [(k * .06, 0, .1), (k * .065, -.01, .01)], [.012, .012], s.raiz, 3)
            for d in (-.04, 0, .04): tubo(pe, [(k * .065, -.01, .012), (k * .065 + d, -.07, .0)], [.01, .006], s.raiz, 3)

    def vive(s, t, canta=0, abre=1, olha=0, tomba=0, asa=0):
        s.mand.rotation_euler.x = canta * (.3 + .25 * abs(sin(t * 13)))
        s.cab.rotation_euler = (-.22 * canta + .02 * sin(t * 2.1), tomba, olha + .04 * sin(t * 1.4))
        s.corpo.location.z = .008 * sin(t * 4) + .008 * canta * abs(sin(t * 13))
        k = max(.07, abre * (0 if sin(t * 1.7 + 2) > .985 else 1))
        for o, p in zip(s.olhos, s.pup): o.scale = (1, 1, k); p.location.x = olha * .02
        for w, q in zip(s.asas, (-1, 1)): w.rotation_euler = (0, -q * asa * (.8 + .5 * sin(t * 22)), 0)


def galho(z=1.0, x0=-1.6, x1=1.2, y=0, r=.055):
    m = mat("galho", (.09, .05, .025), .9, bump=1, escala=9, cor2=(.2, .13, .07))
    tubo(m, [(x0, y + .5, z - .5), (x0 * .5, y + .08, z - .09), (0, y - .02, z - r), (x1 * .5, y, z - r), (x1, y + .2, z + .08)], [r * 2.2, r * 1.4, r, r * .9, r * .3])
    f = mat("folgalho", (.05, .17, .03), .5, cor2=(.15, .32, .05), escala=4, luz_dentro=.35); R = random.Random(int(z * 50))
    for i in range(26):
        x = R.choice((R.uniform(x0, -.45), R.uniform(.5, x1))); e = R.uniform(.12, .25)
        folha(f, (x, y + R.uniform(.02, .3), z - .06 + R.uniform(-.05, .05)), (e, e * 1.2, e), (R.uniform(-.5, .7), 0, R.uniform(-2, 2)))


def notas(origem, n=14, cor=(1, .72, .1), semente=5, alcance=.7):
    m = mat("nota", cor, .4, emis=1.4, nevoa=False); R = random.Random(semente); L = []
    for i in range(n):
        e = vazio(); bola(m, (0, 0, 0), (.026, .016, .019), (0, -.4, 0), e, 12); tubo(m, [(.022, 0, 0), (.022, 0, .085), (.055, 0, .055)], [.005] * 3, e, 2)
        L.append((e, i / n, R.uniform(-1, 1), R.uniform(-.4, 1), R.uniform(.6, 1.2)))
    def anda(t, forca=1):
        for e, f, dx, dz, s in L:
            q = (f + t * .45) % 1
            e.location = (origem[0] + dx * alcance * q + .03 * sin(t * 4 + f * 9), origem[1] - .1 * q, origem[2] + dz * alcance * q)
            e.scale = (s * forca * sin(q * pi) + .0001,) * 3; e.rotation_euler.y = .3 * sin(t * 3 + f * 8)
    return anda


def mata_(semente, nev, ceu_=(.2, .34, .4), k=.035, hora="manha", forca=1.2, arv=22):
    NEVOA.update(cor=nev, k=k); r = mata(semente, [(0, -7, 0, 2.5, 1.7)], (nev, k), arv=arv, moi=55, ceu=ceu_, forca=forca); sol(hora, .8); return r


def moca(loc=(0, 0, 0), giro=0):
    g = Gente(loc, giro, 1.3, pele=(.33, .15, .07), roupa=(.04, .3, .32), calca=(.1, .06, .14), cabeca=.82, descalco=False, nome="moc", sobr=(.02, .01, .008)); g.orelhas()
    m = mat("mochair", (.025, .012, .007), .55)
    bola(m, (0, .07, .09), (.405, .36, .34), pai=g.cab, seg=40)
    for k in (-1, 1):
        tubo(m, [(k * .3, .03, .12), (k * .39, .05, -.15), (k * .34, .08, -.45)], [.11, .1, .045], g.cab)
        bola(mat("brinco", (1, .65, .08), .25, emis=.3), (k * .385, -.05, -.13), .033, pai=g.cab, seg=12)
    for i in range(6): a = -1 + i * .4; bola(m, (.33 * sin(a), -.27 * cos(a), .27), (.11, .07, .08), (0, .5, a), g.cab, 18)
    return g


def vo(loc=(0, 0, 0), giro=0):
    g = Gente(loc, giro, 1.3, pele=(.34, .16, .085), roupa=(.33, .14, .4), calca=(.2, .09, .25), cabeca=.85, descalco=False, nome="vov", sobr=(.6, .58, .55)); g.orelhas()
    m = mat("vovhair", (.65, .63, .6), .8, bump=.8, escala=30)
    bola(m, (0, .06, .1), (.4, .355, .32), pai=g.cab, seg=40); bola(m, (0, .12, .43), .15, pai=g.cab)
    ar = mat("aro", (.45, .3, .08), .25)
    for k in (-1, 1): tubo(ar, [(k * .145 + .125 * cos(a), -.37, .035 + .125 * sin(a)) for a in [j / 16 * 2 * pi for j in range(18)]], [.008] * 18, g.cab, 2)
    tubo(ar, [(-.025, -.37, .06), (.025, -.37, .06)], [.008] * 2, g.cab, 2)
    bola(mat("xale", (.8, .45, .2), .9, bump=.6, escala=30), (0, .01, .38), (.24, .18, .09), pai=g.corpo)
    return g


def sentar(g):
    for i, q in enumerate((-1, 1)):
        g.pernas[i].rotation_euler.x = -1.5; g.joelhos[i].rotation_euler.x = 1.5
        g.bracos[i].rotation_euler = (-.7, -q * .1, 0); g.cotov[i].rotation_euler = (-1.0, 0, -q * .4)


def gaiola(loc, esc=1, foto=True):
    e = vazio(loc); e.scale = (esc,) * 3; m = mat("latao", (.75, .45, .1), .3, emis=.06); R = .24
    disco(mat("base", (.16, .07, .03), .5), (0, 0, 0), (R + .03, R + .03, .045), pai=e)
    for i in range(16):
        a = i / 16 * 2 * pi; x, y = R * cos(a), R * sin(a)
        if not (y < -.17): tubo(m, [(x, y, 0), (x, y, .36)], [.007] * 2, e, 2)
        tubo(m, [(x, y, .36), (x * .7, y * .7, .5), (0, 0, .56)], [.007] * 3, e, 2)
    for z in (.02, .36): tubo(m, [(R * cos(j / 24 * 2 * pi), R * sin(j / 24 * 2 * pi), z) for j in range(27)], [.011] * 27, e, 2)
    tubo(m, [(-.04, 0, .56), (0, 0, .64), (.04, 0, .56)], [.009] * 3, e, 2)
    porta = vazio((-.17, -R * .72, 0), e); porta.rotation_euler.z = -2.0
    for x in (0, .085, .17, .255, .34): tubo(m, [(x, 0, .02), (x, 0, .34)], [.007] * 2, porta, 2)
    for z in (.02, .34): tubo(m, [(0, 0, z), (.34, 0, z)], [.009] * 2, porta, 2)
    if foto:
        f = vazio((0, .03, .17), e); caixa(mat("quadro", (.3, .1, .03), .35), (0, 0, 0), (.23, .025, .28), pai=f); caixa(mat("papel", (.75, .66, .45), .8), (0, -.012, 0), (.19, .012, .24), pai=f)
        bola(mat("fpano", (.33, .14, .4), .8), (0, -.022, -.08), (.07, .008, .045), pai=f)
        bola(mat("fcab", (.6, .58, .55), .8), (0, -.022, .025), (.065, .01, .068), pai=f); bola(mat("fpele", (.34, .16, .085), .7), (0, -.032, .012), (.048, .008, .052), pai=f)
        bola(mat("fcab", (.6, .58, .55), .8), (0, -.024, .098), .027, pai=f)
        for k in (-1, 1): bola(mat("preto", (.004,) * 3, .1), (k * .018, -.041, .022), .007, pai=f, seg=8)
        tubo(mat("boca", (.09, .012, .012), .5), [(-.022, -.042, -.008), (0, -.042, -.02), (.022, -.042, -.008)], [.004] * 3, f, 2)
    return e


def sala(hora_fria=False):
    """Quarto da avo: piso, parede, janela e abajur."""
    NEVOA.update(cor=(.03, .02, .03), k=0); w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True
    cinema.degrade((.05, .03, .03), (.03, .03, .07), 1)
    caixa(mat("tabua", (.16, .07, .03), .45, cor2=(.27, .13, .05), escala=3, estica=(5, .4, 1)), (0, 0, -.06), (9, 9, .1))
    caixa(mat("parede", (.42, .2, .14), .9, bump=.3, escala=14), (0, 1.5, 2), (8, .1, 4.2))
    ma = mat("moldj", (.55, .4, .22), .5)
    caixa(mat("ceujan", (.08, .15, .4), 1, emis=.8, liso=True), (.75, 1.43, 1.9), (.75, .03, .95)); bola(mat("lua", (1, .93, .75), 1, emis=1.4), (.9, 1.4, 2.13), (.11, .02, .11))
    for x in (.36, .75, 1.14): caixa(ma, (x, 1.39, 1.9), (.06, .06, 1.02))
    for z in (1.41, 1.9, 2.39): caixa(ma, (.75, 1.39, z), (.84, .06, .06))
    facho((.75, 1.35, 2.1), (-.5, -.3, 0), .2, .65, (.5, .65, 1), .14 if not hora_fria else .28)
    cadeira = mat("cadeira", (.2, .06, .03), .45)
    caixa(cadeira, (0, .08, .41), (.62, .55, .09)); caixa(cadeira, (0, .34, .85), (.62, .08, .82))
    for x in (-.27, .27):
        for y in (-.14, .3): caixa(cadeira, (x, y, .2), (.07, .07, .4))
    bola(mat("abajur", (1, .55, .2), .8, emis=.9), (-.82, 1.0, 1.55), (.2, .2, .17)); caixa(cadeira, (-.82, 1.0, .7), (.07, .07, 1.5))
    luz("POINT", (-.82, .75, 1.55), 14 if hora_fria else 45, (1, .55, .22), .2)
    luz("AREA", (.9, .4, 2.6), 25 if not hora_fria else 45, (.5, .65, 1), 1, (0, 0, 1)); luz("AREA", (-.6, -2.4, 1.9), 22, (1, .75, .55), 1.4, (0, 0, 1.1))


# ------------------------------------------------------------ planos
def nasceu(D):
    mata_(3, (.16, .28, .24)); galho(1.0); p = Passaro((0, 0, 1.0)); luz("AREA", (-1, -1.6, 2.2), 30, (1, .82, .55), 1, (0, 0, 1.4)); luz("AREA", (1.2, .8, 2.2), 45, (.6, .9, 1), .8, (0, 0, 1.4))
    k = Camera(58, p.cab, 2.4); n = notas((.2, -.2, 1.48), 6, alcance=.25); po = particulas("polen", 40)
    def anim(t, u):
        c = suave(.45, .7, t); p.vive(t, c, abre=suave(.05, .2, t), tomba=.18 * suave(.9, 1.3, t)); n(t, c); po(t)
        k.solta((.05, mix(-1.45, -1.2, suave(0, 1, u)), 1.47), (0, 0, 1.37), t, .006)
    return anim


def pequeno(D):
    mata_(7, (.2, .3, .2), hora="dia"); galho(1.0); p = Passaro((0, 0, 1.0), .5); luz("AREA", (-1.5, -2, 2.4), 45, (1, .9, .7), 1, (0, 0, 1.3)); luz("AREA", (1.2, 1, 2.4), 40, (.8, 1, .8), .8, (0, 0, 1.3))
    k = Camera(48, p.cab, 2.8); po = particulas("polen", 40)
    def anim(t, u):
        p.vive(t, 0, olha=.5 * sin(t * 2.4) - .3, tomba=.15 * sin(t * 3), asa=suave(.3, .4, u) * (1 - suave(.55, .65, u))); po(t)
        k.solta((mix(.5, -.1, suave(0, 1, u)), -2.3, 1.55), (0, 0, 1.17), t)
    return anim


def cala(D):
    mata_(11, (.1, .24, .2)); galho(.85, -1.4, 1.2); galho(1.75, -1.6, 1.3, .6); p = Passaro((0, -.1, .85), 0, 1.05)
    o = [Passaro((x, y, z), g, .9, n, c, q, a) for x, y, z, g, n, c, q, a in ((-.5, .5, 1.72, .5, "az", (.02, .12, .5), (.1, .4, .7), (.01, .05, .25)), (.48, .55, 1.72, -.5, "am", (.6, .4, .02), (.95, .75, .05), (.04, .03, .02)), (.55, .05, .85, -.6, "vm", (.5, .02, .02), (.7, .08, .04), (.2, .01, .01)))]
    luz("AREA", (-1.6, -2.4, 2.6), 65, (1, .85, .6), 1.4, (0, 0, 1.3)); luz("AREA", (1.5, 1.5, 3), 70, (.6, .9, 1), 1, (0, 0, 1.3)); k = Camera(38, p.cab, 4); n = notas((0, -.35, 1.26), 16, alcance=.8)
    def anim(t, u):
        c = suave(.2, .34, u); n(t, c); p.vive(t, c, abre=1 - .85 * c)
        for i, b in enumerate(o):
            q = suave(.3 + .08 * i, .42 + .08 * i, u); b.vive(t + i, 1 - q, olha=(.6, -.6, -.7)[i] * q, abre=1 + .15 * q)
        k.solta((0, mix(-3.3, -3.0, u), 1.4), (0, .1, 1.22), t)
    return anim


def regra(D):
    mata_(13, (.02, .05, .11), (.012, .03, .07), .05, "noite", 1.4); galho(1.0); p = Passaro((0, 0, 1.0), -.35)
    luz("AREA", (1.5, 1.2, 2.6), 90, LUA, .8, (0, 0, 1.3)); luz("POINT", (-.25, -.6, 1.5), 9, (1, .65, .2), .15); luz("AREA", (-1.5, -2, 2), 18, LUA, 1, (0, 0, 1.3))
    k = Camera(52, p.cab, 2.6); n = notas((0, .05, 1.66), 16, alcance=.55); va = particulas("faisca", 25, (-1.2, 1.2, -.4, 1.2, .6, 2.2)); po = particulas("polen", 50, (-1.2, 1.2, -.6, 1, .8, 2.2), 4)
    def anim(t, u):
        p.vive(t, 1, abre=.12, asa=.25 * suave(.5, .9, u)); n(t, 1); va(t); po(t)
        k.solta((mix(-.35, .1, u), mix(-2.0, -1.65, u), 1.25), (0, 0, 1.33), t)
    return anim


def moca_(D):
    mata_(17, (.42, .2, .1), (.35, .18, .14), .035, "tarde", 1.1); g = moca((0, 1.4, 0)); gl = gaiola((0, 0, 0), .9, False); poca(.05, -.2, altura(.05, -.2) + .03, .75)
    luz("AREA", (-2, -2.5, 3), 120, (1, .7, .45), 1.6, (0, 0, 1.2)); luz("AREA", (2, 3, 3.5), 220, (1, .5, .2), 1.5, (0, .5, 1)); k = Camera(34, g.cab, 2.8); po = particulas("polen", 60)
    def anim(t, u):
        y = 1.5 - .7 * t; g.raiz.location.y = y; g.andar(t * 7, .5, .3); g.bracos[1].rotation_euler = (-.55, -.45, 0); g.cotov[1].rotation_euler.x = -.5
        bpy.context.view_layer.update(); m = g.maos[1].matrix_world.translation; gl.location = (m.x + .02, m.y, m.z - .58); gl.rotation_euler.y = .08 * sin(t * 7)
        g.olhar(.7 * sin(t * 2.5), .1, susto=.1); g.falar(sorriso=True); po(t); k.solta((-.25, -3.7, 1.25), (.05, y, 1.25), t)
    return anim


def esconde(D):
    mata_(19, (.14, .16, .07), (.2, .16, .12), .04, "tarde", 1.1); galho(1.0); p = Passaro((0, .1, 1.0))
    f = mat("cortina", (.04, .15, .025), .5, cor2=(.14, .3, .05), escala=5, luz_dentro=.35); R = random.Random(5); L = []
    for sg in (-1, 1):
        e = vazio((0, 0, 0)); L.append((e, sg))
        for i in range(34):
            s = R.uniform(.22, .36); folha(f, (sg * R.uniform(.2, .65), R.uniform(-.32, -.18), R.uniform(.85, 1.85)), (s * 1.5, s, s), (R.uniform(-.4, .4), 0, sg * R.uniform(1.2, 1.9)), e)
    luz("AREA", (-1, -1.8, 2), 28, (1, .65, .35), 1, (0, 0, 1.4)); luz("AREA", (1, 1.2, 2.4), 60, (1, .55, .2), .8, (0, 0, 1.3)); k = Camera(55, p.cab, 3)
    def anim(t, u):
        q = suave(.0, .45, u)
        for e, sg in L: e.location.x = sg * .36 * (1 - q)
        p.vive(t, 0, abre=1.2, olha=.6 * suave(.5, .62, u) - 1.1 * suave(.75, .88, u)); p.raiz.location.z = 1.0 - .07 * q
        k.solta((0, mix(-1.9, -1.65, u), 1.45), (0, 0, 1.3), t, .006)
    return anim


def foto(D):
    mata_(23, (.3, .17, .09), (.3, .18, .14), .06, "tarde", 1.0); gl = gaiola((0, 0, .9), 1.15)
    caixa(mat("toco", (.1, .055, .025), .9, bump=1, escala=8), (0, 0, .42), (.8, .7, .88))
    luz("AREA", (-1, -1.6, 2.2), 30, (1, .82, .6), 1, (0, 0, 1.1)); luz("AREA", (1.2, 1, 2.4), 60, (1, .55, .2), .8, (0, 0, 1.1)); k = Camera(52, None); po = particulas("polen", 35)
    fe = facho((.8, .6, 2.8), (0, 0, .9), .08, .45, (1, .7, .35), .2)
    def anim(t, u):
        po(t); q = suave(.35, .75, u); k.solta((mix(.55, .0, suave(0, 1, u)), mix(-2.3, -1.45, q), mix(1.5, 1.22, q)), (0, 0, mix(1.15, 1.09, q)), t, .006)
    return anim


def avo(D):
    sala(); g = vo((0, 0, -.15)); sentar(g); k = Camera(42, g.cab, 2.8); po = particulas("poeira", 50)
    def anim(t, u):
        po(t); g.olhar(.6 * sin(t * 1.3), .2 * sin(t * .9), abre=.75, susto=.25); g.falar(.04, .012); g.cab.rotation_euler = (.05, .1 * sin(t * .8), .12 * sin(t * 1.1))
        k.solta((-.2, mix(-3.5, -2.8, u), 1.45), (0, 0, 1.2), t, .006)
    return anim


def canto(D):
    sala(); g = vo((0, 0, -.15)); sentar(g); p = Passaro((.55, -.25, 1.05), -.7, .8); caixa(mat("mesa", (.18, .07, .03), .4), (.55, -.2, .99), (.34, .34, .1))
    k = Camera(58, g.cab, 2.8); n = notas((.45, -.4, 1.4), 12, alcance=.45)
    def anim(t, u):
        q = suave(.15, .55, u); n(t, 1); p.vive(t, 1); g.olhar(.4 * q, -.1 * q, abre=1 - .9 * suave(.45, .7, u)); g.falar(sorriso=q > .5); g.cab.rotation_euler = (-.08 * q, .09 * sin(t * 2.5) * q, 0)
        k.solta((.2, mix(-3.4, -3.0, u), 1.5), (.14, 0, 1.3), t, .006)
    return anim


def pede(D):
    mata_(29, (.36, .18, .12), (.3, .16, .16), .05, "tarde", 1.1); g = moca((0, 0, 0))
    luz("AREA", (-1.4, -2.2, 2.4), 55, (1, .75, .55), 1.2, (0, 0, 1.6)); luz("AREA", (1.5, 2, 3), 160, (1, .5, .2), 1, (0, 0, 1.6)); k = Camera(55, g.cab, 2.2); po = particulas("polen", 45)
    def anim(t, u):
        po(t); g.olhar(0, .1, abre=1, susto=.45); g.falar(.05, .008 + .035 * abs(sin(t * 11)) * (1 - suave(.85, 1, u)))
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.8, -q * .1, 0); g.cotov[i].rotation_euler = (-1.7, 0, -q * .75)
        g.cab.rotation_euler = (.04, .08, 0); k.solta((.1, mix(-2.9, -2.4, u), 1.7), (0, 0, 1.55), t, .006)
    return anim


def lacasa(D):
    mata_(31, (.3, .16, .14), (.25, .14, .18), .04, "tarde", 1.0); galho(1.0, -1.6, 1.2); p = Passaro((0, -.05, 1.0), .25); gl = gaiola((.42, .15, 1.0), .85)
    luz("AREA", (-1.4, -2, 2.4), 40, (1, .75, .55), 1, (0, 0, 1.3)); luz("AREA", (1.2, 1.2, 2.6), 70, (1, .5, .2), .8, (0, 0, 1.3)); k = Camera(45, p.cab, 2.8)
    def anim(t, u):
        p.vive(t, 0, olha=.75 * suave(.1, .35, u) - .75 * suave(.7, .9, u), tomba=.12 * sin(t * 2)); gl.rotation_euler.y = .03 * sin(t * 2)
        k.solta((.25, mix(-2.7, -2.3, u), 1.55), (.18, 0, 1.23), t)
    return anim


def voto(D):
    mata_(37, (.06, .12, .2), (.08, .1, .2), .05, "noite", 1.5); galho(1.0, -1.6, 1.3); p = Passaro((-.22, -.1, 1.0), -.6, 1.05); gl = gaiola((.32, -.05, 1.0), 1.0)
    luz("AREA", (-1.4, -2, 2.4), 36, (.75, .82, 1), 1, (0, 0, 1.3)); luz("AREA", (1.2, 1.2, 2.6), 90, LUA, .8, (0, 0, 1.3)); luz("POINT", (.32, -.3, 1.45), 8, (1, .65, .2), .1); k = Camera(45, p.cab, 2.8); po = particulas("polen", 30)
    def anim(t, u):
        po(t); x = -.22 + .2 * suave(.3, .8, u); p.raiz.location.x = x; p.raiz.location.z = 1.0 + .07 * abs(sin(u * 14)) * suave(.3, .4, u) * (1 - suave(.75, .8, u))
        p.vive(t, 0, olha=.6 * suave(.1, .3, u), asa=.3 * suave(.35, .45, u) * (1 - suave(.7, .8, u)))
        k.solta((0, mix(-3.0, -2.6, u), 1.5), (.05, 0, 1.22), t)
    return anim


def voto_b(D):
    sala(True); g = vo((-.12, 0, -.15)); sentar(g); m = moca((.62, -.35, -.3)); m.raiz.rotation_euler.z = -.35
    k = Camera(40, g.cab, 4)
    def anim(t, u):
        g.olhar(.8, .15, susto=.5); g.falar(.035, .03); g.cab.rotation_euler = (-.05, -.16 * suave(.1, .4, u), .3)
        d = suave(.2, .7, u); m.olhar(-.7, -.4 * d, abre=1 - .35 * d, raiva=-.9); m.falar(.045, .008); m.cab.rotation_euler = (.2 * d, .08, -.25)
        k.solta((.2, mix(-4.0, -3.6, u), 1.55), (.22, 0, 1.2), t, .006)
    return anim


def final(D):
    mata_(41, (.1, .2, .22), (.12, .2, .28), .05, "manha", 1.3); galho(1.0); p = Passaro((0, 0, 1.0))
    luz("AREA", (-1.2, -1.6, 2.2), 30, (1, .8, .55), 1, (0, 0, 1.4)); luz("AREA", (1.2, .8, 2.2), 55, (.55, .75, 1), .8, (0, 0, 1.4)); k = Camera(52, p.cab, 2.4); po = particulas("polen", 40)
    def anim(t, u):
        po(t); s = sin(t * 3.2); p.vive(t, 0, olha=.45 * s, tomba=-.2 * s, abre=1.1)
        k.solta((0, mix(-1.75, -1.35, u), 1.47), (0, 0, 1.34), t, .006)
    return anim


CENAS = dict(nasceu=nasceu, pequeno=pequeno, cala=cala, regra=regra, moca=moca_, esconde=esconde, foto=foto, avo=avo, canto=canto, pede=pede, lacasa=lacasa, voto=voto, voto_b=voto_b, final=final)
