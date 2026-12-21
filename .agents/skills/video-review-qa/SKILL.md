---
name: video-review-qa
description: Revisa um vídeo gerado por IA contra o prompt e o canon do projeto, listando problemas por timestamp com a causa provável no texto do prompt e a correção. Usar sempre que o diretor enviar um vídeo gerado ou pedir "revisa".
---
# video-review-qa

## Passos
1. `ffprobe` e contact sheets 1 fps com timestamp; quadros densos (4 fps) onde houver corte, golpe ou deformação.
2. Checklist por plano: cor local de cada personagem e objeto (vazamento de cor), rosto legível, mãos e objetos de gag, continuidade de cenário e lados, proporção dos figurantes, props que não deveriam existir, câmera invadida por objetos, impact frame só na piada, final cumpriu o plano.
3. Tabela: timestamp | problema | palavra do prompt que provavelmente causou | correção.
4. Ler `docs/conhecimento/licoes-geracao.md` antes (não repetir erros) e atualizá-lo depois.
5. Entregar: o que funcionou, problemas, versão corrigida do prompt, custo estimado e alternativa em clipes curtos. Pedir confirmação humana para falas e áudio.
6. Se for correção barata, considerar pós (FFmpeg: matiz seletivo, corte, velocidade) antes de regenerar.

## Regra
Rever não autoriza gastar crédito; pedir autorização antes de nova geração (AGENTS.md).
