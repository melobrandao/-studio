---
name: ai-animation-failure-fixes
description: 'As cinco falhas recorrentes de animação com IA e a correção de cada uma: deriva para fotorrealismo, personagem que muda, contato entre personagens, nenhum take perfeito e projeto que estoura o contexto. Usar na revisão de takes e ao planejar uma produção.'
---
# ai-animation-failure-fixes

Fonte: guia público da invideo (marcado como vendor); regras testadas ou não no estúdio, registrar o resultado em `licoes-geracao.md`.

1. **Deriva para o fotorrealismo.** Escrever proibição explícita no bloco de estilo ("not live action, not photorealistic") e anexar o bloco em TODO prompt, não só no primeiro.
2. **Personagem muda entre planos.** Fichas multiângulo com closes; gerar 4 opções e travar 1 antes de qualquer vídeo. Se derivar, corrigir o painel da ficha, guardar e regerar só os planos afetados.
3. **Planos de contato entre personagens colapsam.** Criar uma ficha fundida com os dois na configuração física exata antes do vídeo. Se o texto não consegue, esboçar à mão a posição e subir como referência. Em sequências que mudam, uma ficha por etapa (para lutas: cada troca de golpe).
4. **Nenhum take entrega o plano inteiro.** Gerar vários takes do mesmo prompt e compor os melhores segundos (plano "Frankenstein"). A fonte compôs 17 planos assim. Ver `video-fix-compositing`.
5. **Projeto maior que o contexto.** Trabalhar ato por ato, registrar edições manuais no mapa de planos e pedir resumo de status (aprovado, pendente, regerar). Aqui isso fica no registro de estado do estúdio.

## Regras de fluxo da mesma fonte
- Roteiro completo primeiro. Bloco de estilo no início de todo prompt; mais referências fixam melhor o estilo.
- Planos descritos em linguagem simples, gerados em clipes curtos, com aprovação humana antes de gastar crédito.
- Não passar imagens ilustradas direto como referência de vídeo: extrair paleta e textura e escrever no prompt.
- Editar escolhendo os melhores segundos, não takes inteiros; revisar o corte antes de fechar.
- Quadro inicial e final: a fonte não diz nada; vale testar à parte.

## Borrões em movimento rápido com traço texturizado
Relato de @Goyart_studio (Kling 4.5 Preview): distorção e borrões em golpes rápidos, mesmo em 1080p, num estilo 2D muito texturizado. Hipóteses a testar em 480p: reduzir a textura do traço; dar mais tempo ao golpe; reparar só os quadros ruins (`video-fix-compositing`). Nenhuma foi confirmada.
Um teste relatado por @94vanAI: a IA tende a embelezar traço deformado de sakuga.
