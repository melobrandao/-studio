---
name: fight-scene-director
description: 'Dirige cenas de luta para vídeo gerado por IA (Kling, Seedance e outros): coreografia em tempos de golpe, mapa do espaço, câmera de ação, impacto, storyboard barato antes do vídeo, estados do lutador e remendo por composição. Usar em qualquer projeto de luta, duelo ou ação, junto com grill-me e kling-prompt-director.'
---
# fight-scene-director

Objetivo: transformar "dois lutadores, este estilo" em uma luta legível, com impacto e identidade estável, gastando o mínimo de crédito de vídeo.

No estúdio já existem `combat-biomechanics` e `genres-action-combat`; esta skill não os substitui. Ela cobre o fluxo, a câmera e o impacto; use `fight-prompt-craft` para escrever o prompt.

## Fontes e confiança
Técnicas de comunidade e de cursos públicos (Higgsfield Academy "Direct AI fight scenes", FAQ da invideo, skill muapi-ai-fight-scene) mais as lições do estúdio. O post do X enviado pelo diretor NÃO pôde ser aberto; reler quando o texto for colado. Testar cada técnica e registrar em `docs/conhecimento/licoes-geracao.md`.

## Fluxo (em ordem)
1. **Entrevista:** rodar `grill-me` (gancho, estilo, duração, lutadores, final).
2. **Blueprint antes do movimento:** escrever a luta em batidas de 1 golpe cada (preparação, contato, reação, consequência). Pouco golpe e bem legível vale mais do que muita troca confusa. Uma técnica por plano.
3. **Mapa do espaço:** lados fixos (A à esquerda, B à direita), chão, obstáculos, de onde vem a luz. Não cruzar o eixo (regra dos 180°) sem corte claro.
4. **Fichas de identidade por lutador e por estado:** uma ficha nomeada por lutador, e fichas separadas para "antes", "durante" (suor, rasgos) e "depois" (marcas, roupa rasgada). Referências distintas evitam o modelo misturar os dois lutadores ou copiar o herói nos dois papéis.
5. **Storyboard barato:** grade de imagens (cada painel anotado com câmera, ação e clima) antes de gastar vídeo; imagem custa menos que vídeo. Refazer só o painel ruim. Atenção: o contrato do estúdio proíbe desenho provisório como entrada de vídeo; só usar painéis aprovados como arte final.
6. **Rascunho 480p** de cada plano (3 a 6 s). Orçar cerca de 3 gerações por plano utilizável.
7. **Remendo:** quando nenhum take acerta o plano inteiro, compor os melhores segundos de 2 ou mais takes do mesmo prompt (ver `video-fix-compositing`).
8. **Pós:** corte no movimento, impact frames, som, correção de cor, upscale.

## Câmera de ação (palavras que ajudam)
handheld shake, fast dolly, crash zoom, extreme foreshortening, orbit, whip-pan, low angle, over-the-shoulder, continuous shot, snap zoom, speed ramp (slow motion no contato). Dica da comunidade: estilo "documentário de guerra" faz tremedeira parecer combate e esconde incoerência entre quadros. Kling rende bem em câmera lenta de contato; modelos como Seedance 2.0 são citados para ação com contato pesado (testar se estiverem acessíveis).

## Impacto e física (o que o espectador sente)
- Ordem de cada golpe: antecipação curta, golpe rápido, contato, hit-stop (1 a 3 quadros parados), reação do corpo e do cenário (poeira, vento, estilhaço), recuo.
- Impact frame só no golpe decisivo (negativo branco/preto com tinta), nunca contínuo.
- Peso: dizer o tipo de lutador (acrobático, lutador de MMA, soco pesado) e a velocidade em segundos; o Kling segue o tempo escrito (0,6 s vira muito mais rápido que 1,5 s).
- Intensidade: verbos de força geram exagero; descreva o resultado ("o oponente desliza dois passos") e use "gentle" quando quiser leveza.
- Escala e transformação: dar medidas ("a esfera de energia do tamanho do tronco dele") em vez de adjetivos.
- Preservar a física no corte de impacto: o corte entre golpe e reação mantém direção do movimento (golpe da esquerda para a direita, corte, corpo continua indo para a direita).

## Cobertura cinematográfica (em vez de "câmera de videogame")
Evitar câmera fixa lateral e atrás do personagem o tempo todo. Alternar: plano geral que mostra o espaço, plano médio de golpe, close do rosto na reação, detalhe (punho, pé, olho), câmera subjetiva no impacto, câmera flutuante seguindo por trás só em trechos contínuos. Um plano contínuo longo exige descrever o caminho da câmera.

## Prompt de plano de luta (modelo curto)
`[estilo]. [lugar e luz]. [lutador A, descrição fixa] vs [lutador B, descrição fixa]. Plano [tipo/lente], [movimento de câmera], [duração]. 0:00-0:01 preparação..., 0:01-0:02 contato..., 0:02-0:03 reação.... Física: .... Som: .... Restrições: exatamente dois lutadores, sem texto, mantendo roupas e cores.`
Manter o mestre em inglês; variante em chinês só para teste A/B.

## Riscos conhecidos
Identidade se mistura entre lutadores; membros extras; golpes que atravessam o corpo; câmera engole o golpe; fala demais; personagens de franquia e pessoas reais (direitos). Verificar com `video-review-qa`.
