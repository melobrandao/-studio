# Como o estúdio funciona

Este documento explica, sem jargão, como uma obra sai da ideia e chega ao vídeo final: quem faz o quê, onde cada coisa fica guardada e quando entra dinheiro.

## Em uma frase

**Pessoas decidem, a IA organiza e executa, o computador do estúdio gera as imagens de graça, e o serviço pago só entra no fim, para animar, com autorização.**

## Quem participa

| Quem | Papel |
|---|---|
| **Diretor** (dono do estúdio) | Tem a ideia e aprova cada etapa. Nada avança sem ele. |
| **Colega** | Cocria a obra: propõe ideias, revisa e ajusta personagens, cenários e roteiro. |
| **Assistente de IA** (Claude Code ou Codex, dentro do VS Code) | Entrevista o diretor, escreve os documentos, monta os prompts, roda os scripts, confere os resultados e registra tudo. Não gasta dinheiro nem publica sem autorização. |
| **Computador do estúdio** (placa NVIDIA de 8 GB) | Gera as imagens localmente com ferramentas abertas, sem custo por imagem. |
| **Serviço pago de vídeo** (Kling, via Higgsfield) | Anima os planos finais. Custa crédito, então só é usado com autorização, plano a plano. |

O Claude e o Codex são intercambiáveis: os dois leem os mesmos arquivos e seguem as mesmas instruções (as "skills"). Qualquer um continua o trabalho do outro.

## O fluxo, do começo ao fim

```mermaid
flowchart TD
    A["💡 Ideia do diretor"] --> B["🎤 Entrevista<br/>(perguntas uma a uma,<br/>sempre com uma sugestão)"]
    B --> C["📄 Briefing<br/>história, mundo, estrutura, regras"]
    C --> D["🧾 Fichas<br/>personagens e cenários<br/>(ficha.json)"]
    D --> E["⚙️ Script monta o prompt<br/>sempre com as mesmas palavras"]
    E --> F["🖥️ Geração local<br/>ComfyUI + modelo aberto<br/>grátis, no computador do estúdio"]
    F --> G{"👀 Revisão<br/>bate com a ficha?"}
    G -- "não" --> H["✏️ Ajusta a FICHA<br/>(nunca a imagem)"]
    H --> E
    G -- "sim" --> I["✅ Diretor aprova<br/>vira referência oficial"]
    I --> J["🎬 Storyboard e animatic com som<br/>(local, grátis)"]
    J --> K{"💳 Autorização<br/>preço, saldo, alternativa"}
    K -- "aprovado" --> L["🎞️ Animação no serviço pago<br/>só os planos que precisam"]
    K -- "não" --> J
    L --> M["🔍 Controle de qualidade<br/>celular, movimento, continuidade"]
    M --> N["📱 Montagem final<br/>legendas PT e EN"]
    N --> O["🚀 Publicação<br/>com autorização"]
```

### Cada etapa explicada

1. **Entrevista.** A IA faz uma pergunta por vez, sempre com uma sugestão ("Sugiro X, porque Y. Pode ser?"). O diretor responde "ok" ou ajusta. Assim só o que o diretor sabe vem dele, e o resto é proposto.
2. **Briefing** (`projects/<obra>/direcao/briefing.md`). Reúne tudo o que foi decidido: logline, mundo, personagens, estrutura segundo a segundo, estilo, som, final, regras de direitos e riscos. É a fonte da história.
3. **Fichas** (`projects/<obra>/personagens/<id>/ficha.json`). Cada personagem tem uma ficha com aparência, cores exatas (código hex), objetos que nunca mudam, manias, detalhe íntimo, voz, relações e o texto-base do prompt. **A ficha é a fonte única**: se o personagem muda, muda aqui.
4. **Prompt montado por script.** Um script lê a ficha e escreve o prompt. Como as palavras são sempre as mesmas, o personagem não "deriva" de uma imagem para outra. A mesma ficha também gera a `ficha.md`, a versão legível para pessoas.
5. **Geração local.** O prompt vai para o ComfyUI, um programa aberto que roda no computador do estúdio, com o modelo de anime Animagine XL 4.0 (aberto, com uso comercial das imagens permitido). Cada imagem é salva com um `.json` ao lado com a **semente** e o prompt, para poder ser refeita idêntica.
6. **Revisão.** A IA compara a imagem com a ficha (cores, objetos, idade, proporções) e aponta o que errou. O diretor decide.
7. **Ajuste.** O conserto é feito **na ficha**, e gera-se de novo. Nunca se "remenda" o prompt à mão, para não perder a consistência.
8. **Aprovação.** A imagem aprovada vira referência oficial do personagem, e é ela que o serviço de vídeo usa depois para manter o rosto igual em todos os planos.
9. **Storyboard e animatic.** Os quadros e o ritmo com som-guia são montados localmente, de graça, e conferidos no tamanho de celular.
10. **Autorização.** Antes de qualquer gasto, a IA informa objetivo, preço, saldo e alternativa gratuita, e espera o "sim".
11. **Animação paga.** Só os planos que precisam de movimento de verdade. Planos parados, chuva e parallax são feitos localmente.
12. **Qualidade, montagem e publicação.** Conferência em movimento e no celular, legendas em português e inglês, publicação só com autorização.

## Onde cada coisa fica

```mermaid
flowchart LR
    subgraph GH["🌐 GitHub (este repositório, público)"]
        R1["README e arquitetura"]
        R2["Obras originais liberadas<br/>briefing, fichas, imagens"]
        R3["Skills e scripts de personagem<br/>instruções e automações da IA"]
    end
    subgraph PC["🖥️ Computador do estúdio (privado)"]
        P1["Ferramentas<br/>ComfyUI, modelo, FFmpeg, Krita"]
        P2["Ferramentas de produção<br/>e configurações locais"]
        P3["Outros projetos e testes"]
        P4["Orçamento e registros"]
    end
    subgraph EXT["☁️ Serviço pago (só com autorização)"]
        X1["Kling via Higgsfield"]
    end
    R3 -- "guia a IA" --> R2
    P1 -- "imagens grátis" --> R2
    R2 -- "referência aprovada" --> X1
    X1 -- "vídeo" --> P3
```

- **No GitHub** entra só o que foi liberado: as obras originais (briefing, fichas, imagens), as **skills** (`.agents/skills/`, as instruções que o Claude e o Codex seguem, listadas em `config/skill_registry.json`) e os scripts de personagem (`studio.py`, `scripts/comfy_ficha.py`, `config/comfyui.json`). Um filtro (`.gitignore`) bloqueia todo o resto. Para liberar uma obra nova, adiciona-se uma linha com o nome da pasta dela em `projects/.gitignore`.
- **No computador do estúdio** ficam as ferramentas instaladas (ComfyUI, modelo, FFmpeg, Krita), o orçamento, os registros, os testes e os outros projetos.
- **O serviço pago** recebe só a referência aprovada e o prompt do plano, nada mais.

## Estrutura do repositório

```
.agents/skills/                   instruções da IA, uma pasta por especialidade
config/skill_registry.json        índice das skills (Claude e Codex usam o mesmo)
config/comfyui.json               modelo e parâmetros da geração local
studio.py                         valida fichas e monta prompts (python studio.py ficha <ficha.json> --md)
scripts/comfy_ficha.py            gera imagens no ComfyUI a partir da ficha
scripts/comfy_iniciar.ps1         abre o ComfyUI local
projects/<obra>/                  cada obra original
```

## Estrutura de uma obra

```
projects/<obra>/
├── README.md                     visão geral da obra
├── direcao/
│   └── briefing.md               decisões de direção (a história)
└── personagens/
    └── <id>/
        ├── ficha.json            fonte única do personagem (edite aqui)
        ├── ficha.md              versão legível, gerada pela ficha
        └── retrato/
            ├── retrato-v03-2.png imagem gerada (nunca sobrescrita)
            └── retrato-v03.json  semente, prompt e parâmetros
```

Versões nunca são apagadas nem sobrescritas: `v01`, `v02`, `v03`… Assim dá para voltar atrás e comparar.

## As regras que protegem o trabalho

- **Nada é gasto nem publicado sem autorização** do diretor, com preço e saldo informados antes.
- **Local primeiro.** Tudo o que pode ser feito de graça no computador do estúdio é feito lá.
- **A ficha manda.** Personagem que muda, muda na ficha.
- **Original sempre.** Obras de referência servem só para clima e arquétipo. Sem marcas, logos, músicas ou designs de terceiros.
- **Tudo registrado.** Cada imagem guarda como foi feita, e cada decisão entra no briefing.

## Como o colega participa

1. Ler o README da obra e o briefing.
2. Sugerir mudanças por *issue* ou *pull request* no GitHub, explicando o porquê. Para personagem, a sugestão é na `ficha.json`.
3. O diretor aprova. A IA aplica, gera as imagens novas e atualiza o repositório.
