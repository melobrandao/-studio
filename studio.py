import argparse, json, pathlib, shutil, importlib.util, sqlite3, hashlib, sys, subprocess
ROOT=pathlib.Path(__file__).resolve().parent

def config(name): return json.loads((ROOT/'config'/name).read_text(encoding='utf-8'))
def route(kind):
    return {'mechanical':'local','simple':'economy','review':'standard','creative':'advanced'}.get(kind,'manual-review')
def paid_guard(cost):
    # No provider dispatch exists in this bootstrap. Fail closed.
    return False

def db():
    p=ROOT/'database'; p.mkdir(exist_ok=True)
    c=sqlite3.connect(p/'studio.sqlite3'); c.execute('CREATE TABLE IF NOT EXISTS assets (sha TEXT PRIMARY KEY, path TEXT NOT NULL)'); return c

def asset(path):
    p=pathlib.Path(path).resolve(); h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    with db() as c:
        old=c.execute('SELECT path FROM assets WHERE sha=?',(h.hexdigest(),)).fetchone()
        if not old: c.execute('INSERT INTO assets VALUES (?,?)',(h.hexdigest(),str(p)))
    return {'sha256':h.hexdigest(),'existing':old[0] if old else None,'path':str(p)}
FICHA_KEYS=['id','nome','obra','versao','status','papel','identidade','paleta','sombra_tons','silhueta','assinaturas','figurino','prompt']
def ficha_check(d):
    import re
    erros=[f'falta {k}' for k in FICHA_KEYS if k not in d]
    if d.get('status') not in ('proposta','aprovada'): erros.append('status deve ser proposta ou aprovada')
    if not isinstance(d.get('sombra_tons'),int) or not 1<=d.get('sombra_tons',0)<=3: erros.append('sombra_tons deve ser inteiro de 1 a 3')
    for c in d.get('paleta',[]):
        if not re.fullmatch(r'#[0-9A-Fa-f]{6}',str(c.get('hex',''))): erros.append(f"hex inválido em {c.get('parte')}")
    for a in d.get('assinaturas',[]):
        if not a.get('pt') or not a.get('en'): erros.append('assinatura sem pt ou en')
    if not d.get('prompt',{}).get('base_en'): erros.append('falta prompt.base_en')
    return erros
def ficha_prompt(d):
    """Trecho de prompt sempre com as mesmas palavras, montado da ficha."""
    partes=[d['prompt']['base_en'],d['figurino']['en']]+[a['en'] for a in d['assinaturas'] if a.get('sempre_visivel',True)]
    itens=[]
    for parte in partes:
        for x in parte.split(','):
            x=x.strip().rstrip('.')
            if x and x not in itens: itens.append(x)
    return {'id':d['id'],'status':d['status'],'positivo':', '.join(itens),
            'negativo':', '.join(d['prompt'].get('negativo_en',[])),'aviso':None if d['status']=='aprovada' else 'ficha ainda não aprovada pelo diretor'}
def ficha_md(d):
    L=[f"# {d['nome']} | ficha v{d['versao']} ({d['status']})",'',f"Gerada de ficha.json por `studio.py ficha --md`. Edite o JSON, não este arquivo.",'',f"**Papel:** {d['papel']}",'','## Identidade','']
    L+= [f"- **{k}:** {v}" for k,v in d['identidade'].items()]
    L+=['',f"## Silhueta",'',d['silhueta'],'','## Figurino','',d['figurino']['pt'],'','## Assinaturas (nunca mudam)','']
    L+=[f"{i}. {a['pt']}" for i,a in enumerate(d['assinaturas'],1)]
    L+=['',f"## Paleta ({d['sombra_tons']} tons de sombra)",'','| Parte | Hex |','|---|---|']+[f"| {c['parte']} | `{c['hex']}` |" for c in d['paleta']]
    for chave,titulo in [('expressoes','Expressões'),('manias','Manias e gestos'),('intimo','Detalhe íntimo'),('voz','Voz'),('relacoes','Relações'),('referencias','Referências (só clima e arquétipo)')]:
        v=d.get(chave)
        if not v: continue
        L+=['',f'## {titulo}','']+([f'- {x}' for x in v] if isinstance(v,list) else [v])
    p=ficha_prompt(d); L+=['','## Prompt montado','','Positivo:','',f"> {p['positivo']}",'','Negativo:','',f"> {p['negativo']}",'']
    return '\n'.join(L)
def ficha(path,md=False):
    p=pathlib.Path(path); d=json.loads(p.read_text(encoding='utf-8')); erros=ficha_check(d)
    if erros: return {'valida':False,'erros':erros}
    out={'valida':True,**ficha_prompt(d)}
    if md: (p.parent/'ficha.md').write_text(ficha_md(d),encoding='utf-8'); out['md']=str(p.parent/'ficha.md')
    return out
def doctor():
    checks={k:{'path':str(ROOT/v),'exists':(ROOT/v).exists()} for k,v in config('toolchain.studio.json').items()}
    for k in ['git','node','npm','code']: checks[k]={'path':shutil.which(k),'exists':bool(shutil.which(k))}
    for k in ['cv2','scenedetect','opentimelineio','numpy','PIL','skimage','tiktoken','librosa','soundfile','yaml']:
        checks[k]={'exists':importlib.util.find_spec(k) is not None}
    return {'root':str(ROOT),'python':sys.version,'free_gb':round(shutil.disk_usage(ROOT).free/1024**3,2),'checks':checks,'functional_tests':'pending','auth':'Codex reported authenticated; Higgsfield unverified'}
def main():
    if hasattr(sys.stdout,'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
    p=argparse.ArgumentParser(); p.add_argument('command',choices=['doctor','budget','status','route','asset','tokens','paid-check','ficha']); p.add_argument('value',nargs='?'); p.add_argument('--md',action='store_true'); a=p.parse_args()
    if a.command=='doctor': out=doctor()
    elif a.command=='budget': out=config('budget.json'); out['planning_available']=max(0,out['reported_available']-out['reserve'])
    elif a.command=='status': out={'status':(ROOT/'docs/STATUS.md').read_text(encoding='utf-8'),'paid_enabled':False}
    elif a.command=='route': out={'tier':route(a.value),'automatic_model_switch':False}
    elif a.command=='asset': out=asset(a.value)
    elif a.command=='ficha':
        out=ficha(a.value,a.md); print(json.dumps(out,ensure_ascii=False,indent=2)); return 0 if out['valida'] else 1
    elif a.command=='tokens':
        import tiktoken
        s=pathlib.Path(a.value).read_text(encoding='utf-8'); out={'estimated_input_tokens':len(tiktoken.get_encoding('cl100k_base').encode(s)),'encoding':'cl100k_base proxy; not provider billing'}
    else: out={'allowed':paid_guard(a.value),'reason':'provider dispatch disabled'}
    print(json.dumps(out,ensure_ascii=False,indent=2))
    if a.command=='paid-check': return 2
    return 0
if __name__=='__main__': sys.exit(main())
