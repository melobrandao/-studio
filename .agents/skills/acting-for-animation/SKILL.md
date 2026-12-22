---
name: acting-for-animation
description: 'Direção de atuação para animação gerada por IA: objetivo e obstáculo do personagem, reação antes da ação, olhar, pausas, timing em segundos e microgestos escritos no prompt. Usar ao dirigir qualquer plano com personagem (comédia, drama ou luta) e ao revisar atuação em takes.'
---
# acting-for-animation

Base: princípios clássicos de atuação para animadores (objetivo e obstáculo, reação, clareza, apelo) e as lições do estúdio. A página do skilldb enviada pelo diretor não pôde ser aberta nesta sessão; se o texto for colado, comparar e atualizar esta skill.

## Princípios aplicados ao prompt
1. **Objetivo e obstáculo:** todo plano com personagem responde "o que ele quer agora e o que o impede?". Escrever no prompt (ex.: "o garoto quer o espeto, o prato está vazio"). Atuação sem objetivo vira pose.
2. **Pensar antes de agir:** o olhar vem primeiro, o corpo depois. Descrever a ordem: olha, entende, reage. Ex.: "eyes go wide, then the head turns".
3. **Reação é atuação:** o personagem que escuta ou observa carrega o humor e o drama (um congela no lugar, a outra sorri só com os olhos). Reservar 1 a 1,5 s para reações.
4. **Uma emoção legível por plano**, com um gesto grande e claro. Detalhes demais confundem o modelo.
5. **Olhar e direção:** dizer para onde cada um olha e a que distância. Olhar para a câmera só de propósito.
6. **Ritmo e pausa (holds):** segurar 2 a 4 quadros no pico da emoção ou do golpe; pausas dão peso. Kling segue o tempo escrito: 0,6 s é rápido, 1,5 s é calmo.
7. **Antecipação, ação, consequência:** preparar o gesto (recuar antes de bater), executar, mostrar o efeito (poeira, cabelo, ombro cedendo).
8. **Personalidade no movimento:** um adjetivo de movimento por personagem (animado e desajeitado, atlético, pesado e lento).
9. **Mãos e props:** mãos fazem o personagem acreditável; manter o objeto na mão durante todo o gesto (lição do espeto).
10. **Apelo:** silhueta clara, expressão simples, proporção estável entre planos.

## Para lutas
O lutador atua entre os golpes: respiração, olhar de leitura do adversário, dor, medo, confiança. Um close de olho antes de um golpe decisivo e um close de reação depois valem mais do que mais trocas de golpes. Combinar com `fight-scene-director`.

## Como escrever no prompt
`[personagem], [objetivo]. 0:00-0:01 olha para X (olhos arregalam). 0:01-0:02 [gesto]. Segura 3 quadros. Reação: ...` Usar verbos concretos e resultado visível, evitar "sad", "angry" soltos: descrever o que o rosto e o corpo fazem.

## Revisão de atuação (com `video-review-qa`)
Perguntar: o objetivo está claro? O olhar guia o espectador? Existe reação? A emoção lê sem som? O movimento combina com a personalidade? Há pausa no pico?
