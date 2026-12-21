---
name: video-fix-compositing
description: 'Corrige defeitos locais em vídeo gerado por IA na pós, sem regenerar e sem zoom: remover ou mover um objeto (ex.: bola colada na coxa), preencher o fundo, estender o final, fade, upscale. Usar quando o diretor apontar um defeito num trecho curto de um take bom.'
---
# video-fix-compositing

Ordem de preferência: 1) cortar/reordenar, 2) corrigir no quadro (esta skill), 3) punch-in (crop), 4) regenerar clipe curto.

## Receita "mover objeto" (usada na bola do Player, 2026-12-20)
1. Extrair os quadros do trecho com `ffmpeg -vf select='between(n,A,B)' -vsync 0 -start_number A fr/%04d.png`.
2. Localizar o objeto (HoughCircles + matchTemplate contra um sprite recortado de um quadro bom). Se o objeto está quase parado, usar centro fixo.
3. Remover: preencher a região mascarada com o fundo. Para fundo de listras horizontais (mar, areia), repetir para a direita o pixel vizinho à esquerda em cada linha funciona melhor que `cv2.inpaint` (que borra e puxa a cor do corpo). Redesenhar a borda do corpo/roupa com polígono, cor amostrada e contorno escuro de 1 px.
4. Colocar: colar o sprite (máscara circular suavizada) na nova posição e uma sombra elíptica suave (cor da areia escurecida, alfa 0,45).
5. Reencodar: `concat` de [original antes] + [quadros novos via image2 -framerate 24] + [original depois], áudio do original. Verificar quadros antes/depois ampliados.
Script de referência: `scripts/pos/mover_bola_para_o_pe.py`.

## Outros acabamentos
- Final: `tpad=stop_mode=clone` + `fade=t=out:color=<cor>`; áudio `apad` + `afade`.
- Upscale sem IA: `scale=1920:1080:flags=lanczos,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.7:5:5:0.0`.

## Limites
Objetos em movimento, oclusões complexas, rostos: precisam de segmentação/inpainting por vídeo em GPU (SAM2, ProPainter, Real-ESRGAN) ou regeneração. Verificar sempre o resultado em zoom antes de entregar. Nada é enviado sem autorização.
