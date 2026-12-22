# Studio

Estúdio independente de anime original. Cada obra vive na sua própria pasta, com direção, personagens e assets organizados para trabalho em dupla.

## Obras

As obras em produção ficam privadas até a estreia. Este repositório mostra o processo, as skills e as ferramentas.

## Como trabalhamos

👉 **[Arquitetura e fluxo do estúdio](../ARQUITETURA.md)**: quem faz o quê, onde cada coisa fica e o caminho da ideia ao vídeo, com diagramas.

1. **Direção antes da geração.** Briefing → personagens e cenários → storyboard → animatic com som → só então animação.
2. **Personagem pela ação.** A personalidade aparece no jeito de agir no mundo, não em explicação.
3. **Ficha como fonte única.** Cada personagem tem um `ficha.json`. O texto legível e o prompt são gerados a partir dele, para o personagem não mudar entre imagens.
4. **Local primeiro.** Imagens geradas na própria máquina com ferramentas abertas (ComfyUI + Animagine XL 4.0). Crédito pago só para animação, e com aprovação.
5. **Original sempre.** Obras citadas servem de clima e arquétipo. Sem marcas, logos, músicas ou designs de terceiros.

## Do rascunho ao vídeo: processo e ferramentas

| Etapa | O que acontece | Skills que guiam | Ferramenta |
|---|---|---|---|
| 1. Ideia | A IA entrevista o diretor, uma pergunta por vez | `grill-me`, `studio-director` | Claude Code ou Codex |
| 2. Crítica | Um revisor que não criou nada procura os furos | `agente-critico` | Claude Code ou Codex |
| 3. História | Roteiro, conflito, pistas e ritmo | `core-storytelling`, `mystery-drama-structure`, `cena-anime` | Claude Code ou Codex |
| 4. Estilo | Traço, paleta e sombra da obra são escolhidos e travados | `style-repertoire`, `animation-styles-library`, `artistic-*` | Claude Code ou Codex |
| 5. Personagens e cenários | A ficha vira prompt, e o prompt vira imagem | `core-character-design`, `character-design-review` | `studio.py`, ComfyUI, Animagine XL 4.0 |
| 6. Continuidade | Cada imagem é comparada com a ficha | `agente-continuidade` | Claude Code ou Codex |
| 7. Retoque | Correções à mão | `video-fix-compositing` | Krita |
| 8. Storyboard e animatic | A cena inteira em rascunho, com tempo e som | `core-storyboard`, `narration-shotlist`, `acting-for-animation` | Python, FFmpeg |
| 9. Lutas | Golpes, peso, câmera e impacto | `fight-scene-director`, `fight-choreography-reactive`, `combat-biomechanics` | Blender (bloqueio opcional) |
| 10. Prompt de vídeo | O prompt é escrito e auditado antes de gastar | `kling-prompt-director`, `self-contained-shots`, `video-prompt-audit` | Claude Code ou Codex |
| 11. Animação | Só os planos aprovados, com preço e autorização | `ai-animation-failure-fixes` | Kling via Higgsfield (pago) |
| 12. Acabamento | Montagem, ampliação, som e exportação | `core-post-production`, `video-review-qa`, `export-profiles` | FFmpeg, Real-ESRGAN |
| 13. Publicação | Triagem de direitos, marcas e dados pessoais | `agente-direitos` | Claude Code ou Codex |

As skills são arquivos de texto com instruções. Elas não rodam sozinhas: a IA lê a que serve para a etapa. A lista completa está em [skill_registry.json](../config/skill_registry.json).

## O que instalar e quanto ocupa

As ferramentas e os modelos **não vêm neste repositório**. Cada um é instalado na sua máquina. Os tamanhos abaixo foram medidos já instalados no computador do estúdio (Windows, NVIDIA RTX 5060 Ti de 8 GB) em dezembro de 2026 e mudam conforme a versão.

**Para gerar as imagens: cerca de 11 GB**

| Item | Para que serve | Espaço |
|---|---|---|
| [Python 3.12](https://www.python.org/downloads/) | Roda os scripts do estúdio | não medido |
| [ComfyUI portátil](https://github.com/comfyanonymous/ComfyUI) | Gera as imagens na placa de vídeo | 4,5 GB |
| [Animagine XL 4.0 opt](https://huggingface.co/cagliostrolab/animagine-xl-4.0) | Modelo de imagem anime | 6,5 GB |

**Para retocar, montar e finalizar: mais 1,3 GB**

| Item | Para que serve | Espaço |
|---|---|---|
| [FFmpeg](https://ffmpeg.org/download.html) | Animatic, montagem e exportação | 0,6 GB |
| [Krita](https://krita.org/) | Retoque e desenho | 0,6 GB |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | Ampliação de imagem e vídeo | 0,05 GB |

**Opcionais**

| Item | Para que serve | Espaço |
|---|---|---|
| [Blender](https://www.blender.org/) | Bloqueio de câmera e luta em 3D | 0,9 GB |
| [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | Marcação de boca a partir da fala | 0,15 GB |
| [Wan 2.1](https://github.com/Wan-Video/Wan2.1) [VACE](https://github.com/ali-vilab/VACE) 14B, versão Q4, com [ComfyUI-GGUF](https://github.com/city96/ComfyUI-GGUF) | Vídeo curto local, em 848 × 480 | 18 GB |
| [FramePack](https://github.com/lllyasviel/FramePack) | Vídeo local a partir de imagem (em avaliação, ainda sem resultado aprovado) | 49 GB, com os instaladores |

Imagens, retoque e montagem pedem cerca de **12 GB**. Com o Wan 2.1, cerca de **30 GB**. Deixe folga para as imagens e os vídeos da obra. Claude Code ou Codex e o Higgsfield exigem conta própria, e o Higgsfield cobra por crédito.

### Primeiros passos (Windows)

1. Clone o repositório e entre na pasta:
   ```powershell
   git clone https://github.com/melobrandao/-studio.git anime-studio
   cd anime-studio
   ```
2. Baixe o ComfyUI portátil para NVIDIA e extraia em `tools/ComfyUI_windows_portable`.
3. Baixe o arquivo `animagine-xl-4.0-opt.safetensors` e coloque em `tools/ComfyUI_windows_portable/ComfyUI/models/checkpoints`.
4. Confira uma ficha e veja o prompt que ela monta. Este passo só precisa do Python:
   ```powershell
   python studio.py ficha projects/exemplo/personagens/lia-exemplo/ficha.json
   ```
5. Abra o ComfyUI em um terminal e gere a imagem em outro:
   ```powershell
   .\scripts\comfy_iniciar.ps1
   python scripts/comfy_ficha.py projects/exemplo/personagens/lia-exemplo/ficha.json --modo retrato
   ```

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
