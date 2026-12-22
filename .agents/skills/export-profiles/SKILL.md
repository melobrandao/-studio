---
name: export-profiles
description: 'Perfis de exportação para postar sem a plataforma derrubar a mídia: MP4 seguro para X, Stories 9:16 e master 1080p, com verificação antes e depois da conversão. Usar ao preparar um vídeo para publicar (só com autorização do diretor).'
---
# export-profiles

Ideia vinda de um guia público de "skill de vídeo seguro para X": pegar um arquivo bagunçado e produzir um MP4 padrão com checagens antes e depois. Os valores abaixo são padrões conservadores, conferir a regra atual de cada plataforma.

## Perfis (FFmpeg, local e gratuito)
- **master:** 1080p, H.264 crf 17, áudio AAC.
- **x-seguro:** `ffmpeg -i in.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 20 -movflags +faststart -c:a aac -b:a 128k -r 30 out.mp4` (quadros em 4:2:0, moov no início, quadros por segundo padrão).
- **stories 9:16:** fundo borrado e legendas na zona segura (já feito no curta).

## Verificação
Antes: `ffprobe` (codec, pix_fmt, duração, áudio). Depois: repetir e conferir se abre, duração igual e áudio presente. No post, confiar só no estado real do compositor (prévia visível, upload completo, botão ativo, post publicado mostrando o vídeo).

## Regra
Publicar exige autorização do diretor e checagem de direitos (personagens de franquia e pessoas reais são de terceiros).
