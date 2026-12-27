#!/usr/bin/env python3
"""
hookscore.py - dá nota à primeira linha de um Reel nos cinco pontos que ganchos
fortes têm em comum, e classifica vários entre si.

O que é:  cinco estimativas locais, calculadas só a partir do texto: tamanho que
se diz em menos de três segundos, algo concreto, algo em jogo, a parte forte no
começo e alguém a quem se dirige.

O que NÃO é:  previsão de visualizações. O autor testou com 74 ganchos reais em
inglês. Separa bem um gancho real de um ruim de propósito (AUC 0,83) e quase não
separa os acertos dos erros do mesmo criador (AUC 0,56; 0,50 é cara ou coroa).

Funciona em inglês e português (detecta sozinho; --lang pt ou en força). Os testes
acima são só do inglês: as regras em português (idioma.py) seguem a mesma lógica,
e em 95 capas de Reels brasileiros a nota não acompanhou as visualizações. Use para
achar falhas no texto, nunca como previsão. O gráfico de retenção vale mais.

Uso
  python -X utf8 hookscore.py ganchos.txt          # um gancho por linha
  python -X utf8 hookscore.py --hook "I lost $18,000 on one missing contract."
  python -X utf8 hookscore.py ganchos.txt --json
"""

import argparse
import json
import re
import statistics
import sys
from types import SimpleNamespace

import idioma

WORD_RE = re.compile(r"[A-Za-z0-9$%'’-]+")
NUMBER_RE = re.compile(
    r"\$\s?\d[\d,]*(?:\.\d+)?"                       # money, whole
    r"|\b\d[\d,]*(?:\.\d+)?\s?"                      # a figure, with or
    r"(?:%|k\b|x\b|hrs?\b|hours?\b|mins?\b|minutes?\b"  # without a unit
    r"|days?\b|weeks?\b|months?\b|years?\b)?",
    re.IGNORECASE)
PROPER_RE = re.compile(r"(?<!^)\b[A-Z][a-z]{2,}\b")
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")

# Spoken hooks say their numbers out loud. "Zero dollars" and "twenty grand"
# are as concrete as "$0" and "$20,000", and counting only digits missed them.
# "one" and "first" are deliberately absent: they are filler far more often
# than they are a quantity.
SPOKEN_NUMBERS = {
    "zero", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "fifteen", "twenty", "thirty", "forty", "fifty",
    "sixty", "seventy", "eighty", "ninety", "hundred", "thousand", "million",
    "billion", "dozen", "half", "twice", "triple",
}
MONEY_WORDS = {
    "dollars", "dollar", "bucks", "grand", "percent", "cents",
    "millionaire", "billionaire", "revenue", "profit", "salary", "rent",
}

# Words that put something on the line. A hook with none of these is a
# statement; a hook with one is a reason to keep watching.
STAKES = {
    "stop", "never", "wrong", "mistake", "mistakes", "lost", "lose", "losing",
    "cost", "costs", "broke", "broken", "failed", "failure", "fail", "nobody",
    "no", "not", "don't", "dont", "doesn't", "didn't", "can't", "won't",
    "quit", "quitting", "fired", "deleted", "delete", "killed", "kills", "kill",
    "replaced", "replaces", "cut", "beat", "free", "paid", "charged", "hired",
    "saved", "first",
    "banned", "illegal", "worst", "hate", "hated", "wasted", "waste", "scam",
    "lie", "lied", "lying", "truth", "secret", "hidden", "stole", "stolen",
    "before", "until", "instead", "but", "except", "unless", "problem",
    "risk", "danger", "warning", "regret", "wish", "should", "shouldn't",
    "still", "already", "only", "without", "versus", "vs", "actually",
}

# Openers that spend the first second saying nothing.
WEAK_OPENERS = [
    "so", "ok", "okay", "hey", "hi", "hello", "guys", "yo", "alright",
    "welcome", "today", "basically", "honestly", "look", "listen", "um",
    "just", "let", "lets", "let's", "i wanted", "i want", "one of",
    "have you", "did you", "do you", "are you", "in this", "in today",
    "the thing", "a lot", "there is", "there are", "this is", "it is",
    "as a", "when it", "if you've", "you know",
]

# Imperatives that earn the front position.
IMPERATIVES = {
    "stop", "steal", "copy", "delete", "try", "watch", "read", "save",
    "use", "build", "make", "write", "send", "take", "start", "quit",
    "never", "always", "don't", "dont", "do", "put", "run", "check",
}

DEALBREAKERS = [
    (re.compile(r"(?i)^\s*(?:stop scrolling|don'?t scroll)"),
     "Abre com 'stop scrolling'. Pedir atenção prova que você ainda não a mereceu."),
    (re.compile(r"(?i)\b(?:in (?:this|today'?s) (?:video|reel)|i'?m going to show you|i'?ll show you how)\b"),
     "Preâmbulo de vídeo. Apague e abra pela entrega."),
    (re.compile(r"(?i)^\s*(?:hey |hi |what'?s up |welcome )"),
     "Saudação. Ninguém veio ao feed para ser cumprimentado."),
    (HASHTAG_RE,
     "Hashtag no gancho. O lugar dela é no fim da legenda, se for em algum."),
    (EMOJI_RE,
     "Emoji no gancho. No tamanho do gancho, na tela cabem palavras ou um emoji, não os dois."),
]


def clamp(n):
    return max(0.0, min(100.0, n))


def words(text):
    # "$18,000" is one word when it is spoken, so it is one word here too.
    return WORD_RE.findall(re.sub(r"(?<=\d),(?=\d)", "", text))


def weak_opener(low):
    opener = " ".join(low[:2])
    for weak in WEAK_OPENERS:
        if opener.startswith(weak) or low[0] == weak:
            return weak
    return None


# Regras do inglês, reunidas no mesmo formato das do português (idioma.PACK).
EN = SimpleNamespace(
    lang="en", spoken=SPOKEN_NUMBERS, money=MONEY_WORDS, stakes=STAKES, imperatives=IMPERATIVES,
    number=NUMBER_RE, proper=PROPER_RE, price=re.compile(r"\$\s?\d"),
    viewer=re.compile(r"\b(you|your|you're|youre|yourself)\b"), first=re.compile(r"\b(i|my|me|we|our)\b"),
    words=words, weak=weak_opener, dealbreakers=DEALBREAKERS)
PT = idioma.PACK
PT.dealbreakers = PT.dealbreakers + DEALBREAKERS[3:]     # hashtag e emoji valem nos dois


def check_length(text, L=EN):
    """A hook has to land before the thumb moves. Roughly two seconds."""
    w = L.words(text)
    n = len(w)
    secs = n / 2.75                      # ~165 words per minute, spoken
    chars = len(text.strip())
    if 5 <= n <= 12:
        score = 100.0
    elif n < 5:
        score = clamp(100 - (5 - n) * 20)
    else:
        score = clamp(100 - (n - 12) * 11)
    if chars > 60:                       # two lines of big on-screen text
        score -= 12
    return clamp(score), f"{n} palavras, {chars} caracteres, ~{secs:.1f}s falando (ideal: 5 a 12 palavras)"


def check_specificity(text, L=EN):
    """One concrete thing beats three abstract ones."""
    nums = [n.strip() for n in L.number.findall(text) if n.strip()]
    propers = set(L.proper.findall(text))
    low = [w.lower().strip("'’") for w in L.words(text)]
    spoken = [w for w in low if w in L.spoken or w in L.money]
    hits = len(nums) + len(propers) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(propers)[:2] + spoken[:2])
    return score, (f"{hits} marca(s) concreta(s)" + (f": {found}" if found else
                   " - sem número, sem nome, nada que dê para conferir"))


def check_stakes(text, L=EN):
    """Tension, cost, negation. Something the viewer might lose."""
    w = [x.lower().strip("'’") for x in L.words(text)]
    hits = [x for x in w if x in L.stakes]
    markers = sorted(set(hits))
    if L.price.search(text):
        markers.append("um preço")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} marca(s) de tensão" + (f": {', '.join(markers[:4])}" if markers else
                                         " - não há nada em jogo nesta linha")
    return clamp(score), detail


def check_frontload(text, L=EN):
    """The interesting word cannot be in position nine."""
    w = L.words(text)
    if not w:
        return 0.0, "vazio"
    low = [x.lower().strip("'’") for x in w]
    hit_opener = L.weak(low)
    penalty = 30 if hit_opener else 0
    payload = None
    for i, token in enumerate(low):
        if (token in L.stakes or token in L.spoken or token in L.money
                or L.number.match(w[i]) or (i and re.match(L.proper.pattern.split(r"\b", 1)[1], w[i]) if L.lang == "pt" else i and PROPER_RE.match(w[i]))):
            payload = i
            break
    if payload is None:
        base = 30.0
        where = "nenhuma palavra forte na linha"
    elif payload <= 3:
        base = 100.0
        where = f"palavra forte na posição {payload + 1}"
    elif payload <= 6:
        base = 70.0
        where = f"palavra forte na posição {payload + 1}, poderia vir antes"
    else:
        base = 40.0
        where = f"palavra forte na posição {payload + 1}, tarde demais"
    detail = where + (f"; abertura fraca \"{hit_opener}\"" if hit_opener else "")
    return clamp(base - penalty), detail


def check_address(text, L=EN):
    """Aimed at one viewer, or floating in the air."""
    low = text.lower()
    w = [x.lower().strip("'’") for x in L.words(text)]
    if L.viewer.search(low):
        return 100.0, "fala com quem assiste"
    if w and w[0] in L.imperatives:
        return 90.0, f"abre com imperativo (\"{w[0]}\")"
    if L.first.search(low):
        return 70.0, "primeira pessoa, sem citar quem assiste"
    return 35.0, "terceira pessoa, não fala com ninguém"


CHECKS = ["TAMANHO", "CONCRETUDE", "TENSÃO", "COMEÇO", "DIREÇÃO"]


def run(text, lang="auto"):
    L = PT if (idioma.detect_lang(text) if lang == "auto" else lang) == "pt" else EN
    results = {
        "TAMANHO": check_length(text, L),
        "CONCRETUDE": check_specificity(text, L),
        "TENSÃO": check_stakes(text, L),
        "COMEÇO": check_frontload(text, L),
        "DIREÇÃO": check_address(text, L),
    }
    flags = [msg for pattern, msg in L.dealbreakers if pattern.search(text)]
    scores = [results[c][0] for c in CHECKS]
    # The weakest property caps the hook, same logic as detect.py: one bad
    # property is enough for the thumb to keep moving.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 15
    overall = clamp(overall)
    verdict = "FORTE" if overall >= 70 and min(scores) >= 55 and not flags else (
        "OK" if overall >= 50 else "FRACO")
    return results, overall, verdict, flags


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout):
    print("\nNOTA DO GANCHO", file=out)
    print("=" * 62, file=out)
    print(f"  \"{text.strip()}\"\n", file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'NOTA FINAL':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    for f in flags:
        print(f"\n  ELIMINATÓRIO  {f}", file=out)
    if verdict != "FORTE":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Ponto mais fraco: {weakest}. Corrija esse e rode de novo.", file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nCLASSIFICAÇÃO DOS GANCHOS\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["hook"] if len(r["hook"]) <= 62 else r["hook"][:59] + "..."
        print(f"{mark} {r['score']:5.1f} {r['verdict']:<7} {hook}", file=out)
        print(f"        mais fraco: {r['weakest']} ({r['checks'][r['weakest']]['score']:.0f})", file=out)
        for f in r["flags"]:
            print(f"        eliminatório: {f}", file=out)
    if any(idioma.detect_lang(r["hook"]) == "pt" for r in rows):
        print("\nEm português a nota aponta falhas no texto, não prevê visualizações. Escolha pela ideia.\n", file=out)
    else:
        print("\nGrave o primeiro. Se o primeiro ficou abaixo de 50, nenhum destes é o gancho.\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Dá nota a um gancho de Reel em cinco critérios.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo com um gancho por linha, ou -")
    ap.add_argument("--hook", help="dá nota a um único gancho escrito no comando")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lang", choices=["auto", "pt", "en"], default="auto", help="idioma do texto")
    args = ap.parse_args()

    if args.hook:
        lines = [args.hook]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
    if not lines:
        print("nada para avaliar", file=sys.stderr)
        sys.exit(2)

    # Linha curta sem pista de idioma segue o idioma do arquivo inteiro.
    whole = idioma.detect_lang("\n".join(lines))
    lang_of = lambda l: idioma.detect_lang(l, whole) if args.lang == "auto" else args.lang

    payload = []
    for line in lines:
        results, overall, verdict, flags = run(line, lang_of(line))
        payload.append({
            "hook": line,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "weakest": min(CHECKS, key=lambda c: results[c][0]),
            "flags": flags,
            "score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return

    if len(payload) == 1:
        results, overall, verdict, flags = run(lines[0], lang_of(lines[0]))
        render_one(lines[0], results, overall, verdict, flags)
    else:
        render_table(sorted(payload, key=lambda r: -r["score"]))

    sys.exit(0 if max(p["score"] for p in payload) >= 70 else 1)


if __name__ == "__main__":
    main()
