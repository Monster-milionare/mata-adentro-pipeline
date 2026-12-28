"""Voce nasceu como a Pisadeira: 12 planos (telhado, sala de jantar, quarto, amanhecer)."""
from pecas import *

LUAR = (.5, .65, 1)


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][n] - .06
    c = [("nasceu", 0), ("unhas", F["corpo"]["ini"] - .05), ("telhado", w("corpo", "contam")), ("pisa", F["regra"]["ini"] - .05),
         ("janta", F["janta"]["ini"] - .05), ("deita", w("janta", "e")), ("bilhete", F["bilhete"]["ini"] - .05), ("espia", w("bilhete", "me")),
         ("alarme", F["alarme"]["ini"] - .05), ("galo", w("alarme", "o", 1)), ("voto", F["voto"]["ini"] - .05), ("embora", w("voto", "b"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas
def pisadeira(loc=(0, 0, 0), giro=0, esc=1.3):
    g = Gente(loc, giro, esc, pele=(.34, .36, .25), roupa=(.09, .025, .13), calca=(.06, .02, .08), cabeca=.82, iris=(1, .55, .03), brilho=.8, corpo=.82, nome="pis", sobr=(.55, .55, .6))
    g.orelhas(True); C = g.cab; R = random.Random(6)
    cab = mat("piscab", (.5, .5, .58), .6); unha = mat("unha", (.75, .62, .3), .25)
    for i in range(230):
        a = R.uniform(0, 2 * pi); z = R.uniform(-.25, 1); q = math.sqrt(1 - z * z); p = Vector((q * cos(a), q * sin(a), z))
        if p.y < -.3 and z < .7: continue
        bola(cab, (p.x * .39, p.y * .36 + .02, p.z * .39), R.uniform(.045, .075), pai=C, seg=10)
    for k in (-1, 1):
        for j in range(4):
            tubo(cab, [(k * (.3 + .03 * j), .02 + .06 * j, .05), (k * (.43 + .02 * j), .05 + .06 * j, -.25), (k * (.34 + .05 * j), .02 + .08 * j, -.55 - .05 * j)], [.05, .035, .004], C, 3)
    gota(g.pele, (0, -.25, -.29), (.08, .065, .23), (pi - .55, 0, 0), C)          # queixo pontudo
    gota(g.pele, (0, -.34, -.055), (.038, .034, .17), (pi / 2 + .25, 0, 0), C)    # nariz fino
    for h in g.maos:
        for j in range(3): gota(unha, (-.03 + j * .03, -.025, -.075), (.014, .012, .17), (pi - .35, 0, 0), h)
    for j in g.joelhos:
        for q in range(4): gota(unha, (-.042 + q * .028, -.2, -.243), (.015, .012, .13), (pi / 2 + .15, 0, 0), j)
    sa = mat("pissaia", (.09, .025, .13), .9, bump=.35, escala=30, luz_dentro=.35)
    tubo(sa, [(0, 0, .08), (0, 0, -.08), (0, 0, -.22)], [.17, .22, .28], g.corpo, 10)
    return g


def rapaz(loc=(0, 0, 0), giro=0, esc=1.25, barriga=0):
    g = Gente(loc, giro, esc, pele=(.42, .21, .11), roupa=(.05, .3, .28), calca=(.05, .07, .16), cabeca=.8, nome="rap")
    g.orelhas(); g.cachos((.03, .015, .008), 4)
    if barriga: bola(g.pano, (0, -.08, .14), (.2, .19 * barriga, .2), pai=g.corpo)
    ci = mat("cilio", (.03, .012, .008), .7); g.lid = []
    for k in (-1, 1):
        e = vazio((k * .145, -.262, .035), g.cab); bola(g.pele, (0, 0, 0), (.118, .082, .132), pai=e); tubo(ci, [(-.085, -.07, -.01), (0, -.092, -.04), (.085, -.07, -.01)], [.007, .013, .007], e, 3); g.lid.append(e)
    def dorme(sim=True):
        for o, l in zip(g.olhos, g.lid): o.scale = (.001,) * 3 if sim else (1, 1, 1); l.scale = (1, 1, 1) if sim else (.001,) * 3
    g.dorme = dorme; dorme(); return g


def telhas(y0, z0, n=7, larg=7, x0=0, nome="telha"):
    m = mat(nome, (.24, .065, .03), .7, bump=.8, escala=14, cor2=(.11, .035, .02))
    for i in range(int(larg / .26)):
        x = x0 - larg / 2 + i * .26
        for j in range(n): tubo(m, [(x, y0 + j * .34, z0 + j * .17 + .05), (x, y0 + (j + 1) * .34 + .06, z0 + (j + 1) * .17)], [.12, .1], res=4)


def noite_fora(semente=3, lua=(1.6, 20, 7.5), r=1.5):
    NEVOA.update(cor=(.02, .04, .09), k=.018); ceu("noite"); ceu_lua(lua, r, f=1.3)
    piso_molhado((0, 0, 0), (14, 9), cor=(.04, .035, .05), rug=.1, nome="laje")
    telhas(4.4, -.1); telhas(9, -.6, 6, 12, 1.5, "telha2")
    q = mat("chamine", (.14, .07, .05), .9, bump=1, escala=9)
    for x, y, h in ((-2.3, 3.6, 2.0), (2.6, 4.2, 1.5)): caixa(q, (x, y, h / 2), (.6, .6, h)); caixa(q, (x, y, h + .08), (.8, .8, .16))
    return particulas("poeira", 60, semente=semente)


def quarto(hora="noite", leito=True):
    """Parede do fundo com janela em y=1.9; cama atravessada (cabeceira em -x)."""
    NEVOA.update(cor=(.03, .035, .06), k=.012); ceu(hora)
    pa = mat("parede" + hora, (.13, .17, .22) if hora != "tarde" else (.42, .2, .08), .9, bump=.3, escala=18)
    mad = mat("madq", (.14, .06, .025), .55, bump=.5, escala=5, estica=(.5, 4, 4))
    caixa(mad, (0, -.5, -.11), (9, 6, .2))
    for x, z, sx, sz in ((-2.85, 3.5, 4.1, 7.2), (3.15, 3.5, 3.5, 7.2), (.3, .7, 2.3, 1.6), (.3, 5.0, 2.5, 4.2)): caixa(pa, (x, 1.95, z), (sx, .16, sz))
    for x, z, sx, sz in ((.3, 1.52, 2.35, .09), (.3, 2.9, 2.35, .09), (-.82, 2.2, .09, 1.4), (1.42, 2.2, .09, 1.4), (.3, 2.2, .05, 1.4)): caixa(mad, (x, 1.86, z), (sx, .12, sz))
    cor = mat("cortina" + hora, (.45, .09, .07), .9, bump=.4, escala=20, luz_dentro=.35)
    for k, x in ((-1, -1.05), (1, 1.65)):
        for i in range(3): tubo(cor, [(x + k * i * .12, 1.74, 3.0), (x + k * i * .12 - k * .05, 1.72, 2.1), (x + k * i * .12, 1.74, 1.15)], [.085, .065, .1])
    if leito:
        caixa(mad, (0, .25, .3), (3.3, 1.35, .3)); caixa(mad, (-1.72, .25, .65), (.14, 1.4, 1.1))
        caixa(mat("colchao", (.6, .58, .5), .9, bump=.4, escala=22), (0, .25, .55), (3.2, 1.3, .24))
        bola(mat("travesseiro", (.72, .7, .62), .9, bump=.5, escala=12), (-1.25, .25, .74), (.36, .5, .14))


def deitado(barriga=1.25):
    """Rapaz de barriga pra cima, cabeca no travesseiro."""
    g = rapaz((.98, .2, .98), 0, 1.25, barriga); g.raiz.rotation_euler = (-pi / 2, 0, pi / 2)
    for i, k in enumerate((-1, 1)): g.bracos[i].rotation_euler = (0, -k * .42, 0)
    return g


def ronco(g, t):
    g.corpo.scale = (1, 1 + .07 * sin(t * 2.4), 1); g.falar(.05, .018 + .022 * max(0, sin(t * 2.4)))


def relogio(loc, esc=1):
    e = vazio(loc); e.scale = (esc,) * 3; v = mat("sino", (.55, .04, .03), .25); ouro = mat("latao", (.7, .45, .08), .3); pre = mat("preto", (.004,) * 3, .1)
    disco(v, (0, 0, .25), (.23, .23, .14), (pi / 2, 0, 0), e); disco(mat("mostrador", (.8, .78, .68), .6), (0, -.075, .25), (.19, .19, .02), (pi / 2, 0, 0), e)
    tubo(pre, [(0, -.092, .25), (0, -.092, .39)], [.012, .007], e); tubo(pre, [(0, -.092, .25), (-.08, -.092, .19)], [.015, .01], e)
    for k in (-1, 1): bola(ouro, (k * .15, 0, .48), (.09, .08, .065), (0, k * .5, 0), e); tubo(ouro, [(k * .12, 0, .09), (k * .18, 0, 0)], [.025, .02], e)
    bola(ouro, (0, 0, .52), .03, pai=e); return e


def mesinha(x, y):
    m = mat("madq2", (.2, .09, .035), .5, bump=.5, escala=6)
    caixa(m, (x, y, .72), (.8, .6, .09))
    for a in (-.32, .32):
        for b in (-.22, .22): caixa(m, (x + a, y + b, .36), (.08, .08, .72))


def texto(s, loc, tam, m, rot=(pi / 2, 0, 0)):
    c = bpy.data.curves.new("tx", "FONT"); c.body = s; c.size = tam; c.align_x = "CENTER"; c.align_y = "CENTER"; c.space_line = 1.25; c.offset = tam * .018
    o = bpy.data.objects.new("tx", c); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; c.materials.append(m); return o


def bracos(g, x, cot, abre=.2):
    for i, k in enumerate((-1, 1)): g.bracos[i].rotation_euler = (x, -k * abre, 0); g.cotov[i].rotation_euler = (cot, 0, 0)


# ------------------------------------------------------------ planos
def nasceu(D):
    po = noite_fora(2, (1.25, 20, 6.6), 1.7); g = pisadeira((0, 0, 0)); bracos(g, -.9, -1.9)
    luz("AREA", (2, 2.5, 3), 180, LUAR, 1.4, (0, 0, 1.6)); luz("AREA", (-1.8, -2.4, 1.2), 45, (.55, .9, .6), 1.2, (0, 0, 1.6)); luz("AREA", (1.4, -2.6, 2.2), 30, QUENTE, 1.2, (0, 0, 1.6)); k = Camera(52, g.cab, 2)
    def anim(t, u):
        po(t); a = suave(.05, .4, t); g.olhar(.5 * (1 - suave(.25, .55, t)), 0, abre=.35 + .65 * a, raiva=.6); g.falar(.1, .02, t > .7); g.cab.rotation_euler = (.05, .12 * suave(.6, 1.1, t), 0)
        k.solta((.1, mix(-3.4, -2.6, suave(0, .8, t)) + .15 * u, 1.62), (0, 0, 1.66), t)
    return anim


def unhas(D):
    po = noite_fora(5); g = pisadeira((0, 0, 0), .3)
    luz("AREA", (-2.5, 2, 2.4), 170, LUAR, 1.2, (0, 0, .5)); luz("AREA", (1.6, -2.4, 1), 45, (.7, .85, 1), 1, (0, 0, .4)); luz("AREA", (1.5, 1, 1.5), 30, QUENTE, .8, (0, 0, .3)); k = Camera(62, None)
    def anim(t, u):
        po(t); s = suave(.38, .6, u); g.andar(t * 4, .18, .2); bracos(g, -.25 - .9 * s, -.5 - 1.2 * s, .35); g.olhar(0, -.4, raiva=.5); g.falar(.08, .015, True)
        q = suave(.45, .85, u); k.solta((mix(.5, .25, q), mix(-2.1, -3.3, q), mix(.3, 1.3, q)), (0, -.1, mix(.28, 1.35, q)), t)
    return anim


def telhado(D):
    po = noite_fora(7, (.6, 20, 5.2), 2.3); telhas(-.3, -.35, 4, 6, 0, "telha3"); g = pisadeira((0, .75, .48), 0, 1.15)
    luz("AREA", (1.5, 4, 4), 320, LUAR, 2, (0, .8, 1.4)); luz("AREA", (-2, -2.5, 2.5), 60, (.45, .55, 1), 1.6, (0, .8, 1.2)); luz("POINT", (-1.6, 1.6, .7), 30, QUENTE, .2); k = Camera(34, None)
    def anim(t, u):
        po(t); x = mix(-.55, .2, u); g.raiz.location.x = x; g.raiz.rotation_euler.z = .5; g.andar(t * 7, .45, .2); g.corpo.rotation_euler.x = .3; bracos(g, -.8, -1.3, .3); g.olhar(-.5, -.3, raiva=.5); g.falar(.08, .015, True)
        k.solta((.3, -4.6, mix(.75, .95, u)), (0, .7, 1.45), t)
    return anim


def pisa(D):
    quarto("noite"); h = deitado(1.2); g = pisadeira((-.15, .2, 2.1), .35, .95); po = particulas("poeira", 60)
    facho((1.5, 2.4, 3.3), (-.2, .1, .7), .18, .75, LUAR, .3); luz("AREA", (.6, 1.4, 2.8), 70, LUAR, 1, (0, 0, 1)); luz("AREA", (-1.6, -2.4, 2.4), 55, (.5, .6, 1), 1.6, (0, 0, 1)); luz("AREA", (2, -1.5, 1.4), 20, QUENTE, 1, (-.3, 0, 1)); k = Camera(32, None)
    def anim(t, u):
        po(t); d = suave(.3, .72, u); z = mix(2.3, 1.19, d * d); g.raiz.location.z = z; ap = suave(.72, .76, u) * (1 - suave(.8, .95, u)); ronco(h, t); h.corpo.scale = (1, 1 - .25 * ap, 1); h.dorme(u < .73); h.olhar(0, 0, susto=1)
        if u >= .73: h.falar(.08, .07)
        bracos(g, -.3 - .9 * d, -.8, .8); g.olhar(-.3, -.6, raiva=.7); g.falar(.09, .02, True)
        k.solta((.2, mix(-4.6, -4.2, u), 2.0), (-.1, .2, 1.45), t)
    return anim


def janta(D):
    quarto("tarde", False); g = rapaz((0, .45, 0), 0, 1.3, .9); g.dorme(False); mesa = mat("toalha", (.75, .68, .5), .9, bump=.3, escala=20)
    caixa(mesa, (0, -.35, .8), (2.3, .9, .1)); po = particulas("polen", 40)
    prato = mat("prato", (.8, .8, .78), .2); fei = mat("feijao", (.035, .012, .008), .25, bump=1, escala=18, cor2=(.11, .035, .015)); lin = mat("linguica", (.28, .05, .02), .4)
    for i in range(3):
        z = .87 + i * .055; disco(prato, (-.78, -.4, z), (.27, .27, .025)); disco(prato, (-.78, -.4, z + .025), (.2, .2, .03))
    disco(prato, (0, -.45, .88), (.34, .34, .03)); bola(fei, (0, -.45, .9), (.27, .27, .09))
    for i in range(5): tubo(lin, [(-.15 + i * .07, -.52, .97), (-.1 + i * .07, -.4, .99)], [.028, .028])
    bola(mat("panela", (.02, .02, .022), .35), (.78, -.3, 1.02), (.32, .32, .2)); bola(fei, (.78, -.3, 1.17), (.26, .26, .05))
    col = vazio((0, -.08, -.02), g.maos[1]); m = mat("colher", (.6, .6, .65), .2); tubo(m, [(0, 0, 0), (0, -.02, .14)], [.015, .012], col); bola(m, (0, -.02, .17), (.055, .035, .06), pai=col)
    luz("AREA", (.8, 1.5, 3), 120, (1, .45, .15), 1, (0, 0, 1.3)); luz("AREA", (-1.8, -2.4, 2.6), 80, (1, .78, .55), 1.6, (0, 0, 1.2)); luz("AREA", (2.2, -1.6, 1.8), 30, (1, .6, .4), 1, (0, 0, 1.2)); k = Camera(34, None)
    def anim(t, u):
        po(t); c = .5 + .5 * sin(t * 9)
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-.55 - (.45 * c if i else 0), -q * .35, 0); g.cotov[i].rotation_euler = (-1.0 - (1.0 * c if i else 0), 0, -q * .45 * (c if i else 0))
        g.olhar(0, -.3 * (1 - c), abre=.55 + .45 * c); g.falar(.08, .01 + .06 * suave(.6, 1, c)); g.cab.rotation_euler = (.14 * (1 - c), .05 * sin(t * 4), 0); g.corpo.scale = (1 + .1 * u, 1 + .14 * u, 1)
        k.solta((.25, mix(-4.5, -4.0, u), 2.0), (0, 0, 1.28), t)
    return anim


def deita(D):
    quarto("noite"); h = deitado(1.55); h.dorme(False); po = particulas("poeira", 50)
    facho((1.5, 2.4, 3.3), (-.5, 0, .7), .18, .8, LUAR, .28); luz("AREA", (.6, 1.4, 2.8), 80, LUAR, 1, (0, 0, 1)); luz("AREA", (-1.6, -2.2, 2.6), 70, (.55, .65, 1), 1.6, (-.4, 0, 1)); luz("POINT", (-2, -.6, 1.4), 22, QUENTE, .2); k = Camera(34, None)
    def anim(t, u):
        po(t); d = suave(.55, .8, u); h.olhar(.15 * sin(t * 2), 0, abre=1 - .9 * d); h.dorme(u > .8); ronco(h, t)
        if u < .55: h.falar(.06, .01, True)
        k.solta((mix(-.1, -.3, u), mix(-4.5, -3.9, u), 2.6), (-.15, .2, 1.0), t)
    return anim


def bilhete(D):
    quarto("noite", False); mesinha(0, 0); relogio((.27, .14, .77), .55)
    pap = mat("papel", (.72, .66, .42), .8, bump=.2, escala=30); tinta = mat("tinta", (.02, .02, .09), .6)
    p = vazio((-.04, -.22, 1.19)); p.rotation_euler = (-.07, .04, 0); caixa(pap, (0, 0, 0), (.62, .025, .82), pai=p)
    o = texto("DONA\nPISADEIRA,\nPROVA ÀS 7.\nME ACORDA!", (0, -.02, 0), .086, tinta); o.parent = p
    disco(mat("vela", (.8, .7, .5), .6), (-.36, .05, .88), (.045, .045, .24)); gota(mat_fogo(), (-.36, .05, 1.0), (.025, .025, .1))
    l = luz("POINT", (-.42, -.35, 1.3), 14, (1, .55, .2), .1); luz("AREA", (1.4, -1.6, 2.4), 25, LUAR, 1.2, (0, 0, 1)); luz("AREA", (.6, 1.3, 2.6), 60, LUAR, 1, (0, 0, 1)); po = particulas("poeira", 30, (-1, 1, -1, 1, .5, 2.4)); k = Camera(62, p, 2.2)
    def anim(t, u):
        po(t); l.data.energy = 14 * (1 + .12 * sin(t * 12)); k.solta((mix(.22, .04, u), mix(-3.4, -2.75, suave(0, .7, u)), 1.36), (0, -.2, 1.15), t, .008)
    return anim


def espia(D):
    quarto("noite", False); g = pisadeira((0, 0, 0)); po = particulas("poeira", 40)
    p = vazio((0, -.12, .5), g.corpo); caixa(mat("papel", (.72, .66, .42), .8), (0, -.28, -.17), (.34, .02, .24), pai=p); bracos(g, -.7, -1.5, -.05)
    tx = texto("ME\nACORDA!", (0, -.295, -.17), .066, mat("tinta", (.02, .02, .09), .6)); tx.parent = p
    luz("AREA", (.6, 1.4, 3), 130, LUAR, 1, (0, 0, 1.6)); luz("AREA", (-1.6, -2.2, 1), 40, QUENTE, 1, (0, 0, 1.5)); luz("AREA", (1.8, -2, 2.4), 25, LUAR, 1.2, (0, 0, 1.5)); k = Camera(52, g.cab, 2)
    def anim(t, u):
        po(t); s = suave(.2, .55, u); g.olhar(.2 * (1 - s), -.6 * (1 - s), abre=1, susto=s); g.sor.scale = (.001,) * 3; g.falar(.04, .012 + .04 * s); g.cab.rotation_euler = (.3 * (1 - s), .14 * s, 0)
        k.solta((.15, mix(-3.1, -2.7, u), 1.65), (0, 0, 1.58), t)
    return anim


def alarme(D):
    quarto("noite"); h = deitado(1.3); mesinha(.35, -.75); r = relogio((.35, -.75, .76), 1.05); po = particulas("faisca", 14, (.0, .7, -1, -.6, 1.2, 1.7))
    luz("AREA", (.6, 1.4, 2.8), 70, LUAR, 1, (0, 0, 1)); luz("AREA", (1.6, -2.4, 2.4), 60, (.7, .75, 1), 1.4, (0, -.3, 1)); luz("POINT", (-.5, -1.2, 1.5), 18, QUENTE, .2); k = Camera(38, r, 2.4)
    def anim(t, u):
        po(t); ronco(h, t); v = 1 - suave(.85, 1, u); r.rotation_euler.y = .22 * sin(t * 55) * v; r.location.x = .35 + .025 * sin(t * 47) * v; r.location.z = .77 + .04 * abs(sin(t * 33)) * v
        k.solta((.45, mix(-3.7, -3.4, u), 1.9), (-.05, -.2, 1.08), t, .02)
    return anim


def galo(D):
    NEVOA.update(cor=(.12, .08, .1), k=.012); ceu("manha", .55); telhas(.1, -.75, 6, 8); po = particulas("polen", 50)
    pn = mat("pena", (.6, .1, .02), .55, bump=.6, escala=22, luz_dentro=.35); vd = mat("cauda", (.02, .12, .09), .35, luz_dentro=.35); am = mat("bico", (.9, .5, .03), .4); vm = mat("crista", (.7, .02, .01), .5); pre = mat("preto", (.004,) * 3, .1); br = mat("branco", (.92, .9, .86), .18)
    g = vazio((0, .1, .32)); bola(pn, (.05, 0, .42), (.38, .28, .33), (0, .35, 0), g)
    for i in range(7): a = i / 6; tubo(vd if i % 2 else pn, [(.3, 0, .5), (.55 + .15 * a, (i - 3) * .04, 1.15 - .15 * a), (.75 + .25 * a, (i - 3) * .06, .85 - .5 * a)], [.07, .045, .006], g, 3)
    for y in (-.1, .1): tubo(am, [(.02, y, .15), (0, y, -.12)], [.03, .025], g); [tubo(am, [(0, y, -.12), (-.14, y + d, -.14)], [.022, .008], g, 3) for d in (-.07, 0, .07)]
    pz = vazio((-.2, 0, .6), g); tubo(pn, [(0, 0, -.1), (-.08, 0, .15), (-.1, 0, .32)], [.17, .11, .1], pz); c = vazio((-.11, 0, .39), pz); bola(pn, (0, 0, 0), (.15, .13, .14), pai=c)
    for i in range(4): bola(vm, (-.08 + i * .06, 0, .15 + .025 * sin(i)), (.045, .03, .065), pai=c)
    bola(vm, (-.11, 0, -.13), (.035, .03, .08), pai=c)
    for y in (-1, 1): bola(br, (-.07, y * .11, .03), .04, pai=c, seg=14); bola(pre, (-.085, y * .14, .03), .022, pai=c, seg=12)
    cima = gota(am, (-.12, 0, 0), (.055, .055, .18), (0, -pi / 2, 0), c); baixo = gota(am, (-.11, 0, -.045), (.04, .045, .13), (0, -pi / 2, 0), c)
    luz("AREA", (-2.5, -2, 2.5), 45, (1, .7, .5), 1.4, (0, 0, 1)); luz("AREA", (2, 1.5, 2), 55, (1, .5, .2), 1, (0, 0, 1)); k = Camera(46, c, 2.4)
    def anim(t, u):
        po(t); s = suave(.08, .28, u); pz.rotation_euler.y = .25 * s + .03 * sin(t * 30) * s; baixo.rotation_euler.y = -pi / 2 - .6 * s * (.7 + .3 * sin(t * 25)); cima.rotation_euler.y = -pi / 2 + .3 * s; g.scale = (1 + .04 * sin(t * 18) * s,) * 3
        k.solta((-.1, mix(-3.3, -3.0, u), 1.15), (.05, 0, 1.0), t)
    return anim


def voto(D):
    quarto("manha"); h = deitado(1.3); g = pisadeira((-.1, .2, 1.32), .35, .95); po = particulas("polen", 45)
    facho((1.5, 2.4, 3.3), (-.5, 0, .7), .18, .75, (1, .65, .35), .22)
    luz("AREA", (.6, 1.4, 2.8), 70, (1, .6, .35), 1, (0, 0, 1)); luz("AREA", (-1.8, -2.4, 2.6), 60, (.75, .75, 1), 1.6, (0, 0, 1.2)); luz("AREA", (2, -1.8, 1.8), 30, QUENTE, 1, (0, 0, 1.3)); k = Camera(34, None)
    def anim(t, u):
        po(t); ronco(h, t); s = suave(.05, .3, u); g.pernas[1].rotation_euler.x = -1.2 * s + .12 * sin(t * 4) * s; g.joelhos[1].rotation_euler.x = 1.0 * s; bracos(g, -.3, -.6, .75 + .08 * sin(t * 4))
        g.olhar(.7 * sin(t * 2.2), -.4, susto=.3); g.falar(.06, .014); g.raiz.location.z = 1.32 + .025 * sin(t * 4)
        k.solta((.25, mix(-4.5, -4.0, u), 1.85), (-.15, .2, 1.55), t)
    return anim


def embora(D):
    quarto("manha"); h = deitado(1.3); g = pisadeira((.3, 1.45, 1.42), -.25, .9); po = particulas("polen", 60); re = relogio((-1.55, -.3, .68), .7)
    luz("AREA", (.6, 3, 3), 180, (1, .6, .35), 1.2, (0, 1, 1.6)); luz("AREA", (-1.8, -2.4, 2.6), 75, (.75, .75, 1), 1.6, (0, .3, 1.2)); luz("AREA", (2, -1.8, 1.8), 35, QUENTE, 1, (0, 1, 1.8)); k = Camera(32, None)
    def anim(t, u):
        po(t); ronco(h, t); g.cab.rotation_euler = (0, 0, -.35 * suave(.3, .7, u)); g.olhar(-.6, -.6, abre=.8); g.falar(.06, .012); bracos(g, -.4, -.7, .9); g.raiz.location.z = 1.42 + .03 * sin(t * 3)
        k.solta((-.1, mix(-4.4, -5.0, u), 2.0), (0, .4, 1.55), t)
    return anim


CENAS = dict(nasceu=nasceu, unhas=unhas, telhado=telhado, pisa=pisa, janta=janta, deita=deita, bilhete=bilhete, espia=espia, alarme=alarme, galo=galo, voto=voto, embora=embora)
