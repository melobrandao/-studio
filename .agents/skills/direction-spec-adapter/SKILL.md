---
name: direction-spec-adapter
description: Cria o Direction Spec neutro de modelo (planos, câmera, personagens, som, continuidade) e o converte em prompt para um gerador específico (Kling, Veo, Seedance, Higgsfield Anime Studio, outro). Usar para manter o estúdio independente de modelo ou ao trocar de plataforma.
---
# direction-spec-adapter

## Direction Spec (fonte de verdade) em `projects/<nome>/direcao/spec-vN.md`
- Logline e motor da ideia
- Personagens: descrição física fixa, cor da pele/cabelo/roupa, o que NUNCA mudar
- Mapa do local com lados fixos
- Planos: tempo, ângulo/lente, movimento, ação, fala (se houver), som, transição
- Paleta e luz por plano
- Restrições positivas ("exatamente UM prato") e riscos conhecidos (consultar `licoes-geracao.md`)

## Adaptadores
- **Kling 4.5 / Higgsfield texto:** skill `kling-prompt-director` (seções longas, até ~5.900 caracteres).
- **Modelos de clipe curto (3-8 s):** um prompt por plano, imagem inicial/final quando houver, referência de personagem.
- **Ferramenta nativa de anime (estilo + fps):** escolher o estilo pelo id do estúdio, texto curto, fps 12 ou 24 conforme o ritmo.
- **Novo modelo:** testar com 1 plano barato, registrar limites e custo em `licoes-geracao.md`, depois criar o adaptador.

## Regras
Spec nunca cita artistas, marcas ou nomes reais falados. Cada plano funciona sozinho. Versionar tudo; o adaptador só traduz, não decide arte. Nada é enviado sem autorização.
