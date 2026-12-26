"""Voce nasceu como o Mapinguari: 14 planos."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][n] - .06
    def ini(i): return F[i]["ini"] - .05
    c = [("nasceu", 0), ("corpo", ini("corpo")), ("barriga", w("corpo", "contam")), ("foge", ini("cheiro")), ("velha", ini("velha")), ("ruge", ini("ruge")),
         ("sorri", w("ruge", "ela")), ("abraco", ini("abraco")), ("nariz", ini("nariz")), ("rio", ini("rio")), ("pavor", w("rio", "segundo") - .25), ("ponte", ini("voto")),
         ("estala", w("voto", "madeira") - .15), ("voto", w("voto", "escreva"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas
class Mapi:
    def __init__(s, loc=(0, 0, 0), giro=0):
        s.raiz = vazio(loc); s.raiz.rotation_euler = (0, 0, giro); s.corpo = vazio((0, 0, 0), s.raiz); C = s.corpo
        pelo = mat("mpelo", (.16, .065, .025), .95, bump=1, escala=18, cor2=(.3, .14, .05)); claro = mat("mpelo2", (.27, .13, .05), .9, bump=.6, escala=25)
        couro = mat("mcouro", (.34, .17, .1), .6, bump=.4, escala=20); unha = mat("munha", (.7, .6, .38), .35); preto = mat("preto", (.004,) * 3, .1)
        bola(pelo, (0, 0, 1.6), (.9, .72, 1.0), pai=C, seg=48); bola(pelo, (0, .02, 2.55), (.66, .56, .6), pai=C, seg=48)
        bola(couro, (0, -.43, 2.66), (.4, .17, .37), pai=C)
        s.olho = vazio((0, -.57, 2.73), C); bola(mat("branco", (.92, .9, .86), .18), (0, 0, 0), (.23, .12, .23), pai=s.olho)
        s.pup = vazio((0, 0, 0), s.olho); bola(mat("miris", (1, .55, .02), .2, emis=.5), (0, -.105, 0), (.12, .035, .125), pai=s.pup); bola(preto, (0, -.138, 0), (.058, .02, .068), pai=s.pup); bola(mat("brilho", (1, 1, 1), .1, emis=1.5), (-.04, -.16, .045), .022, pai=s.pup, seg=12)
        s.sob = vazio((0, -.66, 3.02), C); tubo(pelo, [(-.33, .08, -.04), (0, -.04, .04), (.33, .08, -.04)], [.04, .09, .04], s.sob)
        bola(couro, (0, -.6, 2.4), (.14, .1, .09), pai=C); [bola(preto, (k * .055, -.695, 2.4), (.03, .012, .022), pai=C, seg=12) for k in (-1, 1)]
        for k in (-1, 1): bola(pelo, (k * .66, .05, 2.75), (.14, .09, .17), pai=C); bola(couro, (k * .68, -.03, 2.75), (.08, .04, .1), pai=C)
        # boca da barriga
        s.boca = vazio((0, -.7, 1.45), C); s.lab = bola(mat("mlabio", (.24, .04, .03), .5), (0, .02, 0), (.47, .1, .2), pai=s.boca); s.fundo = bola(mat("mfundo", (.05, .003, .006), .7), (0, -.035, 0), (.41, .09, .15), pai=s.boca)
        s.lingua = bola(mat("mlingua", (.55, .06, .08), .4), (0, -.1, -.08), (.2, .06, .05), pai=s.boca); s.dentes = []
        for lado in (1, -1):
            for i in range(6):
                x = -.3 + i * .12; s.dentes.append((gota(unha, (x, -.12, 0), (.045, .032, .11), (pi if lado > 0 else 0, 0, 0), s.boca), lado, x))
        R = random.Random(6)
        for cz, rx, ry, rz, n in ((1.6, .9, .72, 1.0, 520), (2.55, .66, .56, .6, 260)):
            for i in range(n):
                a = R.uniform(0, 2 * pi); z = R.uniform(-.92, 1); q = math.sqrt(1 - z * z); p = Vector((rx * q * cos(a), ry * q * sin(a), cz + rz * z))
                if p.y < -.25 and abs(p.x) < .57 and (1.0 < p.z < 1.86 or 2.2 < p.z < 3.12): continue
                d = Vector((p.x * .5, p.y * .5, -.75)).normalized(); gota(R.choice((pelo, pelo, claro)), p, (.06, .05, R.uniform(.18, .3)), d.to_track_quat("Z", "Y").to_euler(), C)
        s.bracos = []
        for k in (-1, 1):
            a = vazio((k * .76, 0, 2.15), C); s.bracos.append(a); a.rotation_euler = (0, -k * .2, 0)
            tubo(pelo, [(0, 0, .05), (k * .2, 0, -.55), (k * .2, -.08, -1.15)], [.27, .2, .17], a); bola(pelo, (0, 0, 0), .29, pai=a); bola(couro, (k * .2, -.1, -1.25), (.19, .17, .2), pai=a)
            for j in range(3): tubo(unha, [(k * .2 + (j - 1) * .1, -.16, -1.34), (k * .2 + (j - 1) * .12, -.3, -1.46), (k * .2 + (j - 1) * .12, -.3, -1.62)], [.045, .03, .004], a, 3)
        s.pernas = []
        for k in (-1, 1):
            a = vazio((k * .42, 0, .95), s.raiz); s.pernas.append(a); tubo(pelo, [(0, 0, .1), (k * .03, 0, -.4), (k * .03, 0, -.82)], [.34, .24, .2], a); bola(couro, (k * .04, -.14, -.86), (.25, .38, .11), pai=a)
            for j in range(3): bola(unha, (k * .04 + (j - 1) * .13, -.5, -.89), (.045, .08, .045), pai=a, seg=12)
        s.rosto = vazio((0, -.7, 2.73), C); s.olhar(); s.falar(.15)

    def olhar(s, x=0, z=0, abre=1, raiva=0, susto=0):
        s.olho.scale = (1 + .12 * susto, 1, max(.07, abre * (1 + .15 * susto))); s.pup.location = (x * .08, 0, z * .08); s.pup.scale = (1 - .4 * susto, 1, 1 - .4 * susto)
        s.sob.location.z = 3.03 - .07 * raiva + .1 * susto - .08 * (1 - min(1, abre))

    def falar(s, a):        # 0 fechada, 1 escancarada
        h = .04 + .34 * a; s.lab.scale = (.47, .1, h + .05); s.fundo.scale = (.41, .09, h); s.lingua.location.z = -h * .6; s.lingua.scale = (.2, .06, .02 + .08 * a)
        for o, lado, x in s.dentes: o.location.z = lado * h * math.sqrt(1 - (x / .44) ** 2) * .98


def velha(loc=(0, 0, 0), giro=0, esc=1.22):
    g = Gente(loc, giro, esc, pele=(.48, .24, .13), roupa=(.28, .1, .42), calca=(.16, .06, .25), cabeca=.82, descalco=False, nome="vel", sobr=(.55, .55, .55)); g.orelhas()
    c = mat("vcabelo", (.62, .62, .66), .7, bump=.8, escala=30); bola(c, (0, .06, .1), (.4, .35, .33), pai=g.cab, seg=40); bola(c, (0, .14, .48), (.17, .16, .14), pai=g.cab)
    for a in (-1, -.5, 0, .5, 1): bola(c, (.34 * sin(a), .02 - .3 * cos(a), .26), (.11, .07, .08), (0, -.4 * a, a), g.cab, 18)
    s = mat("vsaia", (.28, .1, .42), .9, bump=.35, escala=30); tubo(s, [(0, 0, .14), (0, 0, -.06), (0, 0, -.28)], [.19, .25, .33], g.corpo, 10)
    bola(mat("vxale", (.85, .4, .08), .9, bump=.5, escala=30), (0, 0, .37), (.24, .18, .11), pai=g.corpo)
    g.falar(sorriso=True); g.olhar(abre=.3); return g


def floresta(semente, cor, k=.035, forca=1.4):
    NEVOA.update(cor=cor, k=k); return mata(semente, [(0, -9, 0, 3, 2.3)], nev=(cor, k), ceu=cor, forca=forca)


def tres(sol, cs, frente, cf, alvo=(0, 0, 2), contra=(.45, .65, 1), ec=220):
    luz("AREA", (-3, -3.5, 4), frente, cf, 2.2, alvo); luz("AREA", (3.5, -2, 3), sol, cs, 2, alvo); luz("AREA", (1, 3.5, 4.5), ec, contra, 2, alvo)


def rio(cor, k, forca=1.4):
    NEVOA.update(cor=cor, k=k); w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True
    bg = next(q for q in w.node_tree.nodes if q.type == "BACKGROUND"); bg.inputs[0].default_value = (*cor, 1); bg.inputs[1].default_value = forca; r = random.Random(9)
    agua = mat("agua", (.015, .09, .12), .12, bump=.5, escala=3, spec=.8); terra = mat("barranco", (.07, .045, .02), .9, bump=1, escala=4, cor2=(.05, .11, .025)); tab = mat("tabua", (.2, .1, .04), .8, bump=.8, escala=8, estica=(1, 6, 1))
    caixa(agua, (0, 10, -.5), (60, 50, .4))
    for sx in (-1, 1): caixa(terra, (sx * 7.6, 8, -.35), (10, 30, 1.3))
    P = [caixa(tab, (-2.6 + i * .325, 0, .34), (.29, 1.2, .09), (0, 0, r.uniform(-.05, .05))) for i in range(17)]
    for y in (-.55, .55):
        for x in (-2.6, -.9, .9, 2.6): tubo(tab, [(x, y, -.6), (x, y, 1.15 if y > 0 else .5)], [.06, .05])
    tubo(mat("corda", (.3, .2, .08), .9), [(-2.6, .55, 1.1), (0, .55, .85), (2.6, .55, 1.1)], [.025] * 3)
    for i in range(14):
        x = r.choice((-1, 1)) * r.uniform(3.4, 8); arvore(x, r.uniform(2.5, 16), r.uniform(.18, .35), r.uniform(5, 8), r, False)
    copa = mat("copa", (.02, .08, .025), .9, bump=1, escala=3, cor2=(.05, .14, .04))
    for i in range(16): bola(copa, (-12 + i * 1.6, r.uniform(20, 26), r.uniform(0, 1.6)), r.uniform(1.2, 2.4), seg=20)
    for sx in (-1, 1):
        for i in range(8): moita(sx * r.uniform(3, 4.6), r.uniform(-.8, 5), r.uniform(.5, .9), r)
    return P


# ------------------------------------------------------------ planos
def nasceu(D):
    floresta(3, (.012, .035, .06), .05); m = Mapi(); tres(130, (1, .55, .2), 60, (.5, .8, .75), (0, -.5, 2.6), ec=280); k = Camera(52, m.rosto, 2.4)
    def anim(t, u):
        a = suave(.08, .38, t); m.olhar(.3 * sin(t * 2.2) * suave(.7, 1, t), 0, abre=a, raiva=.5); m.falar(.2); k.solta((.1, mix(-4.6, -3.9, suave(0, 1, u)), 2.6), (0, -.4, 2.3), t)
    return anim


def corpo(D):
    floresta(5, (.02, .06, .08)); m = Mapi(); tres(240, (1, .7, .4), 90, (.6, .8, 1), ec=350); k = Camera(32, m.rosto, 3.5)
    def anim(t, u):
        m.olhar(.5 * sin(t * 2), 0, raiva=.3); m.falar(.1)
        for i, q in enumerate((-1, 1)): m.bracos[i].rotation_euler = (-.2 * sin(t * 2 + i), -q * (.2 + .5 * suave(.1, .5, u)), 0)
        k.solta((.4, mix(-7.6, -6.4, u), mix(1.0, 1.8, u)), (0, 0, mix(1.6, 2.1, u)), t)
    return anim


def barriga(D):
    floresta(7, (.025, .04, .05)); m = Mapi(); tres(150, (1, .5, .25), 70, (.7, .8, 1), (0, -.6, 1.4)); k = Camera(45, m.boca, 2.5)
    def anim(t, u):
        a = suave(.3, .55, u); m.falar(a * (.85 + .15 * sin(t * 9))); k.solta((.2, mix(-5.0, -3.9, u), 1.5), (0, -.5, 1.5), t)
    return anim


def foge_(D):
    floresta(11, (.09, .14, .08), .04, 1.6); m = Mapi((0, 3.6, 0)); tres(400, (1, .85, .5), 160, (.8, .9, 1), (0, 0, 1))
    cp = [capivara((0, 0, 0), 0, e) for e in (1, .85, .7)]; fu = fumaca(9, (-1.6, 1.6, 2.2, 3.4, .5, 2.8), (.2, .3, .05), op=.3); k = Camera(29, None)
    def anim(t, u):
        fu(t); m.falar(.15); m.olhar(.6 * sin(t * 3), -.5)
        for i, e in enumerate(cp):
            s = -1 if i != 1 else 1; e.location = (s * t * (.75 + .15 * i) + (-.3, .3, .2)[i], (.2, -.6, 1.3)[i], .1 * abs(sin(t * 12 + i))); e.rotation_euler.z = s * pi / 2
        k.solta((0, -6.6, 1.9), (0, 1, 1.35), t)
    return anim


def velha_(D):
    floresta(13, (.45, .2, .07), .035, 1.3); g = velha(); tres(260, (1, .6, .22), 90, (1, .85, .7), (0, 0, 1.4), (1, .5, .2), 300); k = Camera(38, g.cab, 2.8)
    def anim(t, u):
        y = 1.6 - 1.6 * suave(0, .8, u); g.raiz.location.y = y; g.andar(t * 7 * (1 - suave(.7, .85, u)), .35, .2)
        a = suave(.7, .8, u); g.olhar(.6 * sin(t * 4) * a, 0, abre=.22); g.falar(sorriso=True); g.cab.rotation_euler = (.1, .1 * sin(t * 2), .25 * sin(t * 3) * a)
        k.solta((.3, -4.6, 1.5), (0, y * .4, 1.3), t)
    return anim


def ruge(D):
    floresta(17, (.14, .025, .02), .04); m = Mapi(); tres(300, (1, .3, .08), 80, (1, .7, .6), (0, -.4, 2), (1, .2, .1), 350); k = Camera(30, m.rosto, 4)
    def anim(t, u):
        a = suave(0, .25, u); m.corpo.location.x = sin(t * 45) * .02 * a; m.falar(a); m.olhar(0, 0, abre=1, raiva=1)
        for i, q in enumerate((-1, 1)): m.bracos[i].rotation_euler = (-.6 * a, -q * (.2 + 1.5 * a), 0)
        k.solta((.1, mix(-6.8, -5.4, a), .9), (0, 0, 1.95), t, .012 + .05 * a * (1 - u))
    return anim


def sorri(D):
    floresta(19, (.4, .18, .09), .045); g = velha(); tres(120, (1, .6, .25), 55, (1, .85, .75), (0, 0, 1.5), (1, .6, .3), 250); k = Camera(62, g.cab, 2)
    def anim(t, u):
        v = 1 - suave(0, .5, u); g.cab.rotation_euler = (-.05 - .08 * v, .13 * suave(.2, .6, u), .03 * sin(t * 30) * v); g.olhar(abre=.14); g.falar(sorriso=True); k.solta((.1, mix(-3.4, -3.0, u), 1.62), (0, 0, 1.6), t)
    return anim


def abraco(D):
    floresta(23, (.3, .2, .1), .03, 1.5); m = Mapi((0, .2, 0)); g = velha((0, -1.0, 0), pi); tres(280, (1, .65, .3), 130, (1, .88, .75), (0, -.5, 1.7), (1, .55, .2), 300); k = Camera(34, m.rosto, 3.5)
    def anim(t, u):
        a = suave(0, .25, u); g.raiz.location.y = -1.5 + .55 * a
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (-1.5 * a, -q * .75 * a, 0); g.cotov[i].rotation_euler.x = -.2
        g.raiz.rotation_euler.z = pi - .95 * suave(.25, .45, u); g.falar(.06, .015 + .035 * abs(sin(t * 11))); g.olhar(abre=.18)
        m.olhar(.3 * sin(t * 7) * a, -.7, susto=a); m.falar(.12)
        for i, q in enumerate((-1, 1)): m.bracos[i].rotation_euler = (-.25 * a, -q * (.2 + .7 * a), 0)
        k.solta((mix(2.4, 1.4, u), mix(-6.4, -5.6, u), 2.0), (0, -.4, 1.85), t)
    return anim


def nariz(D):
    floresta(29, (.3, .13, .16), .045); g = velha(); tres(130, (1, .45, .4), 60, (.9, .8, 1), (0, 0, 1.5), (.7, .4, 1), 260); fu = fumaca(9, (-1.2, 1.2, 1.0, 2.0, .6, 1.8), (.25, .4, .05), op=.22); k = Camera(58, g.cab, 2)
    def anim(t, u):
        fu(t); g.cab.rotation_euler = (-.14 * abs(sin(t * 7)), .08, 0); g.olhar(abre=.14); g.falar(sorriso=True); k.solta((.3, -3.3, 1.6), (0, 0, 1.6), t)
    return anim


def rio_(D):
    rio((.55, .2, .16), .022, 1.2); m = Mapi((-3.6, 0, .25), .7); g = velha((-2.0, -.1, .38), pi / 2); ceu_lua((2.2, 40, 6), 2.6, (1, .42, .12), 1.2)
    caixa(mat("casa", (.6, .35, .18), .9), (3.9, 1.6, 1.0), (1.4, 1.4, 1.4)); [caixa(mat("telha", (.35, .06, .02), .7), (3.9 + s * .42, 1.6, 1.95), (1.1, 1.7, .14), (0, s * .65, 0)) for s in (-1, 1)]; caixa(mat("janela", (1, .65, .15), .5, emis=1.2), (3.55, .88, 1.05), (.36, .05, .4))
    tres(260, (1, .5, .2), 170, (.8, .75, 1), (-1, 0, 1), (1, .4, .2), 400); k = Camera(27, None)
    def anim(t, u):
        g.raiz.location.x = -2.3 + 1.0 * u; g.andar(t * 7, .35, .2); m.falar(.08); m.olhar(.8, -.3, susto=.4)
        k.solta((mix(-.3, .1, u), -12.2, 3.4), (mix(-.5, .2, u), 0, 1.1), t)
    return anim


def pavor(D):
    rio((.22, .1, .2), .025); m = Mapi((-3.1, 0, .3), .15); tres(200, (1, .45, .25), 120, (.6, .75, 1), (-3, 0, 2), (.6, .5, 1), 300); k = Camera(46, m.rosto, 3)
    suor = gota(mat("suor", (.55, .8, 1), .05, emis=.3), (.4, -.66, 2.9), (.07, .06, .17), pai=m.corpo)
    def anim(t, u):
        m.corpo.location.x = sin(t * 38) * .025; m.olhar(.25 * sin(t * 9), -.8, susto=1); m.falar(.25 + .15 * abs(sin(t * 16))); suor.location.z = 2.98 - .5 * u
        for i, q in enumerate((-1, 1)): m.bracos[i].rotation_euler = (-.9, q * .25, 0)
        k.solta((-2.7, mix(-6.2, -4.9, u), 2.7), (-3.05, 0, 2.35), t)
    return anim


def ponte(D):
    rio((.012, .035, .08), .025); m = Mapi((-2.9, .1, .3), 1.0); g = velha((.3, 0, .38), -.6); ceu_lua((-2.5, 34, 12), 1.7); lanterna(g.maos[1], (0, -.05, -.28), 40)
    tres(120, LUA, 110, (.5, .65, 1), (-1, 0, 1), LUA, 400); k = Camera(34, g.cab, 3.5)
    def anim(t, u):
        g.bracos[0].rotation_euler = (-2.5, .2 * sin(t * 8), 0); g.cotov[0].rotation_euler.x = -.5; g.bracos[1].rotation_euler.x = -.8; g.falar(.065, .02 + .04 * abs(sin(t * 8))); g.olhar(abre=.18); m.olhar(.8, -.2, susto=.5); m.falar(.1)
        k.solta((-.2, mix(-10.4, -9.6, u), 2.2), (-1.05, 0, 1.4), t)
    return anim


def estala(D):
    P = rio((.012, .03, .07), .03); g = velha((0, 0, .38), -.2); tres(90, QUENTE, 90, (.5, .65, 1), (0, 0, .6), LUA, 300); k = Camera(45, None)
    def anim(t, u):
        a = suave(.1, .2, u); g.raiz.location.z = .38 - .12 * a; g.raiz.rotation_euler.y = .12 * a; g.falar(.05, .02); g.olhar(abre=.18)
        for i, dz, ry in ((7, .1, .2), (8, .2, -.3), (9, .08, .25)): P[i].location.z = .34 - dz * a; P[i].rotation_euler.y = ry * a
        k.solta((.6, mix(-4.3, -3.7, u), 1.3), (0, 0, .65), t, .012 + .04 * a * (1 - u))
    return anim


def voto(D):
    rio((.012, .035, .085), .03); m = Mapi((-1.95, -.2, .12), pi / 2 - .75); g = velha((1.0, .1, .26), -.5); ceu_lua((2.5, 34, 13), 1.7); lanterna(g.maos[1], (0, -.05, -.28), 45)
    tres(110, QUENTE, 140, (.55, .7, 1), (-1, 0, 1.5), LUA, 420); k = Camera(29, m.rosto, 5)
    def anim(t, u):
        a = suave(.05, .45, u); b = suave(.55, .8, u) * .4; c = suave(.7, .9, u)
        m.pernas[1].rotation_euler.x = -.75 * a + .4 * b; m.olhar(.7 - .7 * c, -.7 + .7 * c, susto=.8); m.falar(.15 + .1 * abs(sin(t * 7)))
        g.bracos[0].rotation_euler = (-1.6, 0, 0); g.cotov[0].rotation_euler.x = -.3; g.bracos[1].rotation_euler.x = -.8; g.olhar(abre=.18); g.falar(.06, .02 + .03 * abs(sin(t * 8))); g.raiz.location.z = .26 + .015 * sin(t * 9)
        k.solta((.2, mix(-9.8, -8.8, u), 2.3), (-.4, 0, 1.45), t)
    return anim


CENAS = dict(nasceu=nasceu, corpo=corpo, barriga=barriga, foge=foge_, velha=velha_, ruge=ruge, sorri=sorri, abraco=abraco, nariz=nariz, rio=rio_, pavor=pavor, ponte=ponte, estala=estala, voto=voto)
