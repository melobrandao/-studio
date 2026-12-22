---
name: fight-choreography-reactive
description: 'Coreografia de luta 2D com impacto no Kling 4.5: os dois lutadores se movem ao mesmo tempo, rajada em três partes, golpe em quatro batidas, repetição de um movimento com resultados diferentes, planejamento de 45 s em 18 planos, conexão entre locais, câmera que cai meio tempo atrás, checagem de cortes, som por tipo de golpe e correção de falhas. Usar ao coreografar qualquer luta.'
---
# fight-choreography-reactive

Origem: guia público de Diko (@Diko1021), "Kling 4.5 Preview: stage 2D fights", lido no navegador em 2026-12-21 (seções 04 a 06 e o sumário). Aqui só ficam as técnicas, em palavras nossas. O guia também ensina a trocar nomes de personagens por descrições para escapar da revisão de direitos autorais. Isso NÃO foi adotado: a política do estúdio é `agente-direitos`/`rights-licensing` (personagens de terceiros só em teste interno; para publicar, personagens originais). O guia aponta um repositório "Diko AI Film Director" com skills de roteiro, personagem, storyboard e prompt, que não foi lido nem instalado.

## 1. Os dois lutadores se movem ao mesmo tempo
Erro comum: "A ataca, B espera, B contra-ataca" vira jogo por turnos. Regra: para cada golpe escrito, escreva também o que o outro faz enquanto o golpe vem (esquiva, bloqueio, desvio, contra-golpe). Encadeie por reação: rajada, esquiva, bloqueio, contra-golpe sobre o bloqueio, dois bloqueios, chute giratório; cada ação responde à anterior. Coloque no topo do prompt uma linha de prioridade: "os dois lutadores se movem ao mesmo tempo", mais o estilo de cada um (um especialista em combinações curtas e mudanças bruscas de direção; o outro imita o oponente, desvia recuando e corta o golpe seguinte). Contra-golpes podem errar ou ser bloqueados.

## 2. Rajada de socos que parece rápida
Divida a combinação em três partes: (a) primeiro soco completo, para ver de onde vem; (b) meio da rajada acelera: rastros de punho sobrepostos, pós-imagens, linhas de velocidade e uma sequência rápida de estalos; (c) último soco volta a nitidez e acerta de forma legível. Rotação de ombros e costas, trabalho de pés, mudanças de direção. Rastros curtos; nunca deixar clarão cobrir o ponto de contato. Dar a cada lutador uma cor de rastro, para que se saiba quem bateu e para onde.

## 3. Peso do golpe (quatro batidas)
Contato, o corpo cede, a força atravessa o corpo, o ambiente reage. Em vez de "o soco o manda voar": em um quadro definido o punho afunda no abdômen, sem clarão branco nos quadros seguintes, o tronco dobra enquanto os ombros continuam avançando, os pés arrastam, o som é um baque grave. Roupa, cabelo e acessórios continuam na direção original; depois quebra um pilar próximo e, por último, reagem os prédios distantes. Perto de errar: uma fresta de ar entre punho e alvo levanta a barra da roupa. Bloqueio: o golpe empurra os antebraços contra o corpo e faz o defensor recuar. O quadro numerado é só intenção; o Kling não acerta o quadro exato.
Pergunta de teste: quando o punho para, o que ainda está se mexendo?

## 4. Fazer um movimento voltar três vezes
Um mesmo golpe aparece três vezes com resultado diferente: na primeira funciona; na segunda o oponente vê o ombro baixar e se esquiva (e a câmera dá o ponto de vista dele); na terceira até a câmera cai no truque: segue o chute com um whip-pan e só encontra gotas d'água, enquanto o pé do lutador ainda está plantado. O som repetido (dois estalos) vira pista. Manter o intervalo entre os sons idêntico nos três planos.

## 5. Planejar 45 s em 18 planos
- Manter os 5 primeiros segundos: salvar o último quadro e usá-lo como primeiro do próximo clipe, retomando em pleno ar; ou regerar os 45 s com a mesma imagem inicial.
- Mapa de locais (ex.: 8) e a transição física: o golpe que erra o alvo quebra a viga atrás dele e o chão desmorona. Se não há mais corredor, não precisa de saída.
- Plano contínuo: planejar o percurso da câmera (por onde passa, o que atravessa, onde termina). "Corta para ângulo baixo" não vale num take único: a câmera precisa descer junto com o chão que cai e depois inclinar para cima.
- Câmera que espera meio tempo: o golpe acerta, a câmera só corre depois, e as duas marcas de sapato no chão mostram a distância.
- Checagem de cada corte (ler a última frase do plano com a primeira do próximo): alguém mudou de posição de repente? A ação continua? Alguém inverteu a direção? O dano anterior ainda aparece? Sabemos onde os dois estão no instante do corte?

## 6. Som
- Fim do prompt: "Audio: sem música de fundo; só som ambiente imersivo e efeitos". Procurar no prompt inteiro frases que contradigam ("tambores crescem").
- Tipo de golpe, tipo de som: sopro de ar para erro, farfalhar para raspão, estalo seco e curto para bloqueio, baque grave só para golpe limpo. Cortar todo o som na colisão final; liberar o rugido grave só quando a cidade se parte. Corte de imagem e som juntos.
- Se a música não sai, silenciar a faixa original e adicionar os efeitos na pós (FFmpeg).
- Imagem seguindo música é possível, mas apague "sem música".

## 7. Correção de falhas
- Folha de referência aparece na tela: aparando se é só no início; se persistir, montar primeiro uma imagem única da cena inteira e usá-la como quadro inicial.
- Kling confunde os lutadores: achar o primeiro momento confuso, voltar uma frase; trocar "ele" pelo nome do lutador (ou rótulo) que faz a ação.
- Tela clara demais, não vemos quem acertou: tirar os efeitos de luz nesses segundos e abrir a câmera de lado, corpo inteiro; depois reintroduzir os rastros sem cobrir o contato.
- Texto ou número errado (ex.: número do telefone): gerar o gráfico à parte e compor na pós (`video-fix-compositing`).
- O corte saiu meio segundo atrasado: se a ação está certa, cortar na edição; se faltou tempo, tirar dois golpes da combinação anterior.
- O 480p bonito pode mudar no 1080p: revisar de novo (objetos que voam, mãos que seguram).

## Como o estúdio usa
Combinar com `fight-prompt-craft` (estrutura do prompt mestre), `fight-scene-director` (fluxo), `combat-biomechanics`, `core-sound-design` e `video-review-qa`. Testes de luta só em rascunho 480p gratuito até haver autorização de crédito.
