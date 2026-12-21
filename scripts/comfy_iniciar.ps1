# Abre o ComfyUI local (tools\ComfyUI_windows_portable, a partir da raiz do estúdio) só em 127.0.0.1:8188.
# Interface no navegador: http://127.0.0.1:8188
$raiz = Join-Path $PSScriptRoot '..\tools\ComfyUI_windows_portable'
$py = Join-Path $raiz 'python_embeded\python.exe'
if (-not (Test-Path $py)) { Write-Error "ComfyUI não encontrado em $raiz"; exit 1 }
Set-Location $raiz
& $py -s ComfyUI\main.py --windows-standalone-build --listen 127.0.0.1 --port 8188
