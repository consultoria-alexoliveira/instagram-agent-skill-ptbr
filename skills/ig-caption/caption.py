#!/usr/bin/env python3
"""
caption.py - confere uma legenda de Instagram e mostra o que o feed mostra antes
do "... mais".

O Instagram dá uns 125 caracteres no feed e esconde o resto. Quase toda legenda
que falha, falha ali. O programa mostra a parte visível numa caixa e depois
confere tamanho, primeira linha, hashtags, links, pedido, emojis e busca.

O corte em 125 é aproximado: muda com o aparelho, a letra e as quebras de linha.
Deixe folga. Use --truncate para testar outro valor. Reconhece pedidos em
português ("comente CONTRATO", "salve este post") e em inglês.

Uso
  python -X utf8 caption.py legenda.txt
  python -X utf8 caption.py legenda.txt --keywords "proposta comercial,contrato"
  python -X utf8 caption.py legenda.txt --json
"""

import argparse
import json
import re
import sys
import textwrap

LIMIT = 2200             # Instagram's hard caption limit.
TRUNCATE = 125           # Roughly where the feed cuts to "... more".
HASHTAG_LIMIT = 5        # Instagram's cap per post or reel since 18 Dec 2025,
                         # down from 30. Announced by the @Creators account:
                         # "using fewer (up to 5) more targeted hashtags,
                         # rather than many generic ones, can improve both your
                         # content's performance and people's experience".

HASHTAG_RE = re.compile(r"(?:^|\s)(#\w+)")
MENTION_RE = re.compile(r"(?:^|\s)(@[A-Za-z0-9_.]+)")
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:(?:com|org|gov|edu|net)\.br\b|(?:com|co|io|net|org|ai|app)/)\S*",
                     re.IGNORECASE)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿️]")
CONCRETE_RE = re.compile(r"\$\s?\d|\b\d[\d,.]*\b|(?<!^)\b[A-ZÀ-ÖØ-Þ][a-zß-öø-ÿ]{2,}\b", re.MULTILINE)

ASKS = [
    (re.compile(r"(?i)\bcomment (?:the word |\")?[A-Z0-9]{2,}\b"), "comentar uma palavra"),
    (re.compile(r"(?i)\b(?:dm|message) me\b"), "mandar mensagem"),
    (re.compile(r"(?i)\bsave (?:this|it)\b"), "salvar"),
    (re.compile(r"(?i)\bshare (?:this|it)\b"), "compartilhar"),
    (re.compile(r"(?i)\bfollow (?:me|for)\b"), "seguir"),
    (re.compile(r"(?i)\blink in (?:my )?bio\b"), "link na bio"),
    (re.compile(r"(?i)\b(?:swipe|tap) (?:through|left|right|for|to)\b"), "deslizar ou tocar"),
    (re.compile(r"(?i)\btell me\b|\bwhat would you\b|\bwhich one\b"), "responder a uma pergunta"),
    # Português. A palavra-chave precisa vir em maiúsculas ou entre aspas.
    (re.compile(r"\b(?i:comente|comentem|comenta|escreva|escreve|digite|digita)(?: aqui| abaixo| embaixo| nos comentários)*(?: a palavra)?:? "
                r"(?:[\"“'][^\"”']{2,25}[\"”']|[A-ZÀ-Ý0-9]{2,}\b)"), "comentar uma palavra"),
    (re.compile(r"(?i)\bme (?:chama|chame|chamem)\b|\b(?:manda|mande|mandem|envia|envie|chama|chame)(?: \w+){0,3} "
                r"(?:direct|dm|privado|inbox|mensagem)\b"), "mandar mensagem"),
    (re.compile(r"(?i)\bsalv(?:a|e|em) (?:este|esse|esta|essa|isto|isso|aí|para|pra|o post|o reel|o vídeo)\b"), "salvar"),
    (re.compile(r"(?i)\bcompartilh(?:a|e|em) (?:este|esse|esta|essa|isto|isso|com|aí|nos?)\b"
                r"|\b(?:manda|mande|mandem|envia|envie|enviem)(?: (?:este|esse|isto|isso))?(?: (?:post|reel|vídeo))? (?:para|pra) "
                r"(?:um|uma|quem|alguém|aquel[ea]|seu|sua)\b"), "compartilhar"),
    (re.compile(r"(?i)\bme (?:segue|siga|sigam)\b|\b(?:segue|siga|sigam) (?:@|(?:o perfil|a página|a conta|para|pra|aqui)\b)"), "seguir"),
    (re.compile(r"(?i)\blink (?:está |tá )?(?:aqui )?n[ao] (?:minha |meu )?(?:bio|perfil)\b"), "link na bio"),
    (re.compile(r"(?i)\b(?:arrast(?:a|e|em)|desliz(?:a|e|em)|toqu(?:e|em)|toca) (?:para|pra|o|no|na|até)\b"), "deslizar ou tocar"),
    (re.compile(r"(?im)(?:^|[.!?]\s+)(?:e )?me (?:conta|conte|contem|diz|diga|fala|fale)\b|\bo que você faria\b"
                r"|\bqual (?:delas|deles|dessas|desses|você (?:escolh|prefer)\w+)\b"), "responder a uma pergunta"),
]

FILLER_TAGS = {"#viral", "#fyp", "#explore", "#explorepage", "#foryou", "#foryoupage",
               "#trending", "#instagood", "#love", "#follow", "#like4like", "#reels",
               "#reelsinstagram", "#viralreels", "#instadaily",
               "#viralizou", "#viralizar", "#emalta", "#paravoce", "#paravocê", "#explorar", "#reelsbrasil",
               "#instabrasil", "#instagrambrasil", "#segueme", "#sigame", "#sigodevolta", "#sdv", "#curtidas", "#amor"}


def visible_window(text, cut):
    """What the feed shows. Instagram cuts mid-word, so this does too."""
    flat = text.strip()
    return flat if len(flat) <= cut else flat[:cut]


def render_box(window, truncated, out=sys.stdout, width=52):
    print("\n  O QUE O FEED MOSTRA", file=out)
    print("  +" + "-" * (width + 2) + "+", file=out)
    lines = []
    for raw in window.split("\n"):
        lines.extend(textwrap.wrap(raw, width) or [""])
    for line in lines[:8]:
        print(f"  | {line:<{width}} |", file=out)
    tail = "... mais" if truncated else "(a legenda cabe inteira)"
    print("  +" + "-" * (width + 2 - len(tail) - 2) + f" {tail} " + "+", file=out)


def analyse(text, cut=TRUNCATE, keywords=None):
    text = text.rstrip()
    stripped = text.strip()
    chars = len(stripped)
    lines = [l for l in stripped.split("\n")]
    first_line = lines[0].strip() if lines else ""
    tags = HASHTAG_RE.findall(stripped)
    mentions = MENTION_RE.findall(stripped)
    links = LINK_RE.findall(stripped)
    emoji = EMOJI_RE.findall(stripped)
    window = visible_window(stripped, cut)
    truncated = chars > cut
    asks = list(dict.fromkeys(name for pattern, name in ASKS if pattern.search(stripped)))
    filler = [t for t in tags if t.lower() in FILLER_TAGS]
    keywords = [k.strip() for k in (keywords or []) if k.strip()]

    checks = []

    def add(name, status, detail):
        checks.append({"check": name, "status": status, "detail": detail})

    add("TAMANHO", "ERRO" if chars > LIMIT else "OK",
        f"{chars} / {LIMIT} caracteres" + (f", {chars - LIMIT} acima do limite"
                                           if chars > LIMIT else ""))

    if not first_line:
        add("PRIMEIRA LINHA", "ERRO", "a legenda abre com linha em branco")
    elif first_line.startswith("#") or first_line.startswith("@"):
        add("PRIMEIRA LINHA", "ERRO",
            "abre com hashtag ou menção, justo o lugar que merecia uma frase")
    elif len(first_line) > cut:
        add("PRIMEIRA LINHA", "AVISO",
            f"{len(first_line)} caracteres, então é cortada em {cut}, no meio da ideia. "
            "Bom se o corte cria suspense, ruim se cai no meio de uma explicação")
    else:
        add("PRIMEIRA LINHA", "OK", f"{len(first_line)} caracteres, aparece inteira")

    add("GANCHO CONCRETO", "OK" if CONCRETE_RE.search(window) else "AVISO",
        f"{len(CONCRETE_RE.findall(window))} número(s) ou nome(s) na parte visível"
        + ("" if CONCRETE_RE.search(window) else " - nada que dê para conferir antes do toque"))

    if len(tags) > HASHTAG_LIMIT:
        add("HASHTAGS", "ERRO", f"{len(tags)} hashtags, acima do limite de {HASHTAG_LIMIT} do Instagram. "
                                "Depois da quinta não contam, e o bloco parece antigo")
    elif len(tags) == HASHTAG_LIMIT and filler:
        add("HASHTAGS", "AVISO", f"{len(tags)} hashtags, no limite, e "
                                f"{len(filler)} são genéricas. Gaste as cinco com assuntos")
    elif filler:
        add("HASHTAGS", "AVISO", f"{len(tags)} hashtags, {len(filler)} genéricas "
                                f"({', '.join(filler[:3])}). Essas não descrevem nada")
    else:
        add("HASHTAGS", "OK", f"{len(tags)} hashtag(s)" + (f": {' '.join(tags)}" if tags else ""))

    if not tags:
        add("LUGAR DAS TAGS", "OK", "sem hashtags")
    elif any(re.search(r"(?:^|\s)" + re.escape(t) + r"\b", window) for t in tags):
        add("LUGAR DAS TAGS", "AVISO", "há uma hashtag na parte visível, "
                                     "gastando espaço do feed com etiqueta")
    else:
        add("LUGAR DAS TAGS", "OK", "hashtags fora da parte visível")

    add("LINKS", "AVISO" if links else "OK",
        f"{len(links)} link(s) na legenda, e legenda não é clicável. "
        f"Leve para a bio ou para o direct" if links else "nenhum link morto no texto")

    if len(asks) == 1:
        add("PEDIDO ÚNICO", "OK", f"uma chamada para ação: {asks[0]}")
    elif not asks:
        add("PEDIDO ÚNICO", "AVISO", "nenhum pedido encontrado. Decida para que serve este post")
    else:
        add("PEDIDO ÚNICO", "AVISO", f"{len(asks)} pedidos ({', '.join(asks)}). "
                               "Dois pedidos é o mesmo que nenhum")

    density = len(emoji) * 100 / max(chars, 1)
    add("EMOJIS", "AVISO" if density > 4 else "OK",
        f"{len(emoji)} emoji, {density:.1f} por 100 caracteres"
        + (" - parece enfeite" if density > 4 else ""))

    if keywords:
        low = stripped.lower()
        found = [k for k in keywords if k.lower() in low]
        missing = [k for k in keywords if k.lower() not in low]
        in_window = [k for k in found if k.lower() in window.lower()]
        status = "OK" if not missing else ("AVISO" if found else "ERRO")
        add("TERMOS DE BUSCA", status,
            f"{len(found)}/{len(keywords)} presentes"
            + (f", {len(in_window)} na parte visível" if found else "")
            + (f". Faltam: {', '.join(missing)}" if missing else ""))

    fails = sum(1 for c in checks if c["status"] == "ERRO")
    warns = sum(1 for c in checks if c["status"] == "AVISO")
    verdict = "CORRIGIR" if fails else ("REVISAR" if warns else "PRONTA")

    return {
        "characters": chars, "limit": LIMIT, "truncate_at": cut,
        "visible": window, "truncated": truncated,
        "first_line_chars": len(first_line),
        "hashtags": tags, "mentions": mentions, "links": links,
        "emoji": len(emoji), "asks": asks,
        "checks": checks, "verdict": verdict,
    }


def render(a, out=sys.stdout):
    head = (f"CONFERÊNCIA DA LEGENDA  ·  {a['characters']} / {a['limit']} caracteres  ·  "
            f"{len(a['hashtags'])} hashtags  ·  {len(a['asks'])} pedido(s)")
    print("\n" + head, file=out)
    print("=" * max(len(head), 62), file=out)
    render_box(a["visible"], a["truncated"], out=out)
    print("", file=out)
    for c in a["checks"]:
        print(f"  {c['status']:<5} {c['check']:<17} {c['detail']}", file=out)
    print("-" * max(len(head), 62), file=out)
    print(f"  RESULTADO  {a['verdict']}\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Confere uma legenda de Instagram.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo da legenda, ou - para a entrada padrão")
    ap.add_argument("--truncate", type=int, default=TRUNCATE,
                    help=f"caracteres mostrados antes do '... mais' (padrão {TRUNCATE})")
    ap.add_argument("--keywords", default="", help="termos pelos quais você quer ser encontrado, separados por vírgula")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, cut=args.truncate, keywords=args.keywords.split(","))
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0 if a["verdict"] == "PRONTA" else 1)


if __name__ == "__main__":
    main()
