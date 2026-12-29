"""Voce nasceu como a Vitoria-Regia: 11 planos no lago."""
from pecas import *


def planos(T):
    F = {f["id"]: f for f in T["falas"]}
    def w(i, pal, n=0): return [x[1] for x in F[i]["palavras"] if x[0].lower().startswith(pal)][n] - .06
    def ini(i): return F[i]["ini"] - .05
    c = [("nasceu", 0), ("moca", ini("lenda")), ("vira", w("lenda", "lua") - .15), ("regra", ini("regra")), ("sapo", ini("sapo")), ("garca", ini("garca")),
         ("fecha", w("garca", "voc")), ("lua", ini("lua")), ("dentro", w("lua", "é")), ("abre", ini("abre")), ("voto", ini("voto"))]
    return [(n, a, b) for (n, a), (_, b) in zip(c, c[1:] + [("", T["total"])])]


# ------------------------------------------------------------ pecas
def malha(nome, verts, faces, m, pai=None, loc=(0, 0, 0)):
    me = bpy.data.meshes.new(nome); me.from_pydata(verts, [], faces); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); o.location = loc
    if pai: o.parent = pai
    return o


def petala(m, comp, larg, pai):
    V, Fa, N = [], [], 10
    for i in range(N + 1):
        u = i / N; q = larg * max(.02, sin(pi * (.12 + .88 * u)) ** .8); z = .24 * comp * u * u
        V += [(-q, comp * u, z + .28 * q), (0, comp * u, z), (q, comp * u, z + .28 * q)]
    for i in range(N):
        a = i * 3; Fa += [(a, a + 1, a + 4, a + 3), (a + 1, a + 2, a + 5, a + 4)]
    return malha("petala", V, Fa, m, pai)


def vitoria(x, y, r, giro=0):
    """Folha redonda de borda levantada."""
    m = mat("vrfolha", (.025, .13, .04), .45, cor2=(.07, .23, .06), escala=5, bump=.4, luz_dentro=.2); N = 44; V = [(0, 0, 0)]
    A = [giro + .14 + i / (N - 1) * (2 * pi - .28) for i in range(N)]
    for rr, z in ((r * .93, .005), (r, .09 * min(1, r))): V += [(rr * cos(a), rr * sin(a), z) for a in A]
    Fa = [(0, 1 + i, 2 + i) for i in range(N - 1)] + [(1 + i, 1 + N + i, 2 + N + i, 2 + i) for i in range(N - 1)]
    o = malha("vr", V, Fa, m, loc=(x, y, .012))
    nv = mat("vrnervo", (.16, .3, .08), .6)
    for i in range(7):
        a = giro + .5 + i * .85; tubo(nv, [(x, y, .02), (x + cos(a) * r * .5, y + sin(a) * r * .5, .022), (x + cos(a) * r * .9, y + sin(a) * r * .9, .02)], [.012, .007, .003], res=2)
    return o


def flor(z=0, esc=1):
    """Flor em camadas; abrir(a): 0 botao fechado, 1 aberta."""
    e = vazio((0, 0, z)); e.scale = (esc,) * 3; L = []
    cores = [("pet1", (.9, .48, .65), 12, .46, 1.12, .2, .12, 1.42), ("pet2", (.88, .25, .48), 11, .42, .9, .18, .3, 1.5), ("pet3", (.7, .07, .3), 10, .4, .55, .11, .42, 1.56)]
    for k, (nome, cor, n, r, comp, larg, el, fech) in enumerate(cores):
        m = mat(nome, cor, .5, emis=.02, luz_dentro=.3)
        for i in range(n):
            a = (i + .5 * k) / n * 2 * pi; o = petala(m, comp, larg * 1.15, e); o.location = (r * cos(a), r * sin(a), .1 - .012 * k); L.append((o, a, el, fech))
    def abrir(a):
        for o, az, el, fech in L:
            frente = max(0, -sin(az)) ** 2          # as da frente deitam mais para o rosto aparecer
            o.rotation_euler = (mix(fech, el * (1 - .8 * frente), a), 0, az - pi / 2)
    abrir(1); return abrir


def sapinho(loc, esc=1, giro=0):
    e = vazio(loc); e.scale = (esc,) * 3; e.rotation_euler = (0, 0, giro)
    v = mat("sapo", (.18, .5, .03), .4, sss=.15); b = mat("sapob", (.75, .72, .25), .5); o_ = mat("sapoolho", (.9, .8, .3), .2, emis=.3); p = mat("preto", (.004,) * 3, .1); br = mat("brilho", (1, 1, 1), .1, emis=2.5)
    bola(v, (0, .02, .1), (.14, .15, .1), pai=e); bola(b, (0, -.05, .075), (.11, .1, .065), pai=e)
    for k in (-1, 1):
        bola(v, (k * .07, -.07, .19), .058, pai=e, seg=20); bola(o_, (k * .072, -.105, .198), .042, pai=e, seg=16); bola(p, (k * .072, -.143, .199), (.022, .012, .027), pai=e, seg=12); bola(br, (k * .072 - .012, -.154, .212), .006, pai=e, seg=8)
        bola(v, (k * .14, .05, .055), (.055, .11, .05), pai=e, seg=14); tubo(v, [(k * .08, -.09, .08), (k * .11, -.14, .01)], [.026, .018], e, 3)
        for j in (-1, 0, 1): bola(v, (k * .11 + j * .022, -.17, .008), (.013, .028, .01), pai=e, seg=8)
    tubo(p, [(-.06, -.142, .11), (0, -.158, .095), (.06, -.142, .11)], [.004, .007, .004], e, 2)
    return e


def garca(loc, esc=1, giro=0):
    """Garca: olha para -Y. pesc(a, t): 0 pescoco alto, 1 bote para baixo."""
    e = vazio(loc); e.scale = (esc,) * 3; e.rotation_euler = (0, 0, giro)
    b = mat("pena", (.82, .85, .9), .7, bump=.5, escala=22); am = mat("bico", (.95, .48, .03), .35, emis=.1); pn = mat("canela", (.14, .11, .05), .6); p = mat("preto", (.004,) * 3, .1); ir = mat("garolho", (1, .75, .02), .2, emis=.6)
    bola(b, (0, .25, 1.15), (.27, .48, .29), pai=e); [bola(b, (k * .2, .34, 1.18), (.11, .46, .2), (-.16, 0, 0), e, 20) for k in (-1, 1)]
    for k in (-1, 1):
        tubo(pn, [(k * .11, .25, .95), (k * .12, .36, .5), (k * .12, .25, -.1)], [.033, .026, .023], e, 3)
    cab = vazio((0, 0, 0), e); bola(b, (0, 0, 0), (.14, .17, .13), pai=cab)
    tubo(am, [(0, -.1, 0), (0, -.36, -.025), (0, -.66, -.07)], [.065, .036, .004], cab)
    for k in (-1, 1):
        bola(ir, (k * .11, -.07, .04), .042, pai=cab, seg=14); bola(p, (k * .135, -.095, .04), .022, pai=cab, seg=12); tubo(p, [(k * .09, -.14, .11), (k * .15, -.04, .075)], [.012, .016], cab, 2)
    tubo(p, [(0, .08, .09), (0, .28, .13), (0, .46, .05)], [.02, .012, .003], cab, 2)
    pes = tubo(b, [(0, 0, 1.1)] * 5, [.13, .08, .062, .056, .075], e, 8)
    def pesc(a, t=0):
        h = Vector((mix(0, .02, a) + .025 * sin(t * 1.7), mix(-.38, -.85, a), mix(2.05, .95, a) + .025 * sin(t * 2.3)))
        pts = [Vector((0, -.08, 1.2)), Vector((0, -.5, mix(1.35, 1.35, a))), Vector((0, mix(-.02, -.45, a), mix(1.7, 1.5, a))), Vector((0, h.y + .16, h.z + .1)), h + Vector((0, .05, 0))]
        for s, q in zip(pes.data.splines[0].points, pts): s.co = (*q, 1)
        cab.location = h; cab.rotation_euler = (mix(.05, .55, a), 0, 0)
    pesc(0); return pesc


def lago(semente, hora="noite", estrelas=True, nev=((.02, .045, .09), .03)):
    r = random.Random(semente); NEVOA.update(cor=nev[0], k=nev[1]); ceu(hora)
    corre = agua((0, 0, 0), (90, 90), cor=(.006, .03, .045), onda=.12)
    for i in range(16):
        x, y = r.uniform(-5, 5), r.uniform(-1, 11)
        if abs(x) < 2.1 and y < 3: continue
        vitoria(x, y, r.uniform(.4, .95), r.uniform(0, 6))
    g = mat("junco", (.025, .09, .03), .7, cor2=(.07, .15, .04), escala=5)
    for i in range(130):
        x, y = r.uniform(-10, 10), r.uniform(8, 14)
        for j in range(3): folha(g, (x, y, 0), (.3, .4, r.uniform(1.4, 3)), (r.uniform(.8, 1.2), 0, r.uniform(0, 6.28)))
    m = mat("mataf", (.008, .035, .025), 1, bump=1, escala=2, cor2=(.02, .07, .04))
    for i in range(46): bola(m, (-22 + i + r.uniform(-.5, .5), r.uniform(17, 20), r.uniform(0, 1.6)), (r.uniform(.8, 1.5), 1, r.uniform(1, 2.8)), seg=16)
    if estrelas:
        e = mat("estrela", (.9, .95, 1), 1, emis=1.4, nevoa=False)
        for i in range(90): bola(e, (r.uniform(-16, 16), 34, r.uniform(3, 24)), r.uniform(.025, .075), seg=6)
    return r, corre


def moca_flor(a=1, z=0):
    """A criatura: rosto de moca no meio da flor."""
    g = menina((0, 0, z - .83), 0, 1)
    for b in g.bracos: b.scale = (.001,) * 3
    abrir = flor(z); abrir(a); vitoria(0, .1, 1.75, -pi / 2 - .9)
    pe = mat("estfl", (1, .9, .45), .4, emis=1.2, nevoa=False); bola(pe, (.26, -.22, .33), .045, pai=g.cab, seg=10)
    for i in range(5): q = i / 5 * 2 * pi; gota(pe, (.26, -.23, .33), (.022, .012, .085), (0, q, 0), g.cab)
    def olhos(x=0, zz=0, abre=1, susto=0, raiva=0):
        g.olhar(x, zz, 1, raiva, susto); g.olho(0, abre); g.olho(1, abre)
    olhos(); return g, abrir, olhos


def luzes(forca=1, frio=(.55, .7, 1), quente=(1, .62, .4)):
    luz("AREA", (2, 3, 3), 150 * forca, frio, 1.8, (0, 0, .3)); luz("AREA", (-1.8, -2.6, 2.2), 34 * forca, quente, 1.6, (0, 0, .3)); luz("AREA", (1.6, -2.4, 1.2), 20 * forca, frio, 1.4, (0, 0, .3))


# ------------------------------------------------------------ planos
def nasceu(D):
    r, corre = lago(3); g, abrir, olhos = moca_flor(); luzes(); k = Camera(42, g.cab, 2); po = particulas("polen", 45)
    def anim(t, u):
        corre(t); po(t); abrir(.75 + .25 * suave(0, .7, t)); olhos(0, 0, suave(.05, .3, t), .35 * suave(.3, .5, t) * (1 - suave(1, 1.4, t))); g.falar(.06, .022, t > 1); g.cab.rotation_euler = (.02, .06 * sin(t * 1.6), 0)
        k.solta((.1, mix(-2.9, -2.45, suave(0, 1, u)), mix(1.25, 1.05, u)), (0, 0, .28), t)
    return anim


def moca(D):
    r, corre = lago(7, "tarde", False, ((.2, .09, .08), .02)); pe = mat("pedra", (.09, .07, .06), .8, bump=1, escala=4)
    bola(pe, (0, 0, -.05), (.75, .65, .3), seg=40); g = menina((0, 0, .22), .5, 1); g.olho(0, 1); g.olho(1, 1); luz("AREA", (-2.5, -2.5, 2.5), 70, (1, .7, .5), 2, (0, 0, 1.3)); luz("AREA", (2, 2, 3), 140, (1, .45, .25), 1.5, (0, 0, 1.3))
    es = mat("estrelona", (1, .93, .7), 1, emis=1.5, nevoa=False); st = bola(es, (-1.5, 4, 3.3), .07, seg=12); k = Camera(36, g.cab, 2.4); po = particulas("polen", 50)
    def anim(t, u):
        corre(t); po(t); s = suave(.25, .65, u); g.olhar(-.4, .7 * s + .15, 1); g.olho(0, 1); g.olho(1, 1); g.falar(.06, .02, True); g.cab.rotation_euler = (-.2 * s, -.08 * s, 0)
        g.bracos[0].rotation_euler = (-2.3 * s, .4 * s, 0); g.cotov[0].rotation_euler.x = -.2; st.scale = (.07 * (1 + .25 * sin(t * 7)),) * 3
        k.solta((.5, mix(-4.6, -3.9, u), mix(.9, 1.0, u)), (-.1, 0, mix(1.25, 1.45, u)), t)
    return anim


def vira(D):
    r, corre = lago(11); ceu_lua((-1.6, 24, 6.4), 1.5); g = menina((0, 0, -.02), 0, 1); abrir = flor(0); vitoria(0, .1, 1.75, -2.4)
    g.olho(0, 0); g.olho(1, 0); luzes(.8); fx = facho((-1.2, 3, 5), (0, 0, 0), .1, 1.1, (.75, .85, 1), .5); fa = particulas("faisca", 70, (-1, 1, -1, 1, 0, 2.6)); br = luz("POINT", (0, -.7, 1), 0, (.8, .9, 1), .4); k = Camera(34, None)
    def anim(t, u):
        corre(t); fa(t); s = suave(.15, .72, u); g.raiz.location.z = mix(-.02, -1.75, s); g.raiz.rotation_euler.z = 5 * s; br.data.energy = 90 * sin(pi * suave(.05, .9, u)); g.falar(.05, .012, True)
        for i, q in enumerate((-1, 1)): g.bracos[i].rotation_euler = (0, -q * (.25 + 1.3 * suave(0, .2, u)) * (1 - s), 0)
        abrir(suave(.45, .95, u)); k.solta((.2, mix(-4.4, -3.6, u), mix(1.6, 2.0, u)), (0, 0, mix(.9, .25, s)), t)
    return anim


def regra(D):
    r, corre = lago(13); g, abrir, olhos = moca_flor(0); luzes(1.1); po = particulas("polen", 40); k = Camera(38, g.cab, 3.5)
    def anim(t, u):
        corre(t); po(t); a = suave(.15, .8, u); abrir(a); olhos(0, .5, suave(.5, .7, u)); g.falar(.06, .02, True); g.cab.rotation_euler = (-.4, 0, 0)
        k.solta((.05, mix(-2.0, -2.3, u), mix(3.0, 3.6, u)), (0, 0, .1), t)
    return anim


def sapo(D):
    r, corre = lago(17); g, abrir, olhos = moca_flor(); luzes(); vitoria(1.0, -1.05, .5, 2); s = sapinho((0, 0, 0), 1.35, -.2); po = particulas("polen", 35); k = Camera(36, g.cab, 2.8); luz("AREA", (.4, -2.6, 1.6), 22, (.9, 1, .8), 1, (.4, -.9, .1))
    def anim(t, u):
        corre(t); po(t); p = suave(.08, .55, u); s.location = (mix(1.35, .48, p), mix(-1.25, -.82, p), .04 + .08 * p + .55 * sin(pi * p)); s.rotation_euler.z = mix(-1.1, -.15, suave(.5, .8, u))
        olhos(.8 * suave(.2, .4, u), -.6 * suave(.3, .6, u)); g.falar(.06, .02, True); g.cab.rotation_euler = (.1 * suave(.4, .7, u), 0, .28 * suave(.3, .7, u))
        k.solta((.35, mix(-3.5, -3.1, u), 1.45), (.14, -.2, .25), t)
    return anim


def garca_(D):
    r, corre = lago(19, nev=((.03, .05, .09), .03)); g, abrir, olhos = moca_flor(); s = sapinho((.34, -.55, .08), 1.1, .9); pesc = garca((1.05, .75, 0), 1.15, -.75); vitoria(1.2, .5, .6, 1)
    luzes(1); luz("AREA", (-1, -2, 3), 60, (.75, .85, 1), 1.2, (.8, .2, 1.8)); k = Camera(29, None)
    def anim(t, u):
        corre(t); a = suave(.35, .9, u); pesc(.55 * a, t); olhos(.7, .7, 1, .9); g.falar(.045, .035); g.cab.rotation_euler = (-.05, 0, .1); s.scale = (1.1, 1.1, 1.1 * (1 - .25 * a))
        k.solta((-.55, mix(-4.0, -3.55, u), mix(.75, .65, u)), (.3, .1, mix(1.15, 1.0, u)), t, .02)
    return anim


def fecha(D):
    r, corre = lago(23); g, abrir, olhos = moca_flor(); luzes(1.1); s = sapinho((.34, -.55, .08), 1.1, .2); pesc = garca((1.3, 1.0, 0), 1.15, -.85); k = Camera(34, None); po = particulas("polen", 60)
    def anim(t, u):
        corre(t); po(t); p = suave(0, .25, u); f = suave(.2, .62, u); s.location = (mix(.34, .14, p), mix(-.55, -.42, p), .08 + .25 * sin(pi * p)); abrir(1 - f); olhos(.3, -.3, 1 - .9 * suave(.3, .45, u), .3)
        g.falar(.05, .02); pesc(suave(.3, .75, u) - .4 * suave(.82, 1, u), t)
        k.solta((-.3, mix(-3.6, -4.0, u), mix(2.0, 1.55, f)), (.15, 0, .45), t, .012 + .025 * suave(.6, .68, u) * (1 - suave(.8, .9, u)))
    return anim


def lua(D):
    r, corre = lago(29, nev=((.04, .07, .13), .025)); ceu_lua((.6, 22, 7.6), 2.5, (1, .96, .82), 1.5); abrir = flor(0); abrir(0); vitoria(0, .1, 1.75, -2.4)
    luz("AREA", (.5, 4, 4), 320, (.8, .88, 1), 2, (0, 0, .5)); luz("AREA", (-1.5, -2.8, 1.8), 45, (.7, .8, 1), 1.6, (0, 0, .5)); fx = facho((.5, 5, 6), (0, -.1, 0), .25, 1.2, (.85, .9, 1), .55); fa = particulas("faisca", 80, (-1.1, 1.1, -1, 1, 0, 3.4)); br = luz("POINT", (0, -1, 1.7), 20, (1, .92, .7), .5); k = Camera(30, None)
    def anim(t, u):
        corre(t); fa(t); abrir(.07 * suave(.55, .8, u)); br.data.energy = 15 + 70 * suave(.3, .9, u); fx.scale.x = fx.scale.y = .5 + .5 * suave(0, .4, u)
        k.solta((.25, mix(-4.6, -3.7, u), mix(.55, .75, u)), (.1, 0, mix(2.0, 1.25, suave(0, .8, u))), t)
    return anim


def dentro(D):
    r, corre = lago(31, estrelas=False); g, abrir, olhos = moca_flor(); s = sapinho((.34, -.58, .2), 1.05, .1); gl = luz("POINT", (-.2, -.55, 1.15), 28, (1, .86, .55), .25); luz("AREA", (.2, -.3, 2.6), 60, (.75, .85, 1), .7, (0, 0, .2)); luz("AREA", (-1.2, -2.2, 1), 12, (1, .4, .6), 1, (0, 0, .3))
    fa = particulas("faisca", 25, (-.7, .7, -.7, .2, .1, 1.4)); k = Camera(40, g.cab, 2)
    def anim(t, u):
        corre(t); fa(t); abrir(.74); q = suave(.45, .65, u); gl.data.energy = 22 + 16 * sin(t * 3); olhos(.55 * q, mix(.8, -.6, q), 1, .4 * (1 - q)); g.falar(.05, .016); g.cab.rotation_euler = (mix(-.22, .1, q), 0, .2 * q)
        k.solta((.08, mix(-2.35, -2.0, u), mix(1.55, 1.35, u)), (.05, -.1, .28), t, .008)
    return anim


def abre(D):
    r, corre = lago(37, nev=((.035, .03, .08), .04)); abrir = flor(0); vitoria(0, .1, 1.75, -2.4); pesc = garca((.75, 1.5, 0), 1.3, -.4); ceu_lua((-3, 24, 7.5), 1.4)
    luz("AREA", (2.5, 3, 4), 240, (.6, .7, 1), 1.5, (.5, 1, 2)); luz("AREA", (-2, -1.5, .4), 45, (1, .3, .45), 1, (.3, .5, 1.8)); luz("AREA", (-1, -3, 2), 30, (.7, .8, 1), 1.5, (0, 0, .5)); k = Camera(28, None)
    def anim(t, u):
        corre(t); abrir(.16 * suave(.12, .3, u) - .15 * suave(.6, .72, u)); a = suave(.55, .85, u); pesc(.1 + .5 * a, t)
        k.solta((-.25, mix(-3.9, -3.4, u), mix(.55, .45, u)), (.15, .4, mix(1.1, 1.4, u)), t, .018)
    return anim


def voto(D):
    r, corre = lago(41); ceu_lua((-1.9, 24, 6.6), 1.6); g, abrir, olhos = moca_flor(); s = sapinho((.36, -.62, .18), 1.15, -.15); pesc = garca((1.6, 2.6, 0), 1.15, -.55)
    luzes(1); facho((-1.6, 3.5, 5), (0, -.1, 0), .15, .95, (.85, .9, 1), .4); luz("AREA", (.5, -2.4, 1.4), 16, (.9, 1, .8), .8, (.35, -.6, .1)); fa = particulas("faisca", 45); k = Camera(38, g.cab, 2.4)
    def anim(t, u):
        corre(t); fa(t); abrir(.97 + .03 * sin(t * .9)); pesc(.12, t); q = suave(.42, .55, u) - suave(.8, .9, u)
        olhos(mix(-.6, .75, q), mix(.7, -.6, q)); g.falar(.05, .015); g.cab.rotation_euler = (mix(-.15, .08, q), 0, mix(-.08, .2, q)); s.scale = (1.15, 1.15, 1.15 * (1 + .05 * sin(t * 8)))
        k.solta((.2, mix(-3.55, -3.0, u), 1.3), (.06, -.1, .3), t)
    return anim


CENAS = dict(nasceu=nasceu, moca=moca, vira=vira, regra=regra, sapo=sapo, garca=garca_, fecha=fecha, lua=lua, dentro=dentro, abre=abre, voto=voto)
