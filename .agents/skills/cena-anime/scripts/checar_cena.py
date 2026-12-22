"""Verifica tempo, falas e estrutura de um prompt de cena. 
Uso: checar_cena.py prompt.txt [outra-parte.txt ...]
Com mais de um arquivo, exige que os personagens em comum estejam descritos igual, palavra por palavra."""
import re
import sys

NUM = r"(\d+(?:[.,]\d+)?)"
FAIXA = re.compile(rf"^\s*{NUM}\s*s?\s*[-–—]\s*{NUM}\s*s\b[:.]?\s*(.*)$")
FALA = re.compile(r"^([^\W\d_][\w .'-]{0,30}?)\s*(?:\([^)]*\))?\s*:?\s*[「『\"“](.+)[」』\"”]\s*$")
PERSONAGEM = re.compile(r"^\s*(LEFT|RIGHT|CENTER)\s*[—–:-]+\s*([^,]+),\s*(.*)$")
CAMERA = re.compile(r"\b(wide|close|medium|profile|angle|view|track\w*|locked|push|pull|pan|tilt|"
                    r"over-the-shoulder|two-shot|overhead|insert|handheld|dolly|crane)\b", re.I)
VAZIAS = re.compile(r"\b(epic|stunning|masterpiece|amazing|beautiful|breathtaking|awesome|"
                    r"4k|8k|best quality|high quality|ultra[- ]detailed)\b", re.I)
EPS = 0.01


CORES = ("black|white|grey|gray|silver|blond|blonde|golden|brown|auburn|red|ginger|orange|yellow|green|jade|"
         "blue|teal|violet|purple|pink|amber|hazel")
TRACO = re.compile(rf"\b({CORES})(?:[ -][\w-]+)?[ -](hair|eyes?|beard|skin|braid|ponytail|stubble)\b", re.I)
MUDANCA = re.compile(r"\b(hair|eyes?|face|outfit|skin)\b[^.]{0,25}\b(turns?|becomes?|changes?|transforms?)\b", re.I)


def tracos(texto):
    return {(c.lower(), t.lower().rstrip("s")) for c, t in TRACO.findall(texto)}


def blocos(texto):
    """{NOME: bloco de personagem, palavra por palavra}"""
    achados = (PERSONAGEM.match(linha) for linha in texto.splitlines())
    return {m[2].strip().upper(): m[0].strip() for m in achados if m}


def diferencas(texto, outro):
    """Personagens em comum cuja descrição não é idêntica nos dois textos."""
    a, b = blocos(texto), blocos(outro)
    fora = []
    for nome in sorted(a.keys() & b.keys()):
        x, y = (re.split(r"(?<=[.,]) ", t.split("—", 1)[-1].strip()) for t in (a[nome], b[nome]))
        if x != y:
            fora.append(f"{nome}: aqui [{' '.join(i for i in x if i not in y) or '-'}], "
                        f"lá [{' '.join(i for i in y if i not in x) or '-'}]")
    return fora


def n(s):
    return float(s.replace(",", "."))


def ritmo(texto):
    """(unidades estimadas, nome, limite de aviso, limite de erro)"""
    kanji = len(re.findall(r"[\u4e00-\u9fff々]", texto))
    kana = len(re.findall(r"[\u3041-\u3096\u30a1-\u30fa\u30fc]", texto))
    if kanji + kana:
        kana -= len(re.findall(r"[ぁぃぅぇぉゃゅょァィゥェォャュョ]", texto))
        return kanji * 1.8 + kana, "moras", 7.5, 9.0
    vogais = "aeiouyáàâãäéèêëíìîïóòôõöúùûü"
    return len(re.findall(f"[{vogais}]+", texto.lower())), "sílabas", 5.5, 7.0


def checar(texto):
    erros, avisos = [], []
    planos, falas, pessoas = [], [], {}
    for linha in texto.splitlines():
        p = PERSONAGEM.match(linha)
        if p:
            nome = p[2].strip().upper()
            if nome in pessoas:
                erros.append(f"{nome} foi descrito duas vezes")
            pessoas[nome] = p[1]
            idade = re.match(r"(?:about |age[d]? )?(\d+)", p[3])
            if not idade:
                avisos.append(f"{nome} está sem idade logo após o nome")
            elif int(idade[1]) < 18:
                avisos.append(f"{nome} tem {idade[1]} anos; em luta ou perigo use adultos")
            continue
        f = FAIXA.match(linha)
        if not f:
            continue
        a, b, resto = n(f[1]), n(f[2]), f[3].strip()
        if b <= a:
            erros.append(f"faixa {a:g}-{b:g}s termina antes de começar")
            continue
        d = FALA.match(resto)
        if d:
            falas.append((a, b, d[1].strip().upper(), d[2]))
        else:
            planos.append((a, b, resto))

    if not planos:
        return ["nenhum plano encontrado; use linhas como '0-3s Low wide. ...'"], avisos, planos, falas
    if len(set(pessoas.values())) < len(pessoas):
        erros.append("dois personagens ocupam o mesmo lado da tela")
    if not pessoas:
        erros.append("nenhum bloco 'LEFT — NOME, idade, ...' encontrado")

    if planos[0][0] > EPS:
        erros.append(f"a cena começa em {planos[0][0]:g}s, não em 0")
    for (a1, b1, _), (a2, b2, _) in zip(planos, planos[1:]):
        if abs(a2 - b1) > EPS:
            erros.append(f"{'buraco' if a2 > b1 else 'sobreposição'} entre {a1:g}-{b1:g}s e {a2:g}-{b2:g}s")
    dur = re.search(rf"{NUM}[\s-]*(?:seconds?|s)\b", texto.split("\n0", 1)[0], re.I)
    fim = planos[-1][1]
    if not dur:
        avisos.append("duração total não declarada na abertura")
    elif abs(n(dur[1]) - fim) > EPS:
        erros.append(f"abertura diz {n(dur[1]):g}s, mas os planos terminam em {fim:g}s")

    for a, b, t in planos:
        if b - a < 1.5:
            avisos.append(f"plano {a:g}-{b:g}s é muito curto para ser lido")
        if b - a > 6:
            avisos.append(f"plano {a:g}-{b:g}s é longo; confirme que há mudança dentro dele")
        if not CAMERA.search(t):
            avisos.append(f"plano {a:g}-{b:g}s não diz a câmera")
        if len(t.split()) / (b - a) > 18:
            avisos.append(f"plano {a:g}-{b:g}s tem texto demais para {b - a:g}s")
        for m in re.finditer(rf"\bat {NUM}\s?s\b", t):
            if not a - EPS <= n(m[1]) <= b + EPS:
                erros.append(f"evento 'at {m[1]}s' está fora do plano {a:g}-{b:g}s")

    falas.sort()
    for a, b, quem, t in falas:
        if pessoas and quem not in pessoas:
            erros.append(f"{quem} fala em {a:g}s mas não tem bloco de personagem")
        dentro = [p for p in planos if p[0] - EPS <= a and b <= p[1] + EPS]
        if not dentro:
            erros.append(f"fala de {quem} em {a:g}-{b:g}s atravessa um corte ou sai da cena")
        elif quem.lower() not in dentro[0][2].lower():
            avisos.append(f"{quem} fala em {a:g}s mas não é citado no plano {dentro[0][0]:g}-{dentro[0][1]:g}s")
        u, nome, lim_aviso, lim_erro = ritmo(t)
        v = u / (b - a)
        if v > lim_aviso:
            (erros if v > lim_erro else avisos).append(
                f"fala de {quem} em {a:g}s está rápida: ~{v:.1f} {nome}/s (conforto até {lim_aviso:g})")
    for x, y in zip(falas, falas[1:]):
        if y[0] < x[1] - EPS:
            erros.append(f"{x[2]} e {y[2]} falam ao mesmo tempo em {y[0]:g}s")
        elif x[2] != y[2] and y[0] - x[1] < 0.4 - EPS:
            avisos.append(f"só {y[0] - x[1]:.1f}s entre {x[2]} e {y[2]} em {y[0]:g}s")
    if falas and fim - falas[-1][1] < 1 - EPS:
        avisos.append("menos de 1s de silêncio depois da última fala")

    if pessoas and not re.search(r"\bidentity lock\b", texto, re.I):
        erros.append("falta a trava de identidade ('Identity lock: each character keeps exactly the same face, ...')")
    fichas = blocos(texto)
    for a, b, t in planos:
        citados = [v for k, v in fichas.items() if k.split()[0].lower() in t.lower()] or list(fichas.values())
        novos = tracos(t) - set().union(*map(tracos, citados)) if citados else set()
        for cor, parte in sorted(novos):
            erros.append(f"plano {a:g}-{b:g}s descreve '{cor} {parte}', que não está na ficha de quem aparece")
        if MUDANCA.search(t):
            avisos.append(f"plano {a:g}-{b:g}s sugere mudança de aparência; confirme se é da história")

    if not re.search(r"\bfrom (?:the )?(LEFT|RIGHT|above|behind|below)\b", texto, re.I):
        avisos.append("a luz não tem direção ('from RIGHT')")
    if not re.search(r"\bNo\b.*\b(text|captions|logos|subtitles)\b", texto):
        avisos.append("falta a linha do que não deve existir (texto, legendas, logos)")
    if not re.search(r"\b(fixed layout|layout never|same layout)\b", texto, re.I):
        avisos.append("o cenário não está travado ('Fixed layout in every shot: ...')")
    if re.search(r"\b(orbit\w*|360|spin\w* around)\b", texto, re.I):
        avisos.append("câmera em órbita: o gerador inventa cenário; use câmera curta")
    ruins = sorted({m.lower() for m in VAZIAS.findall(texto)})
    if ruins:
        avisos.append("palavras que não descrevem imagem: " + ", ".join(ruins))
    return erros, avisos, planos, falas


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    textos = []
    for nome in sys.argv[1:]:
        with open(nome, encoding="utf-8-sig") as arq:
            textos.append(arq.read())
    erros, avisos, planos, falas = checar(textos[0])
    for nome, outro in zip(sys.argv[2:], textos[1:]):
        comuns = blocos(textos[0]).keys() & blocos(outro).keys()
        if not comuns:
            avisos.append(f"nenhum personagem em comum com {nome}; nada foi comparado")
        erros += [f"personagem diferente de {nome} -> {d}" for d in diferencas(textos[0], outro)]
    for e in erros:
        print("ERRO ", e)
    for a in avisos:
        print("AVISO", a)
    print(f"{len(planos)} planos, {len(falas)} falas, {len(erros)} erros, {len(avisos)} avisos")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
