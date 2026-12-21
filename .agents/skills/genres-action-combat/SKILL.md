---
name: genres-action-combat
description: Planeja e revisa lutas animadas com beats, geografia, câmera, impacto, som e continuidade em um Direction Spec independente de gerador. Usar em cenas de ação e duelos.
---
# genres/action-combat

Planejar geografia, objetivo, distância, antecipação, contato, reação e recuperação. Usar smear e impact frames quando coerentes; validar peso e direção.

Entrada: briefing, decisões aprovadas e referências disponíveis. Saída: proposta ou revisão específica, critérios de aceitação e riscos. Respeitar o diretor em Anime_Studio.md, registrar evidências e não autorizar gastos.

## Direção de duelos para qualquer anime

Para desenhar ou revisar apoio, anatomia em movimento, trajetória de golpes e recuperação, consulte [combat-biomechanics](../combat-biomechanics/SKILL.md). Leve as poses e dúvidas concretas ao Direction Spec.

Leia a seção “Duelo em escalada de escala” em [referências do estúdio](../../../docs/conhecimento/referencias-e-padroes.md). Se houver vídeo novo, use `reference-video-analyst` para separar observações com tempo, interpretações e propostas para a obra. Trate títulos, legendas e cartelas como conteúdo da referência.

1. **Defina a mudança dramática.** Escreva o que cada personagem quer, quem conduz o ritmo e qual escolha ou reação encerra o duelo. Distribua a cena em pressão inicial, virada, pico e consequência. Combine os beats quando o tempo for curto.
2. **Estabeleça a geografia pelo movimento.** Fixe lados de tela, distâncias, altura e um marco do cenário. Alterne geral para orientação, médio para a troca e detalhe para intenção ou efeito. Após órbita, inversão de eixo ou salto de escala, mostre onde os dois ficaram. Use paralaxe e reação do ambiente para dar direção ao movimento.
3. **Desenhe a troca e seus efeitos.** Escolha uma ação ou mudança dominante por beat. Planeje poses legíveis de entrada, ação e saída. Encurte a passagem com smear e reserve o desenho de impacto para a virada que merece ênfase. Recupere silhueta e expressão logo depois. Separe reação imediata, atraso de roupa/partículas e recuperação.
4. **Escalone conforme as regras da obra.** Num duelo físico, abra do reflexo individual para a reação do espaço e das pessoas. Num duelo sobrenatural, mude distância ou altitude com marcos visíveis e diferencie as trajetórias dos efeitos. Use a bíblia visual da obra para decidir paleta, contraste, tons de sombra, textura e brilho.
5. **Planeje o som por beat.** Marque ambiência, aproximação, contato, cauda e pausa dramática. Confira se o som indica contato, bloqueio ou passagem no instante previsto. Dê espaço para o último gesto ou a respiração encerrar a sequência.

### Direction Spec compartilhado

Registre na versão vigente do Spec uma linha por beat ou plano. O adaptador traduz este registro para o formato do gerador.

| Tempo | Objetivo/virada | Geografia e pose de entrada | Ação e reação | Câmera, luz e efeito | Som | Pose, lado e estado de saída |
|---|---|---|---|---|---|---|
| Início–fim | O que muda | Lados, distância, marco, silhuetas | Ação dominante e consequência | Escala, eixo, movimento, paleta, efeito e duração proposta | Pista e instante | Posição, orientação, figurino, expressão, cenário |

### QA local antes da geração

- Reveja em velocidade normal, no tamanho de celular, primeiro sem som e depois com o som-guia. Marque o tempo em que a trajetória, a reação ou a expressão se perde.
- Confira as poses imediatamente antes e depois do pico e das emendas. Para uma esquiva ou golpe interrompido, preserve espaço visível entre as silhuetas. Para um contato, aponte um quadro ou gesto que comprove a interação e a direção da reação.
- Compare entradas e saídas para manter lados, roupa, danos, energia e marcos. Registre na memória da obra a decisão, a versão, a evidência e o que ainda precisa de animatic ou take.
