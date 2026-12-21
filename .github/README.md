# Studio

Estúdio independente de anime original. Cada obra vive na sua própria pasta, com direção, personagens e assets organizados para trabalho em dupla.

## Obras

As obras em produção ficam privadas até a estreia.

## Como trabalhamos

👉 **[Arquitetura e fluxo do estúdio](../ARQUITETURA.md)**: quem faz o quê, onde cada coisa fica e o caminho da ideia ao vídeo, com diagramas.

1. **Direção antes da geração.** Briefing → personagens e cenários → storyboard → animatic com som → só então animação.
2. **Personagem pela ação.** A personalidade aparece no jeito de agir no mundo, não em explicação.
3. **Ficha como fonte única.** Cada personagem tem um `ficha.json`. O texto legível e o prompt são gerados a partir dele, para o personagem não mudar entre imagens.
4. **Local primeiro.** Imagens geradas na própria máquina com ferramentas abertas (ComfyUI + Animagine XL 4.0). Crédito pago só para animação, e com aprovação.
5. **Original sempre.** Obras citadas servem de clima e arquétipo. Sem marcas, logos, músicas ou designs de terceiros.

## Estrutura

```
.agents/skills/                    skills: instruções que o Claude e o Codex seguem
config/skill_registry.json         índice das skills
studio.py, scripts/comfy_*.py      fichas, prompts e geração local de imagens
projects/<obra>/README.md          visão geral da obra
projects/<obra>/direcao/           briefing e decisões
projects/<obra>/personagens/<id>/  ficha.json, ficha.md e imagens com semente e prompt
```

As skills `grill-me-matt` e `grilling` vêm de [mattpocock/skills](https://github.com/mattpocock/skills) (licença MIT; ver [avisos](../.agents/skills/THIRD_PARTY_NOTICES.md)). O restante é do estúdio.

---

© 2026 melobrandao. Todos os direitos reservados. Repositório público para acompanhar o trabalho; não há licença de reuso das obras.
