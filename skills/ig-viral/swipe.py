#!/usr/bin/env python3
"""
swipe.py - classifica os Reels coletados pelo quanto superaram a própria conta,
dá nome à fórmula de gancho de cada um e grava o arquivo de referências.

Visualização bruta não é evidência: 400.000 numa conta de 2 milhões é um dia
calmo; numa conta de 4 mil é um achado. Por isso a ordem é pelo múltiplo sobre a
base da própria conta.

A entrada é um arquivo separado por tabulação, um Reel por linha, com cabeçalho
(os nomes das colunas ficam em inglês):

    account   followers   median   views    hook
    @alguem   48000       11000    412000   nobody tells you your first 30 flop

`median` é a visualização típica recente da conta. Se só tiver `followers`, deixe
a mediana de fora. `hook` é a primeira linha do Reel, nas palavras da pessoa. Os
nomes das fórmulas são reconhecidos em ganchos em português e em inglês.

Uso
  python -X utf8 swipe.py coletados.tsv
  python -X utf8 swipe.py coletados.tsv --out ~/.claude/instagram/swipe.md
  python -X utf8 swipe.py coletados.tsv --json
"""

import argparse
import json
import os
import re
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HOOKS = os.path.join(HERE, "..", "ig-reel", "hooks.json")
WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9$%'’-]+")

try:                                              # optional: score the hooks too
    sys.path.insert(0, os.path.join(HERE, "..", "ig-reel"))
    from hookscore import run as score_hook       # noqa: E402
    import idioma                                 # noqa: E402
except Exception:                                 # ig-viral copied on its own
    score_hook = idioma = None


def load_formulas(path):
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception:
        return None
    by_id = {h["id"]: h for h in d["hooks"]}
    order = d.get("classify_order") or sorted(by_id)
    return [(by_id[i]["id"], by_id[i]["name"], re.compile(by_id[i]["match"], re.IGNORECASE),
             re.compile(by_id[i].get("match_pt") or r"(?!)", re.IGNORECASE)) for i in order if i in by_id]


def classify(hook, formulas):
    if not formulas:
        return None, "sem classificação"
    pt = bool(idioma) and idioma.detect_lang(hook) == "pt"
    for fid, name, en_pattern, pt_pattern in formulas:
        if (pt_pattern if pt else en_pattern).search(hook):
            return fid, name
    return None, "sem classificação"


def read_rows(path):
    raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    lines = [l for l in raw.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if not lines:
        return []
    head = [c.strip().lower() for c in lines[0].split("\t")]
    if "views" in head and "hook" in head:
        cols, body = head, lines[1:]
    else:
        cols, body = ["account", "followers", "views", "hook"], lines
    rows = []
    for line in body:
        cells = line.split("\t")
        if len(cells) < len(cols):
            cells += [""] * (len(cols) - len(cells))
        r = dict(zip(cols, [c.strip() for c in cells]))
        try:
            r["views"] = int(re.sub(r"[^\d]", "", r.get("views", "")) or 0)
        except ValueError:
            continue
        for k in ("followers", "median"):
            digits = re.sub(r"[^\d]", "", r.get(k, "") or "")
            r[k] = int(digits) if digits else None
        if r["views"] and r.get("hook"):
            rows.append(r)
    return rows


def analyse(rows, formulas):
    used_median = any(r.get("median") for r in rows)
    for r in rows:
        base = r.get("median") or r.get("followers") or 0
        r["baseline"] = base
        r["outlier"] = round(r["views"] / base, 2) if base else None
        r["formula_id"], r["formula"] = classify(r["hook"], formulas)
        r["words"] = len(WORD_RE.findall(r["hook"]))
        if score_hook:
            _, overall, verdict, _ = score_hook(r["hook"])
            r["hook_score"], r["hook_verdict"] = round(overall, 1), verdict
        else:
            r["hook_score"], r["hook_verdict"] = None, None
    ranked = sorted(rows, key=lambda r: -(r["outlier"] or 0))
    third = max(1, len(ranked) // 3)
    top, bottom = ranked[:third], ranked[-third:]

    def med(items, key):
        vals = [i[key] for i in items if i.get(key) is not None]
        return round(statistics.median(vals), 1) if vals else None

    counts = {}
    for r in top:
        counts[r["formula"]] = counts.get(r["formula"], 0) + 1
    return {
        "baseline": "mediana da conta" if used_median else "número de seguidores",
        "n": len(ranked),
        "accounts": len({r.get("account", "") for r in ranked}),
        "reels": ranked,
        "top_formulas": sorted(counts.items(), key=lambda kv: -kv[1]),
        "top_hook_score": med(top, "hook_score"),
        "bottom_hook_score": med(bottom, "hook_score"),
        "top_words": med(top, "words"),
        "bottom_words": med(bottom, "words"),
        "unclassified": sum(1 for r in ranked if r["formula"] == "sem classificação"),
    }


def render(a, out=sys.stdout):
    head = (f"REFERÊNCIAS  ·  {a['n']} Reels  ·  {a['accounts']} contas  ·  "
            f"base: {a['baseline']}")
    print("\n" + head, file=out)
    print("=" * max(len(head), 78), file=out)
    for r in a["reels"]:
        mult = f"{r['outlier']:.1f}x" if r["outlier"] else "   ?"
        score = f"{r['hook_score']:.0f}" if r["hook_score"] is not None else " -"
        fid = f"#{r['formula_id']:<2}" if r["formula_id"] else "-  "
        print(f"  {mult:>7}  gancho {score:>3}  {fid} {r['formula'][:22]:<22} "
              f"{r.get('account', '')[:16]:<16} {r['views']:>9,}", file=out)
        print(f"           \"{r['hook'][:96]}\"", file=out)
    print("-" * max(len(head), 78), file=out)
    print("O QUE ESTÁ FUNCIONANDO NESTE LOTE", file=out)
    if a["top_formulas"]:
        print("  terço de cima:         "
              + ", ".join(f"{n} x{c}" for n, c in a["top_formulas"][:4]), file=out)
    if a["top_hook_score"] is not None:
        print(f"  nota mediana:          em cima {a['top_hook_score']:.0f}  "
              f"embaixo {a['bottom_hook_score']:.0f}", file=out)
    print(f"  tamanho mediano:       em cima {a['top_words']} palavras  "
          f"embaixo {a['bottom_words']} palavras", file=out)
    print(f"  sem classificação:     {a['unclassified']} de {a['n']}. Leia esses à mão, "
          "é onde se esconde uma fórmula que você ainda não tem.", file=out)
    print("\n  Um lote coletado à mão é evidência, não prova. Doze Reels não mostram "
          "nada;\n  quarenta em seis contas mostram alguma coisa. Colete mais antes "
          "de acreditar.\n", file=out)


def to_markdown(a):
    lines = ["# Arquivo de referências", "",
             f"{a['n']} Reels em {a['accounts']} contas. "
             f"Ordenados pelo múltiplo sobre: {a['baseline']}.", ""]
    for r in a["reels"]:
        mult = f"{r['outlier']:.1f}x" if r["outlier"] else "?"
        lines += [f"## {mult}  {r['formula']}  ({r.get('account', '')})",
                  f"- visualizações: {r['views']:,}  base: {r['baseline']:,}",
                  f"- nota do gancho: {r['hook_score']}  palavras: {r['words']}",
                  f"- gancho: \"{r['hook']}\"", ""]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Classifica Reels coletados pelo múltiplo fora da curva.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo TSV, ou - para a entrada padrão")
    ap.add_argument("--hooks", default=HOOKS, help="caminho do ig-reel/hooks.json")
    ap.add_argument("--out", help="também grava o arquivo de referências neste caminho")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    rows = read_rows(args.input)
    if not rows:
        print("nenhuma linha aproveitável. É preciso um arquivo separado por tabulação com pelo menos views e hook.",
              file=sys.stderr)
        sys.exit(2)
    formulas = load_formulas(args.hooks)
    a = analyse(rows, formulas)
    if not formulas:
        print("aviso: hooks.json não encontrado, fórmulas sem nome. Use --hooks.", file=sys.stderr)
    if score_hook is None:
        print("aviso: hookscore.py não pôde ser carregado, ganchos sem nota.", file=sys.stderr)

    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    if args.out:
        path = os.path.expanduser(args.out)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(to_markdown(a))
        print(f"gravado em {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
