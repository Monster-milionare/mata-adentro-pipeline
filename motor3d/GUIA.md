# Motor 3D do Mata Adentro: como criar UM episódio

Série **"Você nasceu como..."**: quem assiste É a criatura do folclore. Vídeo vertical de 28 a 45 s, em português do Brasil, humor + mistério, público jovem.

## O que entregar (nome = letras minúsculas, ex.: `saci`)
1. `motor3d/<nome>.json`: roteiro. Copie a estrutura de `boitata.json` (todos os campos). `id` = `3d-NN-voce-nasceu-como-...` com o próximo número.
2. `motor3d/cena_<nome>.py`: `planos(T)`, uma função por plano e o dicionário `CENAS`. Modelos: `cena_curupira.py` (mata) e `cena_boitata.py` (campo).
Não altere nenhum outro arquivo. Peças novas vão dentro da sua cena.

## Roteiro
- 65 a 105 palavras, frases curtas, segunda pessoa. 1ª fala: "Você nasceu como ...".
- Conte uma HISTÓRIA com começo, virada e escolha: (1) quem você é, com o detalhe mais estranho da lenda; (2) uma regra ou poder; (3) alguém entra no seu território; (4) uma virada que o público não espera; (5) uma escolha difícil em aberto, contada de um jeito diferente dos episódios anteriores. NÃO repita a trama, o final, o elenco nem o cenário dos outros `motor3d/*.json`: leia todos antes.
- O FINAL PEDE VOTO (os episódios de pergunta aberta tiveram muita view e nenhum comentário). A última fala apresenta DUAS saídas curtas, tentadoras e com consequência, chamadas de A e B, e termina pedindo a letra. Ex.: "A: você apaga a sua luz. B: você foge antes. Comenta A ou B." As duas têm que dividir o público: nada de resposta óbvia. A trama e o dilema continuam sendo novos em cada episódio.
- `pergunta` = `["A: APAGA", "B: FOGE"]` (até 14 letras cada, maiúsculas). `comentario_fixado` começa com "A ou B?" e repete as duas saídas numa frase curta.
- Lenda é lenda: "contam que", "segundo a lenda". Nada inventado como fato.
- Proibido: sangue, morte mostrada, armas em uso, terror pesado, sexo, política, religião, humilhação, marcas, personagens de filme ou desenho, copiar outros canais. Personagens sempre originais.
- Sem travessão, emoji, hashtag ou @ nas falas. `titulo_youtube` até 80 letras.

## Cenas
- `from pecas import *` já traz tudo de `base.py` e `pecas.py`. Leia os dois antes: `Gente` (olhar, falar, andar, bracos, cotov, pernas), `curupira`, `cacador`, `menino`, `menina`, `homem`, `capivara`, `Cobra`, `Fogo`, `Labareda`, `mata`, `campo`, `arvore`, `moita`, `fumaca`, `vagalumes`, `olhos_no_escuro`, `pegada`, `ceu_lua`, `lanterna`, `tocha`, `Camera`, `moldura`.
- Eixos: o boneco olha para -Y, a câmera fica em y negativo, z é a altura. Criança tem uns 1,6 de altura e adulto uns 2,1.
- Cada função de plano monta a cena e devolve `anim(t, u)`: t em segundos, u de 0 a 1. Tudo se mexe por função do tempo; nada de keyframe.
- 9 a 14 planos, cortes em cima das palavras (`planos(T)` como nos modelos). O 1º plano é o rosto da criatura, forte já no primeiro meio segundo.
- Varie enquadramento, luz e hora do dia. Pelo menos uma cena com luz bem diferente das outras.
- Leve: 3 a 5 luzes por plano, sem volume, sem vidro. Emissão entre 0,3 e 1,5 (acima disso a cor lava). Nome de material é cache: para cor nova use nome novo.
- A legenda ocupa a altura de 66% a 76% da tela: não ponha ali o que importa.

## Os 12 comandos de cinema (obrigatórios em TODO episódio)
O kit já faz sozinho em qualquer cena: ruído procedural, relevo, rugosidade e sombra de contato em todo `mat()`, luz por dentro da pele e das folhas, sombras macias, poeira no ar, desfoque de movimento e correção de cor. `mata()` já traz céu em degradê e raios de luz. O que VOCÊ precisa dirigir (assinaturas em `cinema.py`):
- Céu: `ceu("dia"|"manha"|"tarde"|"noite")` em cena aberta que não use `mata`/`campo` (já inclui o sol e a sombra comprida). Use hora do dia diferente em pelo menos 2 cenas.
- Reflexo: pelo menos 1 plano do episódio com espelho: `corre = agua(loc, tam)` (rio, lago; chame `corre(t)`), `poca(x, y, altura(x, y) + .03, r)` no caminho do personagem ou `piso_molhado()`.
- Partículas com sentido: `anda = particulas("brasa"|"polen"|"neve"|"chuva"|"faisca", n, area)` e `anda(t)`. Perto de fogo, sempre brasa.
- Luz volumétrica: `facho(de, para, r0, r1, cor, forca)` em lanterna, janela, porta aberta ou lua. Pelo menos 1 por episódio.
- Folha, asa, tecido fino: `mat(..., luz_dentro=.35)`.
- Movimento: ação rápida (corrida, salto, vento) borra sozinha; então use velocidade de verdade.
- `"clima"` no JSON escolhe a cor de cinema: `noite`, `tarde`, `frio`, `claro` ou `padrao`.

## Parte 2 (o público manda)
Antes de escolher uma criatura nova, veja `state/votos.json` e `motor3d/ideias.txt`: se a 1ª linha das ideias começar com `PARTE 2:`, faça essa continuação (mesma criatura, 1ª fala "Vocês escolheram ...", consequência divertida e uma escolha nova) e apague a linha.

## Passo a passo
1. Leia os roteiros prontos, escolha uma criatura de `motor3d/ideias.txt` que ainda não tenha sido usada e escreva o JSON.
2. `python motor3d/voz.py <nome>` (gera a narração e os tempos reais).
3. Escreva a cena.
4. `python motor3d/previa.py <nome> .15,.6` e abra `previa.jpg` com Read. Corrija: rosto fora do quadro, objeto atravessado, escuro ou lavado, ação que não bate com a fala. Refaça só os planos corrigidos (3º argumento). No máximo 5 prévias.
5. `python motor3d/validar.py <nome>` tem que responder OK.
6. Escreva só o nome do episódio em `motor3d/fila_nome.txt` e termine.
