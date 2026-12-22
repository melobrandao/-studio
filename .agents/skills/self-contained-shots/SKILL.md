---
name: self-contained-shots
description: Estrutura de prompt multiplano no Kling 4.5 em que cada plano carrega sozinho os detalhes de que precisa (rosto, roupa, luz, cenário), em vez de uma ficha geral no início. Usar ao escrever ou reparar prompts com vários cortes quando o estilo ou o personagem deriva a cada corte.
---
# self-contained-shots

Origem: post de @keytolife1990 (em chinês, 2026-12-21, lido no navegador) que cita uma comparação de @The_3spy_Studio (2026-12-18) feita no Kling 4.5: mesma cena, quase as mesmas palavras, mudando só a estrutura. Os resultados são autodeclarados e a comparação em vídeo não foi vista por nós. Tratar como hipótese forte e testar em 480p.

## A ideia
Em prompts multiplano, a deriva de estilo e de personagem aparece no corte. Em vez de aumentar palavras, mude ONDE ficam os detalhes:
1. Não empilhe aparência, roupa e luz no início como "configuração geral" e deixe os planos só com uma frase seca de ação.
2. Escreva, dentro de cada plano, os detalhes que ele realmente mostra, para que o modelo, ao desenhar aquele plano, tenha a exigência de imagem completa ali mesmo.
3. Se não quiser dividir à mão, peça a uma IA: "distribua as configurações de personagem e cena do meu início por cada plano conforme a necessidade, de modo que cada plano, lido sozinho, descreva a imagem inteira."
4. Modelos digerem prompts longos de formas diferentes: teste um trecho curto antes de gerar o longo, para gastar menos crédito.

## Impacto no nosso formato
Nossos prompts longos usam SCENE CONTEXT, CHARACTERS e LOCATION MAP no topo e planos curtos abaixo. Esta técnica sugere um teste A/B:
- **A (atual):** ficha no topo, planos curtos.
- **B (nova):** um resumo curto no topo (estilo e regras) e, em CADA plano, repetir só o necessário daquele plano (quem aparece, roupa visível, luz, lugar).
Cuidado: repetir detalhes que não aparecem no plano os faz aparecer (lição do estúdio: cor e objeto citados viram coisa na tela). Por isso, só repetir o que é visível naquele plano.
Limite de caracteres (~6.000): B tende a ser mais longo; cortar ações redundantes.

## Como testar
Mesmo trecho de 10 a 15 s, duas versões (A e B), mesmo rascunho 480p, duas gerações de cada. Comparar: o personagem muda de roupa ou rosto no corte? O estilo deriva? Registrar em `docs/conhecimento/licoes-geracao.md`. Só com autorização de crédito (rascunho gratuito primeiro).

Combinar com `kling-prompt-director`, `video-prompt-audit` e `ai-animation-failure-fixes`.
