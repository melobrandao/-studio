---
name: character-design-review
description: 'Audita designs de personagens com evidência rastreável. Use para avaliar fichas, conceitos, retratos, folhas de giro, modelos ou variantes de personagens humanos, estilizados e não humanos, antes de recomendar uma versão para aprovação.'
---

# Revisão de design de personagem

Faça uma revisão técnica em modo de leitura. Preserve as escolhas documentadas e identifique, com evidência, os traços que funcionam e merecem ser mantidos. A decisão de aprovação cabe ao diretor.

## Evidência

1. Identifique personagem, versão, etapa e material recebido. Quando houver obra, abra a `ficha.json` da versão em exame, o briefing, a bíblia visual e as referências de versão explicitamente adotadas, conforme a questão. A ficha define o personagem. O briefing e a bíblia dão os critérios da obra. A imagem, o modelo ou o vídeo mostram o resultado. Se as fontes divergem sobre um requisito, cite o conflito e peça confirmação do requisito.
2. Inspecione o material diretamente. Em cada achado, cite o arquivo ou anexo e localize a evidência por vista, região, quadro, timestamp ou campo. Distinga **observado** (visível no material), **documentado** (consta na fonte) e **hipótese** (interpretação a testar). Um requisito da ficha ou do prompt não comprova que o detalhe apareceu na arte. Um traço visível não comprova idade, personalidade, origem ou intenção.
3. Marque cada critério relevante como **atende**, **diverge**, **indeterminado** ou **não se aplica**. Só marque ausência ou lado trocado quando a região e a orientação forem identificáveis. Enquadramento, oclusão, baixa resolução, espelhamento incerto e vista ausente podem deixar o ponto indeterminado. Um conceito textual permite revisar a ficha, um retrato permite revisar o que está enquadrado, e a estabilidade em movimento exige material em movimento. Informe o menor insumo necessário para resolver cada dúvida que impeça a decisão.

## Critérios

- **Identidade e leitura.** Assinaturas, silhueta, hierarquia visual, expressão e distinção dentro do elenco. Avalie adequação à função narrativa com base no briefing e em ações de cena. Teste na escala de destino quando possível e registre a escala inspecionada.
- **Forma e continuidade.** Proporções, pontos de articulação quando aplicáveis, figurino e acessórios entre vistas comparáveis. Julgue a construção pelas regras do próprio design e da bíblia. Anatomia humana só serve de referência quando pertinente. Diferencie estilização documentada, efeito de pose ou perspectiva e inconsistência demonstrável.
- **Cor e acabamento.** Compare paleta, contraste, sombras e materiais com a direção de arte. Para cor exata, use fonte de cor controlada. Luz, reflexos e compressão limitam a comparação em uma imagem renderizada.
- **Produção e referências.** Examine se as assinaturas resistem ao enquadramento e ao movimento disponíveis. Compare semelhanças específicas somente com referências identificadas e inspecionadas. Quando a tarefa principal for conferir arte gerada contra ficha ou planos vizinhos, aplique também a skill `agente-continuidade`.

## Entrega

- Identifique a versão, o escopo e os materiais efetivamente examinados.
- Registre cada achado como **critério · resultado · evidência observada · requisito documentado (quando houver) · ação mínima**. Marque divergências como bloqueantes apenas quando violarem requisito essencial para a etapa. Identifique sugestões estéticas como sugestões.
- Dê um parecer para o escopo examinado: **apto**, **revisar** se houver divergência bloqueante demonstrada, ou **evidência insuficiente** se faltar comprovação de requisito essencial. Se houver divergência bloqueante e lacunas, informe ambas. Ao comparar variantes, justifique a preferência com os mesmos critérios e explicite diferenças de material que impeçam a comparação.

## Prompt curto

> Use $character-design-review. Compare o design com a ficha e a direção da obra disponíveis. Cite a evidência de cada achado e separe observação, requisito e hipótese. Marque como indeterminado o que o material não permite verificar. Entregue o que preservar, as divergências, a correção mínima e o parecer para esta etapa.
