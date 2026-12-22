---
name: kling-prompt-director
description: Transforma uma ideia curta e um estilo em um prompt completo e dirigido para Kling 4.5 (Higgsfield), decidindo sozinha formato, câmera, planos, cor, luz, som e restrições. Usar sempre que o diretor disser "monta o prompt", "prompt para o Kling", "dirige essa cena", entregar apenas ideia e estilo, ou pedir que um storyboard/animatic vire texto de vídeo, mesmo sem citar o Kling. O humano cuida da ideia e do estilo; esta skill cuida do resto.
---
# kling-prompt-director

Entrada do humano: **ideia** (1 a 3 frases), **estilo** (id de `config/estilos.js` ou descrição livre), **duração**, **proporção**, referências opcionais (@Image). Todo o resto é decisão desta skill. Pergunte no máximo uma coisa, e só se faltar o assunto da cena.

Regras do estúdio que continuam valendo: nunca enviar, cotar nem gastar crédito sem autorização; rascunho em 480p primeiro; consultar `rights-licensing` (sem voz de pessoa real sem permissão, sem marcas visíveis); escrever o prompt não autoriza o envio.

## Pipeline (seguir nesta ordem)

### 1. Escolher o formato
| Situação | Formato |
|---|---|
| Um gesto ou piada, até ~10 s | **Compacto**: linha de estilo, personagens travados, linha do tempo por segundos, lista de "no ..." |
| 12 a 15 s, poucos personagens | **Compacto com 5 a 7 planos** |
| 25 a 30 s, ou a câmera é personagem | **Longo**: SCENE CONTEXT, CHARACTERS, LOCATION MAP, FIRST FRAME, OPTICS, CAMERA LIFE, SHOTS, PHYSICS, LIGHTING, AUDIO, STYLE, QUALITY, POSITIVE CONSTRAINTS |
| Flashback, montagem, tema emocional | **Parágrafo narrado**: abre com a lista de técnicas do estilo, depois uma cadeia de movimentos de câmera ligados por transições |

Confirmar o limite de duração do modelo e do plano antes de escolher. Se a cena for maior que o limite, dividir em clipes e fazer o último quadro de um ser o primeiro do próximo.

### 2. Escolher a ideia-motor
Todo filme forte tem **um** dispositivo que o resto obedece. Escolha um principal e, no máximo, um secundário:
- câmera como objeto (é arremessada, engolida, atravessa algo);
- lente-personagem (olho mágico em fisheye, olho em macro com reflexo);
- transição por dentro de um olho ou objeto;
- tela dividida na diagonal;
- objeto grande desfocado em primeiro plano em todos os planos;
- quadros de impacto (preto, branco negativo, cor chapada) com câmera parada;
- troca de escala (macro para geral num corte).

O primeiro quadro precisa dizer a mensagem do filme (campo `FIRST FRAME`: composição, bolsão de luz, par de contraste grande/pequeno).

### 3. Escolher a forma da história
- **Ação/duelo:** preparação, escalada (repetir 2 a 3 vezes variando), **virada** (algo já tinha mudado), pausa em silêncio, botão final.
- **Comédia:** causa, reação, exagero elástico, botão. A reação ocupa mais tempo que a causa.
- **Slice of life:** um objeto de desejo, uma interrupção, uma consequência visível. Sem virada forçada.

### 4. Dirigir plano a plano
- 15 s: 5 a 7 planos. 30 s: 7 a 9. Rajada de micro-planos só uma vez.
- Cada plano: **tempo, lente e altura, movimento, sujeito no terço, objeto desfocado em primeiro plano, um verbo forte, estado de saída**.
- Escrever LEFT/RIGHT em maiúsculas quando o eixo importar. Contar objetos ("ONE cup", "ONE plate").
- Preferir causa e efeito visíveis. Gesto pequeno exige atuação exagerada, não plano parado.
- Ler o fim de cada plano com o começo do seguinte: eixo, mãos, distância, luz.

### 5. Cor e luz como narrativa
Travar luz por local (ex.: corredor verde-frio contra apartamento quente). Planejar **uma mudança de cor** no clímax ou na virada. Definir par de contraste.

### 6. Som
Uma regra sonora ligada ao enredo (a música some quando algo cai e volta quando volta). Silêncio total antes da virada. Efeitos diegéticos listados. Falas: no idioma do filme, entre aspas, no máximo 1 a 2 linhas curtas. Legenda vai na pós, nunca no prompt.

### 7. Restrições
Fechar sempre com: assimetria (sujeito no terço, ação na diagonal), cada personagem com a mesma aparência em todo plano, letreiros só como blocos de cor, sem marcas, sem texto legível, sem duplicatas de objeto, e a lista de "no ..." específica da cena.

## Biblioteca de estilos (frases-base)
Descrever **traços**, não nomes de artistas vivos. Os nomes ficam em `estilos.js` como direção interna.

| Estilo | Frase-base |
|---|---|
| Sakuga cinematográfico | cinematic 2D Japanese hand-drawn sakuga, wide-angle fisheye, aggressive handheld shake, kinetic camera orbits, calligraphic ink linework, deep chiaroscuro, optical halation, stark hand-drawn impact frames |
| Cel limpo e painted backgrounds | hand-drawn 2D anime, clean confident line art, cel shading in two tones, painted backgrounds with real depth, animated on twos at 12 drawings per second, bold smears on the fastest moves |
| Mangá tinta P&B / sumi-e | black-and-white ink manga, heavy brush strokes, screentone and hatching only on effort zones, rain streaks, stark white or black impact frames |
| Gráfico chapado | flat graphic shapes, limited palette, blocky characters, thin outlines, paper-grain texture |
| Aquarela / grão vintage | watercolor washes, visible paper grain, soft bleeding edges, muted palette, chromatic fringing |
| Retro anos 90 | 90s cel anime, slightly desaturated colours, film grain, hand-painted backgrounds, soft halation |
| Comédia elástica | deadpan comedy with elastic acting, held poses, sharp smears, exaggerated squash and stretch on reactions |
| Verão de Cabo Frio (projeto) | fine dark plum linework, flat luminous local colours with ONE shadow tone, matte skin, warm sun, discreet turquoise reflection |

## Vocabulário de câmera
- **Lente:** fisheye 180° (olho mágico), 100° dentro de carro, 84° corredor ou praia, 63 a 107° em zoom contínuo, macro.
- **Altura:** no chão, na mesa, de ombro, de cima na vertical.
- **Movimento:** push-in, pull-back, whip-pan com overshoot, crash-zoom, orbit, crane-up, tracking lateral, handheld, foco tardio.
- **Efeitos de lente:** respingo, poeira, golpe de lado. Quadros de impacto: câmera parada.

## Regras observadas nos prompts de referência
1. Abrir dizendo "Start on the exact supplied frame" quando houver quadro inicial.
2. Uma frase de trava dos personagens ("Preserve both designs, weight and proportions in every shot").
3. Imagens de referência: citar como @Image1 e dizer a função de cada uma (design, composição, cenário).
4. Prompt em inglês, falas no idioma do filme.
5. Terminar com a lista "No ..." (palavras, música, legendas, câmera lenta, 3D, duplicatas).

## Auto-revisão antes de entregar
- Os tempos somam a duração e não se sobrepõem.
- Cada plano tem sujeito, verbo e estado de saída.
- Há ideia-motor, virada (se a forma pedir) e botão final.
- Nenhum texto legível, marca ou nome de artista no prompt.
- Cada personagem tem trava; objetos contados; eixo coerente nos cortes.
- A fala cabe no tempo do plano.

## Formato da resposta
1. **PROMPT** em bloco de código, pronto para colar.
2. **DECISÕES** em até 6 linhas, em português (formato, ideia-motor, o que foi assumido).
3. **PENDÊNCIAS**: quadro inicial exigido, aprovação, cotação em 480p, riscos de bloqueio. Nunca registrar custo como fato sem consulta atual.


## Dicas da comunidade Kling (ver docs/conhecimento/dicas-comunidade-kling.md)
1. **Beats:** o Kling segue o tempo escrito. Duração curta = movimento muito rápido; escolher a janela pela velocidade desejada.
2. **Menos palavras:** cada iteração deve cortar algo. Se o diretor pedir, gerar também a variante em chinês (falas entre aspas ficam em inglês) para teste A/B; o mestre é sempre o inglês.
3. **Palavras de direção:** fast dolly, crash zoom, extreme foreshortening, orbit, continuous shot, usadas com parcimônia.
4. **Movimento do personagem:** uma frase de estilo de movimento em cada descrição (acrobático, pesado, desajeitado).
5. **Intensidade:** para ações suaves use "gentle", "softly" e descreva o resultado; evite "kick/strike".
6. Antes de entregar, rodar a auditoria de `docs/conhecimento/licoes-geracao.md` (objetos, atmosfera, posição de cada personagem, motivação da fala).

## Quando usar `grill-me`
Se o projeto for novo ou a ideia estiver vaga e cara de refazer, ou se o diretor pedir ("me interroga"), rodar a skill `grill-me` antes de escrever o prompt.

## Repertório de referências
Antes de escolher o estilo ou refinar o prompt, consultar `style-repertoire`. O estilo travado da obra prevalece.
