---
name: core-character-design
description: 'Método de design de personagem do estúdio: ficha JSON como fonte única, assinaturas que nunca mudam, teste de silhueta no celular, folha de giro, expressões, checklist anti-cópia e prompt montado por script. Usar ao criar, revisar ou aprovar personagem, ao montar prompt com personagem fixo ou quando o design variar entre planos.'
---
# core-character-design

Objetivo: o personagem ser o mesmo em todo plano, em qualquer gerador, operado pelo Codex ou pelo Claude. A ficha JSON é a fonte única; nada de descrever o personagem de cabeça no prompt.

## Fonte única

- `projects/<obra>/personagens/<id>/ficha.json`: dados que a máquina lê. Campos obrigatórios: id, nome, obra, versao, status (proposta|aprovada), papel, identidade, paleta (hex), sombra_tons, silhueta, assinaturas (pt + en + sempre_visivel), figurino (pt + en), prompt (base_en + negativo_en). Recomendados: expressoes, manias, intimo, voz, relacoes, referencias.
- `ficha.md` é gerada: `python studio.py ficha <ficha.json> --md`. Nunca editar o md à mão.
- O trecho de prompt sai do mesmo comando (sem `--md`). Copiar o trecho como veio; não reescrever com sinônimos.
- Mudou o design? Subir `versao`, voltar `status` para proposta e registrar no diário. Uma ficha aprovada só muda com autorização do diretor.

## Método (nesta ordem)

1. **Função antes da forma.** O que o personagem faz na história e qual traço cada interação revela. Personalidade mostrada pelo jeito de agir no mundo, não por explicação.
2. **Assinaturas.** De 3 a 5 objetos ou traços que nunca mudam e que identificam de longe (ex.: lápis atrás da orelha). Marcar quais aparecem em todo plano (`sempre_visivel`).
3. **Silhueta.** Preencher de preto e reduzir para a altura de tela de celular (cerca de 300 px). Tem que ser reconhecível e diferente dos outros personagens da obra lado a lado.
4. **Paleta.** Hex por parte, alinhada à bíblia visual da obra. Quantidade de tons de sombra igual à da bíblia. Conferir se a modelagem de luz não esconde a expressão nem deixa todos com o mesmo acabamento.
5. **Folha de giro.** 5 vistas (frente, 3/4, perfil, 3/4 de costas, costas) com a mesma pose base, mesma escala e linha de chão. Gerar localmente e sem crédito: abrir `scripts/comfy_iniciar.ps1` e rodar `python scripts/comfy_ficha.py <ficha.json> --modo retrato|giro|expressoes [--seed N] [--lote 1-4]` (use `--mostrar` para só ver o prompt). Salva com versão, semente e SHA-256 em `<personagem>/<modo>/`. Modelo e parâmetros em `config/comfyui.json`. Detalhes pequenos (lápis, lado do relógio) podem exigir pose guiada ou retoque no Krita. Crédito externo só com autorização.
6. **Expressões.** 6 por protagonista, tiradas das cenas reais do roteiro, não genéricas.
7. **Escala.** Altura relativa a outro personagem da obra (há povos de tamanhos diferentes).
8. **Checklist anti-cópia** (abaixo). Registrar em `referencias` o que foi tomado de cada referência e o que foi afastado.
9. **Aprovação.** Mostrar ao diretor a ficha.md e as imagens; só então `status: aprovada`. Folhas aprovadas vão para a biblioteca (skill asset-library) e viram referência de personagem no gerador (ex.: Element Reference do Kling).

## Checklist anti-cópia

- Referência serve para clima e arquétipo. Não copiar penteado, rosto, roupa, logotipo, símbolo ou paleta exata de personagem existente.
- Pelo menos três diferenças claras de silhueta, cabelo, roupa ou acessório em relação a cada referência visual direta.
- Paródias evocam sem copiar: nome, logo, fonte e desenho próprios.
- Sem marcas visíveis em objetos (relógio, fone, console, placas).

Para a revisão técnica de um design antes de recomendar uma versão, aplique [character-design-review](../character-design-review/SKILL.md).

## Critérios de aceite

- `studio.py ficha` retorna `valida: true`.
- Silhueta reconhecível no tamanho de celular, em movimento e parada.
- Todas as assinaturas `sempre_visivel` presentes na folha de giro.
- Expressão legível com o número de tons de sombra da bíblia.
- Checklist anti-cópia preenchido.

## Riscos conhecidos

- Gerador trocando cor de roupa ou de cabelo entre planos: repetir hex e assinaturas exatamente como na ficha.
- Objeto de cena sumindo ou mudando de mão: registrar lado (esquerdo/direito) na assinatura.
- Proporções exageradas ou fanservice vindos da referência: listar no `negativo_en`.

Não gerar, enviar nem gastar crédito sem autorização específica do diretor.
