---
name: style-repertoire
description: Repertório de estilos e técnicas de referência (lidos em 22/12/2026) para escolher o que melhor serve ao estilo artístico da obra e refinar o prompt de vídeo. Usar quando o diretor pedir estilo, referência, "o que combina com essa cena", refinar prompt, luta em anime ou bloqueio em Blender.
---
# style-repertoire

Fontes: posts públicos do X e guias da Acrylic, em palavras nossas (links em `docs/conhecimento/referencias-x-2026-12-22.md`). Resultados são declarados pelos autores; os vídeos não foram assistidos. Testar em 480p e registrar em `docs/conhecimento/licoes-geracao.md`.

Regras do estúdio prevalecem: a direção de arte da obra manda, personagens originais, sem nomes de obras ou artistas no prompt, gasto só com autorização (`AGENTS.md`).

## Como decidir
1. Ler a bíblia visual da obra (`projects/<obra>/direcao/`). Se o estilo já está travado, o repertório só fornece técnica de câmera, ritmo e reparo; não troque o estilo.
2. Sem estilo travado: escolher no máximo 3 candidatos da tabela pelo gênero e clima, mostrar ao diretor e testar em imagem.
3. Montar um bloco de estilo com traço ou material, níveis de sombra, paleta, fundo e movimento. Repetir o mesmo bloco em todos os planos.
4. Refinar o prompt (seção abaixo) e passar por `video-prompt-audit`.

## Estilos 3D e realistas (cartões de @jodykevin123, Midjourney + Kling 4.5 Preview)
Não são 2D: só usar se a obra pedir. Base também para 2D: paleta curta com um único acento.

| Estilo | Serve para | Traços e movimento | Paleta |
|---|---|---|---|
| CG noite de chuva | ação, crime | 3D fotorrealista, sombra azul, luz lateral dura, reflexos quebrados, contorno prata no que é molhado | #0D1924 #35556B #9EBCC8 #B5B672 |
| 3D doce | esporte, verão, comédia | formas redondas, olhos expressivos, arcos elásticos, dia claro, brilho limpo | #65CFB2 #F8C436 #F28D96 #1E5146 |
| Horror industrial | terror, sobrevivência | textura orgânica contra aço corroído, verde doentio e latão, luz fluorescente rara, muito escuro | #292621 #415D47 #9DCDD4 #AE7841 |
| Aventura de outono | aventura, mundo de jogo | CGI pictórico fosco, massas cobre com um acento cobalto, névoa dourada, diagonais e partículas em camadas | #305B86 #F2B649 #BC5528 #F9EDD2 |
| Folclore ao luar | fábula, inverno | 3D realista, índigo e névoa azul, branco fosco, fibras finas em contraluz, poucos pontos vermelhos | #E8E8E9 #6F91AC #1C3553 #AE3531 |
| Wuxia de inverno | drama de época, suspense | muito espaço negativo, silhuetas de nanquim, um só vermelho, neve que sobe e assenta | #2D2427 #748088 #D6DDE0 #8B2226 |
| Wuxia de capim prateado | fantasia lírica | azul fumaça e prata, um vermelho forte, vento em ondas que um gesto rápido quebra | #B5413D #DAD9D4 #728597 #192329 |
| Fantasia glacial | trailer, batalha | branco gelo e azul aço, acento âmbar, contraluz nas fibras, rajadas de neve mostram a força | #EC8449 #CDDDE9 #637C93 #1D2532 |
| Fantasia ao luar | fantasia urbana | rostos suaves, pele translúcida, luz difusa com brilhos duros, cabelo e tecido atrasam após o giro | #0C1423 #344962 #B8D0E3 #AF2938 |
| Horror folclórico ritual | mitologia, ritual | motivo entalhado repetido em escalas, laca vermelha gasta, preto, ouro, névoa azul-esverdeada | #261A1B #B23922 #457781 #EE9A49 |

Os códigos de cor foram lidos por captura de tela: conferir antes de tratar como exatos.

## Outras ideias de estilo vistas na galeria do VibeShotClub (Kling 4.5)
Pigmento mineral chinês com linha gongbi e grão fosco; 2D em teal frio; boneco de barro alongado em stop-motion; preto e branco gráfico com um só acento vermelho; tapeçaria jacquard com grão de serigrafia.

## Refinar o prompt
- **Quadro inicial decide o estilo** (Soran, Tristanhimself, Sean Grindal): densidade de linha, sombras, perspectiva e contraste quente/frio vêm dele. Aprovar antes de gerar vídeo.
- **Com imagem de referência, escrever pouco** (Acrylic, Video Prompting): dizer o papel da imagem e o que muda; um movimento de câmera principal por plano; uma ação visível; emoção pelo corpo; escala por comparação. Guia de tamanho: até 700 caracteres em clipe simples, 1.200 em 10 a 15 s, 1.800 em 20 a 30 s.
- **Coreografia precisa** pede formato longo (`kling-prompt-director`): abertura, estilo, personagens, local, geografia, linha do tempo, áudio.
- **Traduzir o visual em desenho:** "linha que afina, sombra chapada em uma camada, cabelo como massa única, punho que incha rumo à lente por dois desenhos".
- **Contato exato:** nomear as duas superfícies, o sentido de cada uma e o que se vê entre elas; repetir o contato num plano aberto antes de alguém se mexer.
- **Estado que persiste:** quem foi arremessado segue o ângulo do golpe; marcas no chão e arma cravada continuam nos planos seguintes.

## Produção de luta (Sean Grindal / Acrylic)
1. Comparar o mesmo prompt de ficha em vários modelos de imagem (só os locais ou autorizados) e montar uma ficha única, corpo inteiro, com calçados e objetos.
2. **Bloqueio em Blender (opcional):** figuras simples e marcos fixos para conferir ritmo, distância e câmera; depois transcrever em linha do tempo. É planejamento, não entra como imagem no vídeo.
3. Rascunho longo em 480p, montar o melhor, refazer só os trechos ruins com tempos marcados.
4. Travar o corte antes de pagar acabamento ou upscale.

Custo relatado: cerca de US$ 70 num vídeo, perto de US$ 1 por segundo contando as falhas.

**Experimento, não padrão:** usar a ficha como primeiro quadro, segurar 0,25 s, corte seco e aparar depois. Contraria `fight-prompt-craft` (quadro inicial é uma cena, não folha) e há risco de a folha aparecer na tela. Testar uma vez em 480p antes de adotar.

## Técnicas de história
- Emoção antes da luta: personagem caído, uma lembrança, a virada.
- Final contido (um detalhe em silêncio) e diferença de poder mostrada pelo enquadramento.
- Série em torneio, com trilha gerada à parte.
- Fan art: conferir roupa e objetos contra a ficha.

## Saída
Informar: estilo escolhido e por quê (2 linhas), bloco de estilo, prompt, pendências.
