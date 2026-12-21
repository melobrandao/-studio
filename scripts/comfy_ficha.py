"""Gera imagens de personagem no ComfyUI local a partir da ficha.json.

Uso:
  python scripts/comfy_ficha.py <ficha.json> [--modo retrato|giro|expressoes] [--seed N] [--lote 1-4] [--extra "texto en"]

Sem custo de crédito: tudo roda na GPU local. O ComfyUI precisa estar aberto
(scripts/comfy_iniciar.ps1). Cada imagem é salva com versão, semente e prompt
num .json ao lado e registrada por SHA-256 (studio.py asset).
"""
import argparse, json, pathlib, random, sys, time, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import studio  # noqa: E402


def workflow(cfg, modo, positivo, negativo, seed, lote):
    m, a = cfg['modos'][modo], cfg['amostrador']
    return {
        '1': {'class_type': 'CheckpointLoaderSimple', 'inputs': {'ckpt_name': cfg['checkpoint']}},
        '2': {'class_type': 'CLIPTextEncode', 'inputs': {'text': positivo, 'clip': ['1', 1]}},
        '3': {'class_type': 'CLIPTextEncode', 'inputs': {'text': negativo, 'clip': ['1', 1]}},
        '4': {'class_type': 'EmptyLatentImage', 'inputs': {'width': m['largura'], 'height': m['altura'], 'batch_size': lote}},
        '5': {'class_type': 'KSampler', 'inputs': {'model': ['1', 0], 'positive': ['2', 0], 'negative': ['3', 0], 'latent_image': ['4', 0],
              'seed': seed, 'steps': a['passos'], 'cfg': a['cfg'], 'sampler_name': a['sampler'], 'scheduler': a['scheduler'], 'denoise': 1.0}},
        '6': {'class_type': 'VAEDecode', 'inputs': {'samples': ['5', 0], 'vae': ['1', 2]}},
        '7': {'class_type': 'SaveImage', 'inputs': {'images': ['6', 0], 'filename_prefix': 'estudio'}},
    }


def chamar(url, caminho, dados=None):
    req = urllib.request.Request(url + caminho, data=json.dumps(dados).encode() if dados else None,
                                 headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def montar(d, cfg, modo, extra=''):
    p = studio.ficha_prompt(d)
    positivo = ', '.join(x for x in [cfg['modos'][modo]['prefixo'], p['positivo'], extra, cfg['qualidade_pos']] if x)
    negativo = ', '.join(x for x in [p['negativo'], cfg['qualidade_neg']] if x)
    return positivo, negativo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ficha'); ap.add_argument('--modo', default='retrato', choices=['retrato', 'giro', 'expressoes'])
    ap.add_argument('--seed', type=int); ap.add_argument('--lote', type=int, default=1, choices=[1, 2, 3, 4])
    ap.add_argument('--extra', default=''); ap.add_argument('--mostrar', action='store_true', help='só mostra o prompt')
    a = ap.parse_args()
    cfg = studio.config('comfyui.json')
    fpath = pathlib.Path(a.ficha).resolve(); d = json.loads(fpath.read_text(encoding='utf-8'))
    erros = studio.ficha_check(d)
    if erros: sys.exit('ficha inválida: ' + '; '.join(erros))
    positivo, negativo = montar(d, cfg, a.modo, a.extra)
    seed = a.seed if a.seed is not None else random.randint(0, 2**32 - 1)
    if a.mostrar:
        print(json.dumps({'positivo': positivo, 'negativo': negativo, 'seed': seed}, ensure_ascii=False, indent=2)); return
    pid = json.loads(chamar(cfg['url'], '/prompt', {'prompt': workflow(cfg, a.modo, positivo, negativo, seed, a.lote)}))['prompt_id']
    inicio = time.time()
    while True:
        hist = json.loads(chamar(cfg['url'], f'/history/{pid}'))
        if pid in hist: break
        if time.time() - inicio > 900: sys.exit('tempo esgotado esperando o ComfyUI')
        time.sleep(2)
    saida = fpath.parent / a.modo; saida.mkdir(exist_ok=True)
    v = 1 + max([int(p.stem.split('-v')[1].split('-')[0]) for p in saida.glob(f'{a.modo}-v*.png')] or [0])
    imagens = hist[pid]['outputs']['7']['images']
    salvos = []
    for i, img in enumerate(imagens):
        q = urllib.parse.urlencode({'filename': img['filename'], 'subfolder': img['subfolder'], 'type': img['type']})
        nome = saida / f"{a.modo}-v{v:02d}-{i + 1}.png"
        nome.write_bytes(chamar(cfg['url'], f'/view?{q}'))
        salvos.append({'arquivo': nome.name, 'sha256': studio.asset(nome)['sha256']})
    meta = {'ficha': d['id'], 'versao_ficha': d['versao'], 'modo': a.modo, 'seed': seed, 'lote': a.lote,
            'checkpoint': cfg['checkpoint'], 'amostrador': cfg['amostrador'], 'positivo': positivo, 'negativo': negativo,
            'segundos': round(time.time() - inicio, 1), 'status': 'proposta', 'origem': 'ComfyUI local, sem crédito', 'imagens': salvos}
    (saida / f'{a.modo}-v{v:02d}.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(meta, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
