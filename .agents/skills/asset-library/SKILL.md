---
name: asset-library
description: 'Biblioteca de assets do estúdio: catalogar SHA-256, origem, licença, obra, versão e caminho; organizar fichas, folhas de giro, cenários e referências por obra; reutilizar só quando identidade e direitos permitirem. Usar ao salvar, aprovar, reutilizar ou procurar imagem, áudio ou vídeo.'
---
# asset-library

Objetivo: nunca perder, sobrescrever ou reutilizar errado um asset aprovado, e não gastar crédito refazendo o que já existe.

## Estrutura por obra

- `projects/<obra>/personagens/<id>/`: `ficha.json` (fonte única), `ficha.md` (gerada), `giro/` (folha de giro), `expressoes/`.
- `projects/<obra>/cenarios/<lugar>/`: ficha do cenário, plantas, vistas aprovadas.
- `projects/<obra>/referencias/`: material de terceiros só para uso interno. Nunca publicar e nunca usar como entrada de gerador sem conferir direitos.
- Nome de arquivo com versão (`giro-v02.png`); nunca sobrescrever uma versão.

## Registro

1. Ao salvar ou aprovar um asset, rodar `python studio.py asset <caminho>` para registrar o SHA-256 no banco local e detectar duplicatas.
2. Anotar ao lado (no README da pasta ou na ficha) a origem (desenho local, gerador e id da tarefa, terceiro), a licença ou condição de uso, a obra, a versão e o status (proposta, aprovada, descartada).
3. Assets de gerador externo: guardar o original intocado e trabalhar em cópia.

## Reutilização

- Antes de gerar, procurar na biblioteca da obra.
- Reutilizar entre obras só se o asset não carregar a identidade de outra obra e os direitos permitirem.
- Material de referência de terceiros nunca vira asset da obra.

## Limpeza

Só no encerramento do projeto, conforme AGENTS.md, conferindo SHA-256 antes e depois. Na dúvida, preservar.
