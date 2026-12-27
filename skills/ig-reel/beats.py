#!/usr/bin/env python3
"""
beats.py - transforma um roteiro de Reel em minutagem antes de gravar.

Estima quanto cada linha leva para ser dita, soma os tempos e aponta o que mata
um Reel na edição: gancho além de três segundos, trecho longo demais, sequência
sem nada concreto e duração diferente da planejada.

Os tempos vêm da contagem de palavras. Servem para planejar, não substituem a
gravação. Cronometre-se lendo em voz alta e ajuste com --wpm: a maioria fica entre
150 e 200, e o padrão é 165. Detecta português e inglês (--lang pt ou en força).

Uso
  python -X utf8 beats.py roteiro.txt
  python -X utf8 beats.py roteiro.txt --target 30
  python -X utf8 beats.py roteiro.txt --wpm 185 --target 45
  python -X utf8 beats.py roteiro.txt --json
"""

import argparse
import json
import re
import sys

import idioma

WORD_RE = re.compile(r"[A-Za-z0-9$%'’-]+")
SENT_RE = re.compile(r"[^.!?]+[.!?]*")
CONCRETE_RE = re.compile(r"\$\s?\d|\b\d[\d,.]*\b|(?<!^)\b[A-Z][a-z]{2,}\b", re.MULTILINE)
STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "if", "of", "to", "in", "on", "for",
    "with", "that", "this", "it", "is", "are", "was", "were", "be", "been",
    "you", "your", "i", "my", "me", "we", "our", "they", "them", "he", "she",
    "so", "just", "not", "no", "do", "did", "does", "have", "has", "had",
    "will", "can", "at", "as", "by", "from", "out", "up", "off", "one", "all",
}

HOOK_WINDOW = 3.0        # seconds. Past this, the thumb has already decided.
MAX_BEAT = 4.0           # seconds on one idea with no change on screen.
ABSTRACT_RUN = 3         # beats in a row with nothing checkable in them.


def words(text):
    # "$18,000" is one word when it is spoken, so it is one word here too.
    return WORD_RE.findall(re.sub(r"(?<=\d),(?=\d)", "", text))


def pretty(token):
    """Put the thousands separator back for display."""
    return re.sub(r"(\d)(?=(\d{3})+$)", r"\1,", token)


def tc(seconds):
    m, s = divmod(seconds, 60)
    return f"{int(m)}:{s:04.1f}"


def split_beats(raw, wps, pt=False):
    words = idioma.words if pt else globals()["words"]
    split = idioma.SENT_SPLIT.split if pt else SENT_RE.findall
    return _split_beats(raw, wps, words, split)


def _split_beats(raw, wps, words, split):
    """One line is one beat, unless a line is too long to be one."""
    beats = []
    for line in [l.strip() for l in raw.splitlines()]:
        if not line:
            continue
        if len(words(line)) / wps <= MAX_BEAT * 1.5:
            beats.append(line)
            continue
        # Long paragraph: break it at sentence ends so the timings mean
        # something, and let the report say it was split.
        parts = [p.strip() for p in split(line) if p.strip()]
        buf = ""
        for part in parts:
            candidate = (buf + " " + part).strip()
            if buf and len(words(candidate)) / wps > MAX_BEAT:
                beats.append(buf)
                buf = part
            else:
                buf = candidate
        if buf:
            beats.append(buf)
    return beats


def analyse(raw, wpm=165, target=None, lang="auto"):
    pt = (idioma.detect_lang(raw) if lang == "auto" else lang) == "pt"
    words = idioma.words if pt else globals()["words"]
    stop = idioma.STOPWORDS if pt else STOPWORDS
    concrete = (lambda t: idioma.NUMBER_RE.findall(t) + idioma.PROPER_RE.findall(t)) if pt else CONCRETE_RE.findall

    def show(token):
        if not pt:
            return pretty(token)
        dotted = re.sub(r"(\d)(?=(\d{3})+$)", r"\1.", token)
        dotted = dotted if re.sub(r"^r\$", "", dotted) in raw else token
        return re.sub(r"^r\$", "R$ ", dotted)

    wps = wpm / 60.0
    beats = split_beats(raw, wps, pt)
    if not beats:
        return None

    rows, clock = [], 0.0
    for i, text in enumerate(beats):
        n = len(words(text))
        dur = n / wps
        rows.append({
            "n": i + 1,
            "start": round(clock, 2),
            "dur": round(dur, 2),
            "words": n,
            "text": text,
            "concrete": len(concrete(text)),
            "label": "",
            "flags": [],
        })
        clock += dur
    total = clock

    # Label the structural positions a Reel is actually built around.
    for r in rows:
        if r["n"] == 1 or r["start"] + r["dur"] <= HOOK_WINDOW:
            r["label"] = "GANCHO"
    rows[-1]["label"] = "CHAMADA" if rows[-1]["label"] != "GANCHO" else "ÚNICO"
    half = total / 2
    for r in rows:
        if not r["label"] and r["start"] <= half < r["start"] + r["dur"]:
            r["label"] = "MEIO"

    notes = []
    if rows[0]["dur"] > HOOK_WINDOW:
        rows[0]["flags"].append(f"gancho dura {rows[0]['dur']:.1f}s, passa da marca de {HOOK_WINDOW:.0f}s")
        notes.append(f"O trecho 1 leva {rows[0]['dur']:.1f}s para dizer. Corte para "
                     f"{int(HOOK_WINDOW * wps)} palavras ou menos, ou o gancho chega depois "
                     "de a pessoa já ter decidido.")
    if rows[0]["concrete"] == 0:
        notes.append("O trecho 1 não tem número nem nome. Ganchos sem algo que dê "
                     "para conferir são os que as pessoas pulam.")

    for r in rows:
        if r["dur"] > MAX_BEAT:
            r["flags"].append(f"{r['dur']:.1f}s num trecho só")
    long_beats = [r["n"] for r in rows if r["dur"] > MAX_BEAT]
    if long_beats:
        notes.append(f"Trecho(s) {', '.join(map(str, long_beats))} com mais de {MAX_BEAT:.0f}s. "
                     "Divida a linha ou mude a imagem no meio dela. "
                     "É na imagem parada que as pessoas saem.")

    run, start = 0, None
    for r in rows:
        if r["concrete"] == 0:
            run += 1
            start = start if start is not None else r["n"]
            if run == ABSTRACT_RUN:
                notes.append(f"Os trechos {start} a {r['n']} não têm nada concreto. "
                             "Ponha um número, um nome ou um preço em um deles.")
        else:
            run, start = 0, None

    # Does the last line hand you back to the first one?
    first = {w.lower() for w in words(rows[0]["text"]) if w.lower() not in stop}
    last = {w.lower() for w in words(rows[-1]["text"]) if w.lower() not in stop}
    loop = sorted(show(w) for w in first & last)
    if loop:
        notes.append(f"Tem volta: o último trecho repete \"{', '.join(loop[:3])}\" do gancho. "
                     "Assistir de novo é alcance de graça.")
    else:
        notes.append("Sem volta. O último trecho não repete nenhuma palavra do gancho, então o vídeo "
                     "termina seco. Repetir uma palavra do trecho 1 é o replay mais barato que existe.")

    if target:
        delta = total - target
        if abs(delta) <= target * 0.1:
            notes.append(f"Duração no alvo ({total:.1f}s para {target}s).")
        elif delta > 0:
            notes.append(f"{delta:.1f}s acima do alvo. Corte umas {int(delta * wps)} palavras.")
        else:
            notes.append(f"{-delta:.1f}s abaixo do alvo. Acrescente {int(-delta * wps)} palavras "
                         "ou grave curto. Curto costuma ser o certo.")

    return {
        "wpm": wpm, "target": target,
        "total_seconds": round(total, 2),
        "total_words": sum(r["words"] for r in rows),
        "beats": rows,
        "notes": notes,
    }


def render(a, out=sys.stdout):
    head = (f"MINUTAGEM  ·  {a['total_words']} palavras  ·  ~{a['total_seconds']:.1f}s "
            f"a {a['wpm']} palavras/min" + (f"  ·  alvo {a['target']}s" if a["target"] else ""))
    print("\n" + head, file=out)
    print("=" * max(len(head), 72), file=out)
    for r in a["beats"]:
        label = f"{r['label']:<8}" if r["label"] else " " * 8
        print(f"  {tc(r['start'])}  {r['dur']:4.1f}s  {label}{r['text']}", file=out)
        for f in r["flags"]:
            print(f"  {'':>6}  {'':>5}  {'':<8}^ {f}", file=out)
    print("-" * max(len(head), 72), file=out)
    for n in a["notes"]:
        print(f"  - {n}", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Calcula a minutagem de um roteiro de Reel.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo do roteiro, ou - para a entrada padrão")
    ap.add_argument("--wpm", type=float, default=165, help="palavras por minuto (padrão 165)")
    ap.add_argument("--target", type=float, help="duração desejada, em segundos")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lang", choices=["auto", "pt", "en"], default="auto", help="idioma do texto")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, wpm=args.wpm, target=args.target, lang=args.lang)
    if not a:
        print("roteiro vazio", file=sys.stderr)
        sys.exit(2)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0)


if __name__ == "__main__":
    main()
