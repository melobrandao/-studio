# Anime Studio — contrato do agente

Vale para qualquer assistente de IA que trabalhe neste repositório (Claude Code, Codex ou outro). **Se existir `AGENTS.local.md` na raiz, leia-o também: ele traz as regras privadas da máquina do estúdio e prevalece sobre este arquivo.**

## Papéis

- **Diretor:** dono do estúdio. Tem a última palavra sobre ideia, estilo, gasto e publicação.
- **Colaboradores:** propõem e revisam. Mudanças aprovadas pelo diretor entram nos documentos da obra.
- **Agente de IA:** entrevista, escreve, organiza, roda os scripts locais, confere os resultados e registra o que foi feito. Skills são instruções, não processos autônomos.

## Inicialização

1. Ler este arquivo e, se existir, o `AGENTS.local.md`.
2. Ler o README da obra em `projects/<obra>/` e o `direcao/briefing.md` dela.
3. Ler só as skills relevantes, pelo índice `config/skill_registry.json`. Para entrevistar o diretor, usar `grill-me`. Para personagens, `core-character-design`.

## Dinheiro, dados e serviços externos

- Não usar APIs pagas por padrão. Antes de qualquer operação externa ou paga, informar **objetivo, preço, saldo e alternativa gratuita** e esperar a autorização do diretor, operação por operação.
- Não repetir uma submissão cujo resultado é incerto.
- Não extrair cookies, não registrar segredos ou tokens em arquivos e não contornar autenticação ou termos de uso de serviços.
- Não publicar, enviar arquivos nem fazer push sem autorização.
- Local primeiro: tudo o que dá para fazer de graça na máquina (imagens no ComfyUI, storyboard, animatic, montagem) é feito localmente.

## Produção

Fluxo: **briefing → crítica → bíblia visual → personagens e mundo → shot list → storyboard/animatic com som → QA local → autorização → geração → montagem → QA final → aprendizado.** O diagrama está em [ARQUITETURA.md](ARQUITETURA.md).

- Direção de arte escolhida por obra. Registrar na bíblia visual de cada obra a paleta, o contraste, a quantidade de tons de sombra, a textura e os brilhos.
- Conferir o resultado no tamanho de tela de celular e em movimento. Se a luz esconder a expressão ou deixar todos os personagens com o mesmo acabamento genérico, simplificar.
- Gênero e estilo são independentes. Preservar ritmo, identidade e continuidade.
- **Personagem pela ação:** a personalidade aparece no jeito de agir no mundo, em microinterações, e não em explicação.
- **Ficha como fonte única:** cada personagem tem `projects/<obra>/personagens/<id>/ficha.json`. A `ficha.md` e o prompt são gerados por `python studio.py ficha <ficha.json> --md`. Para corrigir um personagem, corrige-se a ficha, nunca o prompt solto.
- Imagens locais: `scripts/comfy_iniciar.ps1` abre o ComfyUI; `python scripts/comfy_ficha.py <ficha.json> --modo retrato|giro|expressoes` gera, salvando versão, semente e prompt. Nunca sobrescrever uma versão.
- **Original sempre:** referências servem só para clima e arquétipo. Sem marcas, logos, músicas ou designs de terceiros. Paródias evocam sem copiar nome, logo, fonte ou desenho.

## Agentes revisores

Três revisores independentes, com instruções em `.agents/skills/agente-*` (fonte única):

| Agente | Quando usar |
|---|---|
| `agente-critico` | Antes de aprovar briefing, roteiro, storyboard ou animatic, e antes de gastar crédito. |
| `agente-continuidade` | Depois de gerar imagens e antes de aprovar uma folha ou mandar um plano ao gerador pago. |
| `agente-direitos` | Antes de qualquer publicação, push ou envio externo. |

No Claude Code eles rodam como subagentes com contexto próprio (`.claude/agents/`): crítico e continuidade só leem arquivos; direitos também roda comandos de consulta, como `git ls-files`. No Codex, use a skill de mesmo nome. Revisores só apontam: não editam, não geram e não gastam.

## Lutas

Para criar ou revisar uma luta, seguir as skills `genres-action-combat` e `combat-biomechanics`. Registrar beats, continuidade e som na direção da obra antes de adaptar para qualquer gerador.

## Qualidade e registro

- Não declarar pronto sem evidência (arquivo gerado, teste rodado, imagem conferida).
- Em comparações de pós-produção, usar o mesmo trecho, tamanho e cadência. Indicar o tempo ou quadro do ganho e de qualquer defeito, inclusive em movimento. Distinguir áudio conferido de faixa apenas detectada.
- Para retomar uma tarefa longa, registrar o objetivo, a última versão verificada, a evidência e o próximo passo. Se uma etapa travar, concluir o que for independente e apontar o bloqueio na entrega.
- Não sobrescrever arquivos de outra pessoa ou conflitantes.
- Registrar decisões novas no briefing da obra.

## Publicação neste repositório

O `.gitignore` da raiz é uma **lista de liberação**: só entra o que está liberado ali (skills, scripts de ficha, documentação e as obras listadas em `projects/.gitignore`). Nunca liberar arquivos privados, como `AGENTS.local.md`, registros de orçamento, ferramentas, modelos ou projetos não originais.
