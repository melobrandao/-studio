---
name: fight-prompt-craft
description: Técnicas de prompt de luta longa para Kling (45 s em blocos de tempo, trava de identidade por roupa e calçado, transformação no meio, lado anatômico, take de reposição por quadros e rodapé de proibições). Usar ao escrever ou reparar o prompt de uma luta, junto com fight-scene-director e combat-biomechanics.
---
# fight-prompt-craft

Origem: análise do "Prompt Vault" público de Kenn Ronin (@kenn_ronin), aberto no navegador em 2026-12-21: luta de 45 s do mangá God of High School, com 12 prompts para Kling 4.5, Midjourney e Higgsfield. Aqui só ficam as TÉCNICAS, reescritas. Não copiamos os prompts dele e não compramos o pacote pago. Resultados do autor são autodeclarados; testar em 480p antes de confiar. Direitos: personagens de mangá são de terceiros (só teste interno).

## Fluxo em 4 camadas
1. **Fichas de personagem (imagem):** uma ficha por versão do lutador (antes e depois da transformação) e uma para o oponente: frente, perfil, costas e três quartos, fundo marfim neutro, sem texto, proporções consistentes. Origem dos painéis anotada ("fonte: painéis X, Y").
2. **Quadro inicial (imagem):** dois lutadores no mesmo quadro, 16:9, altura de cintura, com a posição exata das mãos e dos pés; "uma cena só, nunca folha de personagem"; sem efeitos ainda; deixar espaço negativo.
3. **Prompt mestre de vídeo (45 s):** cabeçalho com duração, número de lutadores e "sem diálogo"; frase de estilo e geografia atrelada ao quadro inicial; bloco de identidade de cada lutador; depois uma linha por intervalo de tempo.
4. **Reposições (pickups) por trecho:** quando um trecho falha, gerar só aquele pedaço (3 a 4 s) e trocar por quadros, mantendo o resto.

## Estrutura do prompt mestre
- **Cabeçalho:** `45 SECONDS • TWO FIGHTERS • NO DIALOGUE`.
- **Trava de identidade por roupa e calçado**, não por rosto: quando os dois lutadores se parecem, diga "rastreie-os pela roupa e pelos sapatos" e liste cada peça (cor do cabelo, máscara, camisa, calça, sapato). Fixe o lado da tela de cada um.
- **"Only two solid bodies ever"** (só dois corpos sólidos): evita clones e duplicatas permanentes.
- **Transformação no meio:** dizer em que segundo ocorre ("A vira B aos 14 s"), o que continua igual (calça, sapatos, máscara) e dar uma ponte visual (da câmera subindo dos sapatos ao rosto; match cut do cabelo e do olho).
- **Blocos de tempo `00–04 | ...`:** cada bloco tem uma ação principal, um movimento de câmera e um ponto de impacto. Colar 4 a 7 segundos por bloco. Cada bloco termina com uma imagem forte (poeira, olhar, objeto no chão).
- **Rodapé de proibições curto:** sem fala, sem texto, sem painéis divididos, sem público, sem flashbacks, sem duplicatas permanentes, sem troca de roupa; tremor de câmera só nos impactos.

## Técnicas de luta que valem copiar (descritas em palavras nossas)
- **Mão de impacto com pausa:** segurar dois quadros no rosto comprimido, suor suspenso, e então estalar a cabeça de lado; o som corta seco.
- **Tempo esticado em três exposições:** um mesmo corpo mostrado em três poses translúcidas (cores diferentes por pose); só a pose da frente é sólida; cada eco some no contato. O defensor intercepta os três golpes sempre com a mesma parte do corpo, o que dá a leitura "ele parou tudo com o mesmo pé".
- **Contato legível:** um anel de ar branco por contato, e um estalo de som distinto por golpe; três contatos distintos, não um borrão.
- **Câmera ligada à ação:** lateral na altura da cintura para trocas; perfil fechado no golpe final; plano geral lateral contínuo (corpo inteiro) no combo; câmera subjetiva (POV) quando o personagem perde o equilíbrio (horizonte inclina, penhascos se curvam); gancho do olhar entre os dois (match cut).
- **Termina antes do contato:** corte para preto um instante antes do choque final, sem vencedor.
- **Rimas visuais:** o mesmo gesto de pé/olho retorna no final; a última imagem ecoa uma anterior.

## Lado anatômico e física (para reposições)
- Escrever esquerda e direita como do CORPO DO ATOR, não da tela, e avisar: "direções pertencem aos atores".
- Descrever a cadeia do giro: ombros, depois quadris, depois a perna dobrada abrindo tarde; que pé suporta o peso em cada golpe; o pé que pousa precisa estar sob o centro de massa. Proibir: torcer sobre sola fixa, flutuar, giros extras.
- Imobilidade de quem defende: um joelho, uma palma, uma bota ancorada; só o antebraço mexe, como mola; o joelho levantado permanece entre contatos.
- Cravar o tempo de cada contato em segundos ou quadros ("aos 0,21 s", "quadros locais 5, 16 e 27"). Kling segue os tempos escritos.
- Pedir bloqueio visual do que é rápido: desfoque só nas duas trocas; sem quarto golpe nem corte extra.

## Take de reposição (pickup) por quadros
- Indicar o intervalo de quadros a substituir, a taxa (24 fps), a duração a gerar (gerar mais curto e aparar) e o ponto de retorno ("casar com o quadro seguinte no olho").
- Dar nomes aos materiais de referência: cada imagem tem um papel (entrada, só cores, só roupa e iluminação). Diagramas de coreografia servem para orientar, nunca como quadro inicial; se a ferramenta só aceita imagens, use arte final dos personagens com o texto.
- O áudio original permanece; a reposição é trocada na edição.

## Aplicação no estúdio
- Combina com `combat-biomechanics` (movimento), `genres-action-combat` (gênero), `fight-scene-director` (fluxo), `video-fix-compositing` (remendo) e `video-review-qa`.
- Projeto de luta: gerar só quando houver autorização de crédito. Rascunho 480p gratuito primeiro.
