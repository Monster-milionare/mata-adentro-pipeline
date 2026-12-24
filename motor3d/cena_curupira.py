"""Voce nasceu como o Curupira: 13 planos."""
from base import *

LUA = (.42, .6, 1); QUENTE = (1, .5, .2)


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][n] - .06
    c = [("nasceu", 0), ("cabelo", F["pes"]["ini"] - .06), ("pes", w("pes", "pés") - .35), ("entra", w("defeito", "até")), ("acha", F["pegadas"]["ini"] - .05), ("errado", w("pegadas", "só")),
         ("galho", F["assobio"]["ini"] - .05), ("perdido", w("assobio", "depois")), ("respeita", F["regra"]["ini"] - .05), ("maltrata", w("regra", "quem", 1)),
         ("menino", F["menino"]["ini"] - .05), ("costas", w("menino", "andando") - .15), ("truque", F["truque"]["ini"] - .05), ("voto", F["voto"]["ini"] - .05)]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


def nasceu(D):
    NEVOA.update(cor=(.02, .035, .06), k=.05); r = mata(5, [(0, 3, 0, -4, 1.3)], arv=20, moi=46); g = curupira((0, 0, 0), luz_en=30)
    luz("AREA", (1.8, 2.6, 2.6), 120, LUA, 1.5, (0, 0, 1.3)); luz("AREA", (-2.2, -2.2, 1.6), 14, (.3, .8, .5), 1.5, (0, 0, 1.2)); luz("AREA", (.6, -2.4, 2), 20, QUENTE, 1.2, (0, 0, 1.3))
    va = vagalumes(r, 16, (-1.5, 1.5, .3, 3, .6, 2.4)); c = Camera(42, g.cab, 1.8)
    def anim(t, u):
        a = suave(.1, .42, t); v = .5 + .5 * suave(.05, .5, t) + .25 * math.exp(-((t - .5) / .18) ** 2); g.fogo.ligar(t, v); va(t)
        g.olhar(0, .1, abre=a * (1 - .95 * math.exp(-((t - 1.45) / .06) ** 2)), raiva=.35); g.falar(.075, .012 + .02 * suave(.9, 1.5, t)); g.cab.rotation_euler = (.16 - .2 * suave(.05, .5, t), .06 * sin(t * 1.6), .08 * sin(t * 1.1))
        c.solta((.0, mix(-2.35, -1.8, suave(0, 1, u)), 1.42), (0, 0, 1.49), t)
    return anim


def _dia_fogo(sem, foco=(0, 0, 1)):
    NEVOA.update(cor=(.016, .04, .055), k=.055); r = mata(sem, [(0, 3, 0, -4.5, 1.6)], arv=22, moi=50)
    luz("AREA", (2.4, 3, 3.4), 190, LUA, 1.6, foco); luz("AREA", (-2.6, -2.6, 2), 26, (.35, .75, .6), 2, foco); luz("AREA", (1.6, -3, 1.6), 24, QUENTE, 1.4, foco); return r


def cabelo(D):
    r = _dia_fogo(8); g = curupira((0, 0, 0), .25, luz_en=30); va = vagalumes(r); c = Camera(36, g.cab, 2.2)
    def anim(t, u):
        g.fogo.ligar(t, 1.08 + .12 * sin(t * 5)); va(t); s = suave(.05, .5, u)
        for k in (0, 1): g.bracos[k].rotation_euler = (-.5 * s, (-1, 1)[k] * (-.2 - 1.75 * s), 0); g.cotov[k].rotation_euler = (-.2, (-1, 1)[k] * (-1.15 * s), 0)
        g.olhar(.2 * sin(t * 2), .75 * s); g.falar(.085, .035, True); g.cab.rotation_euler = (-.1 * s, .07 * sin(t * 3), .1 * sin(t * 2)); g.corpo.location.z = .5 + .012 * sin(t * 6)
        c.solta((.25, mix(-3.3, -2.9, u), 1.25), (0, 0, 1.25), t)
    return anim


def pes(D):
    r = _dia_fogo(11, (0, 0, .5)); g = curupira((0, 0, 0), 1.15, luz_en=30); luz("AREA", (-1.2, -1.7, .9), 16, (1, .75, .5), .8, (0, 0, .1)); va = vagalumes(r); c = Camera(34, None)
    for i in range(3): pegada(.5 + i * .42, -.12 - i * .2 + (i % 2) * .3, 1.15 + pi, .9)
    def anim(t, u):
        g.fogo.ligar(t); va(t); f = t * 5.2; a = .42 * (1 - suave(.62, .8, u)); g.andar(f, a, .3 * a); s = suave(.55, .8, u)
        g.cab.rotation_euler = (.55 * s, 0, -.35 * s); g.olhar(-.2, -.9 * s, susto=.4 * s); g.falar(.05, .02 + .02 * s)
        z = suave(.3, .85, u); c.solta((-.25, mix(-1.35, -3.0, z), mix(.28, .75, z)), (.02, 0, mix(.13, .83, z)), t)
    return anim


def entra(D):
    NEVOA.update(cor=(.014, .035, .07), k=.075); r = mata(21, [(0, 6, 0, -4, 1.0)], arv=30, moi=56); h = cacador((0, 3.6, 0), 0, en=70); ceu_lua((3, 24, 9.5), 1.7)
    luz("AREA", (1.5, 8, 4), 520, LUA, 2.5, (0, 2, 1)); luz("AREA", (-2.5, -1.5, 2.6), 30, LUA, 2, (0, 1.4, 1.2)); c = Camera(38, h.cab, 2.4); va = vagalumes(r, 12)
    mo = moldura(c, 5)
    def anim(t, u):
        va(t); f = t * 6.2; h.raiz.location.y = 3.6 - t * 1.15; h.andar(f, .46, .15); h.bracos[0].rotation_euler = (-1.0 + .05 * sin(f), .1, 0); h.cotov[0].rotation_euler.x = -.35; h.lan.rotation_euler.x = 1.35 + .12 * sin(f)
        h.olhar(.8 * sin(t * 2.2), 0, raiva=.8); h.cab.rotation_euler = (0, 0, .28 * sin(t * 2.2)); h.falar(.05, .008); c.solta((.1, -2.2, .75), (0, h.raiz.location.y, 1.35), t, .02); mo(t)
    return anim


def acha(D):
    NEVOA.update(cor=(.014, .035, .07), k=.08); r = mata(23, [(0, 4, 0, -4, 1.4)], arv=24, moi=44); h = cacador((0, 1.15, 0), 0, en=60)
    for i in range(5): pegada(-.17 + (i % 2) * .3, -1.5 + i * .46, pi, 1.15, 2.2)
    luz("AREA", (2, 5, 4), 300, LUA, 2, (0, 1, 1)); luz("AREA", (-1.8, -2.4, 2.2), 26, LUA, 2, (0, .6, 1)); c = Camera(30, h.cab, 2.6)
    def anim(t, u):
        s = suave(0, .3, u); h.corpo.rotation_euler.x = .5 * s; h.cab.rotation_euler = (.12 * s, .05 * sin(t * 3), .1 * sin(t * 2)); h.pernas[0].rotation_euler.x = -.35 * s; h.joelhos[0].rotation_euler.x = .5 * s
        h.bracos[0].rotation_euler = (-1.15, .15, 0); h.cotov[0].rotation_euler.x = -.3; h.lan.rotation_euler.x = .95; h.olhar(0, -.8, susto=.7 * suave(.3, .5, u)); h.falar(.05, .012 + .03 * suave(.3, .5, u))
        c.solta((.35, mix(-2.55, -2.3, u), .62), (0, .3, .78), t)
    return anim


def errado(D):
    NEVOA.update(cor=(.016, .042, .07), k=.05); r = mata(31, [(-3, 1.2, 4.5, 1.2, .9), (0, 1, 0, -6, 1.8)], arv=26, moi=50); h = cacador((.1, 1.3, 0), pi / 2 + .1, en=55); g = curupira((-1.02, -.75, 0), .75, .95, luz_en=16)
    for i in range(7): pegada(-1.1 + i * .5, 1.05 + (i % 2) * .3, -pi / 2, 1.1, 2)
    arvore(-1.72, -1.1, .42, 9, r, False); luz("AREA", (1.5, 5.5, 4.5), 420, LUA, 2.4, (0, 1, .8)); luz("AREA", (-.4, -3.6, 1.8), 34, (1, .65, .4), 1.3, (-.9, -.7, 1)); luz("AREA", (3, -2.5, 3), 60, LUA, 2.4, (1, 1.2, .8)); c = Camera(28, None)
    mo = moldura(c, 6)
    def anim(t, u):
        f = t * 6; h.raiz.location.x = .1 + t * .62; h.andar(f, .46, .2); h.corpo.rotation_euler.x = .32; h.bracos[1].rotation_euler.x = -.9; h.bracos[0].rotation_euler.x = -.9; h.lan.rotation_euler.x = .75; h.olhar(0, -.6)
        g.fogo.ligar(t, .85 + .1 * sin(t * 9)); q = suave(.35, .6, u); g.cab.rotation_euler = (.02, .16 * sin(t * 2), -.62 + .55 * q); g.olhar(.9 - .8 * q, 0, abre=1 - .25 * q, raiva=.4 * q); g.falar(.045, .02, q > .3)
        g.corpo.location.z = .5 + .012 * abs(sin(t * 11)) * q
        for k in (0, 1): g.bracos[k].rotation_euler = (-1.25 * q, (-1, 1)[k] * (.25 * q), 0); g.cotov[k].rotation_euler = (-1.5 * q, 0, (1, -1)[k] * .5 * q)
        c.solta((-.1, -4.3, 1.35), (-.05, 0, .98), t); mo(t)
    return anim


def galho(D):
    NEVOA.update(cor=(.016, .04, .085), k=.045); r = mata(41, [(0, 3, 0, -4.5, 2.2)], arv=22, moi=30); ceu_lua((-.9, 20, 9.6), 2.6, f=2.2); m = mat("casca", (.075, .042, .022), .9, bump=1, escala=5, cor2=(.17, .12, .07), estica=(3, 3, .7))
    tubo(m, [(-3, .3, 3.0), (-1, .1, 2.82), (.6, 0, 2.78), (3, .3, 3.2)], [.24, .19, .17, .1]); arvore(-2.4, .6, .5, 9, r)
    g = curupira((.05, -.02, 2.5), .12, luz_en=26); luz("AREA", (-1, 4, 5), 260, LUA, 2, (0, 0, 3.6)); luz("AREA", (1.5, -2.8, 3), 30, QUENTE, 1.4, (0, 0, 3.6)); va = vagalumes(r, 14, (-2, 2, 0, 3, 2, 5)); c = Camera(36, g.cab, 2.4)
    som = mat("som", (.55, 1, .75), 1, emis=2.4, nevoa=False); an = []
    def f(bm):
        N = 40
        for i in range(N):
            a, b = i / N * 2 * pi, (i + 1) / N * 2 * pi; bm.faces.new([bm.verts.new((R * cos(q), 0, R * sin(q))) for R, q in ((1, a), (1, b), (.955, b), (.955, a))])
    import base
    for i in range(3): an.append(base._por(base._malha("anel", f), som, (0, 0, 0), .001))
    def anim(t, u):
        g.fogo.ligar(t, 1, .12 * sin(t * 1.5)); va(t); b = suave(.02, .2, u)
        for k in (0, 1): g.pernas[k].rotation_euler.x = -1.45; g.joelhos[k].rotation_euler.x = 1.3 + .25 * sin(t * 4 + k * 2)
        g.bracos[0].rotation_euler = (-1.7 * b, .1, 0); g.cotov[0].rotation_euler = (-1.35 * b, .55 * b, 0); g.bracos[1].rotation_euler = (.35, -.35, 0)
        g.olhar(-.5, .1, abre=.72, raiva=.2); g.boca.scale = (.03, .03, .034); g.cab.rotation_euler = (-.05, .05 * sin(t * 6), -.3)
        for i, o in enumerate(an):
            q = (t * 1.1 + i / 3) % 1; o.scale = (.06 + .5 * q,) * 3; o.location = (-.15 - .8 * q, -.5 - .3 * q, 3.12 + .2 * q); o.rotation_euler = (0, 0, -.85)
            if q > .93 or t < .25: o.scale = (.001,) * 3
        c.solta((.1, mix(-4.1, -3.7, u), 2.75), (-.08, 0, 3.25), t)
    return anim


def perdido(D):
    NEVOA.update(cor=(.012, .03, .06), k=.085); r = mata(52, [(0, 0, 0, 0, 3.1)], arv=34, moi=70); h = cacador((0, 0, 0), 0, en=75); luz("AREA", (0, 0, 6.5), 130, LUA, 3, (0, 0, 0)); c = Camera(32, h.cab, 2.8)
    pts = [(3.3 * cos(a) * q, 3.3 * sin(a) * q, z) for a, q, z in ((.2, 1, 1.5), (.9, 1.05, 2.3), (1.35, .95, .8), (1.8, 1, 1.7), (2.4, 1.05, 2.5), (3.0, .95, 1.1), (3.7, 1, 1.9), (4.4, 1, 1.2), (5.2, 1, 2.2), (5.8, 1, .9))]
    ac = olhos_no_escuro(r, pts, (.2, 1, .25))
    for o in bpy.data.objects:      # cada par olha para o centro
        if o.type == "EMPTY" and any((o.location - Vector(p)).length < .01 for p in pts): o.rotation_euler.z = math.atan2(o.location.y, o.location.x) - pi / 2
    def anim(t, u):
        a = t * 1.5; b = -pi / 2 + a * .55 - .35; h.raiz.rotation_euler.z = b + pi / 2 + .75 * sin(t * 2.6); h.andar(t * 8, .2, .1); h.bracos[0].rotation_euler = (-1.0, .95, 0); h.lan.rotation_euler.x = 1.1; h.bracos[1].rotation_euler = (-.6, -.7, 0)
        h.olhar(sin(t * 7), .2, susto=1); h.falar(.055, .045); h.cab.rotation_euler = (-.05, 0, .5 * sin(t * 5)); ac(u * 1.6, t); c.mira((2.75 * cos(b), 2.75 * sin(b), 1.0), (0, 0, 1.28), .05 * sin(t * 2))
    return anim


def respeita(D):
    NEVOA.update(cor=(.5, .32, .1), k=.045); r = mata(61, [(-1.5, 2.4, 2.5, 2.2, .7), (0, 1, 0, -6, 1.2)], arv=26, moi=80, ceu=(.5, .36, .16), forca=.7)
    v = Gente((1.35, 2.3, 0), pi / 2 + .35, 1.22, pele=(.3, .14, .07), roupa=(.55, .12, .07), calca=(.16, .1, .2), cabeca=.82, corpo=1.1, nome="vel", sobr=(.6, .6, .58)); v.orelhas(); v.cachos((.55, .54, .52), 4)
    ce = mat("cesto", (.42, .25, .09), .9, bump=.8, escala=30); disco(ce, (0, -.12, -.12), (.17, .13, .17), pai=v.maos[0]); [folha(mat("folv2", (.04, .11, .02), .55), (0, -.12, -.04), .22, (.9, 0, i * 1.1), v.maos[0]) for i in range(6)]
    g = curupira((-.52, -.55, 0), .5, luz_en=14); k = capivara((.62, -.6, 0), -.5, 1.05); luz("AREA", (3.5, 5, 5), 1300, (1, .66, .28), 2, (0, 0, .8)); luz("AREA", (-2.5, -3.5, 2.6), 300, (1, .86, .66), 2.4, (0, 0, .9)); c = Camera(30, g.cab, 3.5)
    mo = moldura(c, 8)
    def anim(t, u):
        v.raiz.location.x = 1.35 - t * .42; v.raiz.rotation_euler.z = -pi / 2 - .15; v.andar(t * 5.2, .36, .2); v.bracos[0].rotation_euler = (-.5, .1, 0); v.cotov[0].rotation_euler.x = -.8; v.olhar(0, 0, abre=.8); v.falar(.08, .014)
        g.fogo.ligar(t, .8); s = suave(.1, .3, u); g.bracos[0].rotation_euler = (-.4 * s, .18 + 2.2 * s + .22 * sin(t * 9) * s, 0); g.cotov[0].rotation_euler = (-.2, .5 * s, 0); g.olhar(.2, .1, abre=.9); g.falar(.1, .03, True); g.cab.rotation_euler = (0, .1 * sin(t * 2.4), -.25)
        k.location.z = .012 * abs(sin(t * 4)); k.rotation_euler.z = -.5 + .08 * sin(t * 1.5); c.solta((.05, mix(-4.2, -3.8, u), 1.2), (.05, 0, .95), t); mo(t)
    return anim


def maltrata(D):
    NEVOA.update(cor=(.008, .022, .042), k=.1); r = mata(71, [(0, 2.2, 0, -3.5, 1.3)], arv=30, moi=40); luz("AREA", (1.2, 4, 4), 320, LUA, 2, (0, 0, .2)); luz("AREA", (-1.6, -1.6, 1.6), 34, LUA, 1.6, (0, 0, .1)); c = Camera(30, None)
    p = mat("chap", (.2, .115, .05), .9, bump=.4, escala=24); e = vazio((-.24, .1, altura(-.24, .1) + .09)); e.rotation_euler = (.35, .25, .4); disco(p, (0, 0, 0), (.42, .39, .028), pai=e); bola(p, (0, 0, .05), (.26, .25, .2), pai=e); disco(mat("fita", (.05, .02, .01), .7), (0, 0, .055), (.262, .252, .045), pai=e)
    q = vazio((.42, -.25, altura(.42, -.25) + .07)); q.rotation_euler = (0, 1.2, .5); q.scale = (1.5,) * 3; l, lu = lanterna(q, en=34); pts = [(-1.0, 2.6, .8), (.2, 3.0, 1.5), (1.15, 2.4, .7), (-.35, 3.4, .55), (.85, 3.5, 2.2), (-1.3, 3.4, 2.0), (.4, 2.5, .45), (-.2, 3.8, 2.6)]; ac = olhos_no_escuro(r, pts, (.2, 1, .25)); ch = mat("chama", (1, .5, .12), .4, emis=26, nevoa=False).node_tree
    b = next(x for x in ch.nodes if x.type == "BSDF_PRINCIPLED")
    def anim(t, u):
        v = 1 if u < .3 else (.25 + .75 * (sin(t * 31) > -.2) if u < .62 else 0); lu.data.energy = 34 * v * (1 + .1 * sin(t * 17)); b.inputs["Emission Strength"].default_value = 26 * v + .02; ac(max(0, (u - .35) * 1.6), t); c.solta((.1, mix(-2.2, -1.9, u), .62), (.03, .6, .52 + .3 * suave(.4, .9, u)), t)
    return anim


def _noite_menino(sem, livres):
    NEVOA.update(cor=(.03, .07, .12), k=.05); r = mata(sem, livres, arv=26, moi=54); luz("AREA", (1.5, 7, 6), 700, (.55, .72, 1), 2.4, (0, .5, .8)); luz("AREA", (-2.4, -3, 2.8), 70, (.55, .7, 1), 2.2, (0, 0, .9)); return r


def menino_(D):
    r = _noite_menino(81, [(0, 6, 0, -5, 1.15)]); ceu_lua((-1.6, 24, 10), 1.8); b = menino((0, 1.4, 0), pi, 1.12); va = vagalumes(r); c = Camera(34, b.cab, 3)
    for i in range(9): pegada(.02 + (-1) ** i * .13, -2.2 + i * .42, 0, 1.05, 1.8)
    mo = moldura(c, 7)
    def anim(t, u):
        va(t); b.raiz.location.y = 1.5 - t * .75; b.andar(-t * 5.4, .4, .3); b.cab.rotation_euler = (.1, 0, .25 * sin(t * 2)); c.solta((.12, -2.7, 1.0), (0, b.raiz.location.y, .95), t); mo(t)
    return anim


def costas(D):
    r = _noite_menino(83, [(-4, 0, 4, 0, .8), (0, 0, 0, -5, 1.7)]); b = menino((-.85, 0, 0), -pi / 2, 1.1); luz("AREA", (.6, -2.2, .8), 16, (1, .7, .45), 1, (0, 0, .2)); c = Camera(30, None); va = vagalumes(r)
    for i in range(9): pegada(-1.6 + i * .4, -.1 + (i % 2) * .21, pi / 2, 1.02, 2.4)
    def anim(t, u):
        va(t); x = -.85 + t * .5; b.raiz.location.x = x; b.andar(-t * 5.4, .42, .35); b.corpo.rotation_euler.x = .1; b.cab.rotation_euler = (.35, 0, -.5); b.olhar(-.4, -.7); b.falar(.045, .014); z = suave(.35, .8, u); c.solta((x + .15, mix(-1.7, -3.1, z), mix(.32, .8, z)), (x + .02, 0, mix(.2, .78, z)), t)
    return anim


def truque(D):
    NEVOA.update(cor=(.02, .045, .07), k=.05); r = mata(91, [(0, 3, 0, -4, 1.1)], arv=22, moi=40); g = curupira((.12, 0, 0), .1, luz_en=26); arvore(-.75, -.25, .34, 9, r); luz("AREA", (1.8, 2.8, 2.8), 150, LUA, 1.5, (0, 0, 1.3)); luz("AREA", (.8, -2.4, 1.8), 18, QUENTE, 1.2, (0, 0, 1.3)); c = Camera(44, g.cab, 1.8)
    def anim(t, u):
        s = suave(.08, .28, u); g.fogo.ligar(t, 1 - .42 * s + .06 * sin(t * 20) * s); g.olhar(0, -.1, abre=1.0 + .12 * s, susto=1.3 * s); g.falar(.05 - .008 * s, .012 + .05 * s); g.cab.rotation_euler = (-.1 * s, .05 * sin(t * 2), .05)
        c.solta((.05, mix(-2.4, -1.75, suave(0, .9, u)), 1.35), (.08, 0, 1.42), t)
    return anim


def voto(D):
    r = _noite_menino(97, [(0, 3.2, 0, -5, 1.5)]); ceu_lua((2.8, 24, 10.6), 1.6); b = menino((.3, -.7, 0), pi - .25, 1.0); g = curupira((-.5, 1.25, 0), -.1, 1.0, luz_en=30); arvore(-1.02, .95, .3, 9, r); luz('AREA', (-.2, -1.2, 2.4), 24, QUENTE, 1, (-.5, 1.2, 1.2)); luz("AREA", (.9, -3.3, 1.5), 22, (1, .75, .5), 1.2, (.3, -.7, 1)); va = vagalumes(r); c = Camera(34, b.cab, 3.2)
    for i in range(5): pegada(.0 + (-1) ** i * .12 - i * .1, -.55 + i * .5, 0, 1.05, 1.8)
    mo = moldura(c, 4)
    def anim(t, u):
        va(t); s = suave(.28, .55, u); b.cab.rotation_euler = (.05 - .1 * s, .06 * s, .2 + 2.25 * s); b.corpo.rotation_euler = (0, 0, .55 * s); b.olhar(.35 * s, .1, abre=1); b.falar(.05 + .035 * s, .012 + .016 * s, True)
        g.fogo.ligar(t, .85 + .1 * sin(t * 8)); g.raiz.location.x = -.5 + .16 * suave(.1, .4, u) - .3 * suave(.6, .8, u); g.olhar(.4, -.2, susto=.6); g.falar(.045, .03); g.cab.rotation_euler = (0, -.12, .1); c.solta((.2, mix(-3.7, -3.35, u), 1.12), (.02, 0, 1.0), t); mo(t)
    return anim


CENAS = dict(nasceu=nasceu, cabelo=cabelo, pes=pes, entra=entra, acha=acha, errado=errado, galho=galho, perdido=perdido, respeita=respeita, maltrata=maltrata, menino=menino_, costas=costas, truque=truque, voto=voto)
