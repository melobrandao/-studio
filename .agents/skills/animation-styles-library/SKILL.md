---
name: animation-styles-library
description: Biblioteca de estilos de animação como blocos de estilo reutilizáveis (anime anos 90, 2D pintado com cel, cartoon plano, woodcut, claymation, stop-motion, feltro, rubber hose, 3D estilizado, giz de cera e outros), com regras de trava de estilo, movimento próprio de cada estilo e testes. Usar quando o diretor pedir um estilo novo ou quando a geração derivar para fotorrealismo.
---
# animation-styles-library

Fontes públicas (flick.art, invideo FAQ, Magnific/Seedance 2.5; a página do X do joshesye não abriu). São guias de plataformas, não verdade absoluta: testar cada bloco em 480p e registrar em `docs/conhecimento/licoes-geracao.md`. Os blocos abaixo são paráfrases curtas para adaptar, não prompts copiados.

## Regras de trava de estilo
1. Escrever o visual uma vez (traço, textura, paleta) e colar o MESMO bloco no início de todo prompt. Descrever como é, não só o nome ("cartoon" sozinho dá o visual brilhante genérico de IA).
2. Incluir proibição: "must look like hand-drawn 2D animation, not live action, not photorealistic, not 3D render".
3. Testar o estilo em imagens primeiro e só animar as que agradam.
4. Regras de movimento ficam no bloco de estilo (smear em ação rápida, quadros segurados no impacto), não repetidas em cada plano.
5. Negativos sozinhos não seguram a estética; contar com várias gerações e descartar muito (uma produção relatada manteve cerca de 25% dos clipes).
6. Cada modelo tem sua cadência: a fonte diz que o Seedance 2.0 mantém a estética de 2 a 3 quadros; o Kling 4.5 precisa de teste nosso.

## Estilos (bloco de estilo + movimento)
- **Anime anos 90 (cel):** sombreamento plano, contorno de tinta duro, grão de filme e maciez de VHS, paleta rosa e azul-esverdeado apagada. Movimento: poses seguradas, antecipação marcada.
- **2D pintado com personagem em cel:** fundos de guache e aquarela, personagem em cel, traço firme com variação de pincel, luz natural quente. Movimento: animado "on twos" com oscilação de linha (line boil), sem suavidade de CGI. É o mais próximo do nosso anime.
- **Cartoon pastel plano:** cor matte, sem brilho, contorno só onde as formas se encontram.
- **Livro ilustrado pintado à mão:** textura de guache, pincel seco, perspectiva plana de arte popular, rostos simples que seguram no movimento, paleta terrosa por local.
- **Woodcut de duas cores:** linhas de relevo, sombra por densidade de linha, paleta estrita de duas cores, câmera travada.
- **Miniatura/diorama (tilt-shift):** desfoque forte acima e abaixo, profundidade rasa.
- **Boneco de madeira pintado:** veio da madeira e tinta visíveis; repetir "mesmo boneco" com mesmas cores.
- **Cubismo (nanquim):** proporções alongadas, tons terrosos, luz âmbar. Movimento: da quietude à performance explosiva, câmera orbitando.
- **Fantoches e stop-motion:** marcas de dedo, texturas pintadas, rostos levemente assimétricos. Movimento: tremor de quadro, pausas longas e desajeitadas.
- **Brinquedos articulados:** juntas de plástico, cenários em miniatura. Movimento: close de tensão, tracking, plano reverso que revela a escala.
- **Feltro:** fibras de lã, costuras, bordados. Movimento: cadência de stop-motion, macro de textura.
- **Claymation:** barro com impressões digitais. Movimento: squash e stretch exagerados, efeitos quadro a quadro.
- **Rubber hose anos 30:** contorno de tinta, monocromático, grão, cintilação e riscos. Movimento: elástico e exagerado, multiplano lento.
- **3D estilizado:** personagens arredondados, acabamento tátil. Movimento: atuação facial, whip-pan cômico, squash sutil, slow motion de efeito.
- **2D pintado cinematográfico:** correção teal e laranja, luz cinematográfica. Movimento: ação coreografada, tracking de mão, ângulo baixo.
- **Giz de cera:** traço de giz, grão de papel, line boil forte. Movimento: tracking contínuo em que o ambiente se transforma sem corte.

## Vocabulário de animação tradicional (do guia invideo)
- Segurar quadros: "animate on twos, each drawing holds two frames, no in-betweening".
- Line boil: "outlines wobble slightly between frames like hand-inked cels, background stable".
- Impact frame: "hold one high-contrast frame at the moment of contact, then return to normal rhythm". Não confirmado que Kling ou Seedance entregam; testar curto antes.
- Efeitos: descrever mudança quadro a quadro ("os arcos mudam de forma a cada quadro, como cel desenhado à mão").
- Smear: movimento rápido deixa borrão desenhado, descrito no bloco de estilo.

## Como o estúdio usa
Cada projeto novo tem um arquivo `direcao/estilo.md` com o bloco travado, a lista de proibições e as regras de movimento. O `kling-prompt-director` cola esse bloco no início de todo prompt. Combinar com `ai-animation-failure-fixes` (deriva para fotorrealismo) e `fight-scene-director`.
