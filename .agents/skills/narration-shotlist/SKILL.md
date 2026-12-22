---
name: narration-shotlist
description: 'Fluxo de narração para vídeo curto com IA: dividir o roteiro em batidas, uma linha por batida com fala e plano, gravar a locução primeiro, medir o tempo pelo áudio, travar o personagem, usar quadro inicial e final nas batidas ligadas e montar com a voz como espinha. Usar em qualquer vídeo narrado ou com pouca fala.'
---
# narration-shotlist

Fonte: artigo público do dev.to (Ondarlin) sobre lista de planos para roteiro narrado. Não confirmado como sendo o post do vibeshotclub enviado pelo diretor (o X não abre); trocar por aquele conteúdo se for colado.

## Fluxo
1. **Batidas, não frases:** geradores dão clipes de 5 a 15 s; um curta de 60 s tem de 6 a 10 batidas. Uma frase pode virar duas batidas, e três frases uma.
2. **Uma linha por batida:** `Batida 3 (≈6s) | fala: "..." | plano: aberto, menina com lanterna numa estrada de terra, névoa do amanhecer`
3. **Escrever planos, não história:** `[sujeito + aparência], [uma ação], [cenário], [hora/luz], [movimento de câmera], [estilo]`. Uma ação por clipe; duas ações, dois clipes.
4. **Locução primeiro:** gravar (ou sintetizar) a voz antes de gerar. Medir cada batida pelo áudio, não pelo número de palavras; arredondar para cima ao tamanho de clipe disponível (5, 10, 15 s), pois cortar é mais fácil que esticar.
5. **Travar o personagem** (do mais barato ao melhor): descrição fixa colada em todo prompt; imagem para vídeo a partir de um quadro de referência; LoRA treinado, se a ferramenta tiver.
6. **Quadro inicial e final nas batidas ligadas:** escolher um quadro de início e um de fim e deixar o modelo preencher o movimento; a fonte diz que corta mais suave que dois clipes soltos.
7. **Gerar barato e escolher:** cada batida algumas vezes no menor tamanho; planilha com batida, prompt, referência e mantido/rejeitado. Ao falhar, mudar uma coisa por vez (ação, câmera ou estilo).
8. **Montar com a voz como espinha:** voz primeiro, clipes por cima, cortar nas fronteiras de frase. Se um clipe termina um segundo antes, zoom ou pan lento na edição.

## No nosso estúdio
- Contrato de crédito: rascunho 480p e aprovação antes de gastar (AGENTS.md). O rascunho gratuito só sai em 480p.
- Planos mudos: a "fala" da batida vira legenda ou som de personagem.
- Voz sem nome real; legendas em português na pós.
- Checklist: 6 a 10 batidas por minuto; uma ação por batida; locução antes; personagem travado; quadro inicial/final nas ligações; rascunhos antes dos finais.
