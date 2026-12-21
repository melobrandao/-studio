---
name: reference-video-analyst
description: Analisa um vídeo de referência (anime IA, comunidade Higgsfield, vitrine de plataforma) e extrai estrutura, técnicas de câmera, paleta e ritmo em uma ficha reutilizável. Usar quando o diretor anexar um vídeo "para aprender" ou quiser "fazer algo nesse nível".
---
# reference-video-analyst

Objetivo: transformar um vídeo em conhecimento do estúdio, sem copiar personagens ou marcas.

## Passos
1. `ffprobe`: duração, resolução, fps, áudio.
2. Contact sheets: 1 quadro a cada 2 s (68 s = 2 folhas 3x6). Plano denso (4 fps) nos trechos de ação.
3. Ficha por fase (tempo, plano, lente/ângulo, movimento, paleta, ação, som/fala, técnica de animação).
4. Extrair padrões: arco emocional, pontuação por paleta, contraste de escala, impact frames, câmera subjetiva, ritmo de cortes.
5. Reescrever como técnica neutra (sem nomes de personagens protegidos, artistas ou marcas) e acrescentar em `docs/conhecimento/referencias-e-padroes.md`.
6. Registrar em `docs/conhecimento/diario.md`. Dizer ao diretor o que foi aprendido e como aplicar.

## Limites
Não reproduzir personagens protegidos nem prompts que os nomeiem para publicação. Marca d'água da plataforma não faz parte do estilo. Áudio: sem transcrição, não afirmar falas.
