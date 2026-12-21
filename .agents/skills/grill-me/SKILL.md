---
name: grill-me
description: 'Entrevista o diretor, uma pergunta por vez e com resposta recomendada, até a ideia, o estilo e as decisões de um filme ficarem fechados. Usar quando o diretor disser "grill me", "me interroga", "me questiona", ao começar um projeto novo (ex.: o filme de luta) ou quando a ideia estiver vaga e errar custaria crédito.'
---
# grill-me (versão do estúdio)

Objetivo: tirar do diretor só o que só ele sabe (ideia, tom, estilo, limites) e fechar o resto por padrão sensato, antes de gastar uma geração. Complementa a regra de `kling-prompt-director` (perguntar no máximo uma coisa): aqui o diretor PEDIU ser interrogado, ou o projeto é novo e caro de refazer.

## Regras
1. Uma pergunta por vez. Cada pergunta traz a sua recomendação ("Sugiro X, porque Y. Pode ser?"), para o diretor responder "ok" ou ajustar.
2. Se a resposta já está no repositório (AGENTS.md, licoes-geracao.md, spec do projeto), não perguntar: ler e seguir.
3. No máximo 8 perguntas. Parar quando a ideia couber numa frase, o estilo for claro e os riscos estiverem listados.
4. Ordem: (a) a ideia em uma frase e o gancho dos 2 primeiros segundos; (b) quem assiste (fã ou não) e onde posta (stories 9:16, feed 16:9); (c) estilo e 2 referências (vídeos/prompts); (d) duração e orçamento (créditos, gerações gratuitas); (e) personagens fixos e o que nunca pode mudar; (f) fala, voz e trilha (energia da música); (g) limites e direitos (nomes reais, marcas, franquias); (h) como será o final.
5. Aproveitar as lições: perguntar sobre o que historicamente deu errado (objeto de gag, cor de personagem, posição de cada um, motivação da fala, intensidade da ação).
6. Não gerar, enviar nem gastar crédito durante a entrevista.

## Saída
Ao final, escrever em `projects/<nome>/direcao/briefing.md`: logline, estilo e referências, personagens fixos, plano de duração/créditos, restrições e riscos, e entregar ao `direction-spec-adapter` / `kling-prompt-director`. Registrar decisões novas em `docs/conhecimento/diario.md`.

## Exemplo de pergunta
"Pergunta 1/6: qual é o gancho dos 2 primeiros segundos? Sugiro um golpe visto de um ângulo impossível (câmera dentro de um objeto) seguido de um corte seco ao rosto do lutador. Pode ser?"
