---
name: core-visual-continuity
description: 'Continuidade visual entre planos: confere personagens contra a ficha JSON, objetos, lados, luz, clima e posição de cada um, testando os cortes em tempo real e três quadros de cada lado. Usar ao revisar storyboard, animatic, geração ou montagem, e antes de enviar plano a gerador.'
---
# core-visual-continuity

Objetivo: o público nunca perceber um erro de continuidade. Comparar plano anterior, atual e seguinte.

## Antes de gerar (storyboard e prompt)

1. Para cada personagem em quadro, rodar `python studio.py ficha <ficha.json>` e usar o trecho de prompt sem reescrever.
2. Montar a tabela de continuidade do plano: quem está em quadro, lado do quadro (esquerda/direita), direção do olhar, objetos na mão (e qual mão), estado do figurino (molhado, paletó no ombro, luva tirada), hora, clima e fonte de luz.
3. Conferir com o plano anterior: o que mudou tem motivo na história?
4. Respeitar a linha de eixo entre personagens que conversam.

## Depois de gerar ou montar

1. Assistir cada corte em tempo real e depois quadro a quadro, três quadros de cada lado.
2. Conferir contra a ficha: assinaturas `sempre_visivel`, hex aproximado de cabelo, roupa e olhos, número de tons de sombra.
3. Conferir objetos: aparece, some ou muda de mão sem motivo?
4. Conferir luz e clima: chuva, reflexos, hora do dia e temperatura de cor iguais dentro da mesma cena.
5. Conferir escala entre povos (anão, gnomo, humano, elfo).
6. Ver no tamanho de celular.

## Saída

Lista por plano: ok, ou erro com quadro exato, o que está errado, o que deveria estar (citando a ficha) e a correção mais barata (montagem, retoque local ou nova geração). Nova geração só com autorização.

## Critérios

Zero erro crítico (personagem irreconhecível, assinatura faltando, objeto trocando de mão, salto de eixo sem intenção). Preservar o ritmo e a identidade aprovados.
