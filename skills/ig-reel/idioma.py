"""idioma.py - português do Brasil para hookscore.py, beats.py e swipe.py (da ig-viral)."""

import re
from types import SimpleNamespace

SPOKEN_NUMBERS = set("""zero dois duas três quatro cinco seis sete oito nove dez onze doze treze quatorze catorze
quinze dezesseis dezessete dezoito dezenove vinte trinta quarenta cinquenta sessenta setenta oitenta noventa cem cento
duzentos trezentos quinhentos mil milhão milhões bilhão bilhões dúzia metade dobro triplo""".split())
MONEY_WORDS = set("reais centavos faturamento lucro salário aluguel milionário milionária bilionário prejuízo".split())
STAKES = set("""pare parem nunca jamais errado errada errados erradas erro erros perdi perdeu perder perdendo perdemos perde
custou custa custo custava custando quebrou quebrei falhou falhei falha fracasso fracassei fracassou flopar flopou floparam
ninguém não nem sem demitido demitida demiti demitiu apaguei apague matou mata matando substituiu substitui cortei corte cortou
grátis graça paguei pagou cobrei cobrou contratei contratou economizei economizou
proibido proibida ilegal pior piores odeio odiava desperdicei desperdiçando desperdício golpe mentira menti mentiram verdade
segredo escondido escondida esconde roubei roubaram rouba roube antes até invés mas exceto problema risco perigo aviso cuidado
arrependo arrependi deveria devia ainda já só somente apenas contra desisti desistiu desista reembolso prejuízo dívida falência
medo culpa recusei recusou guerra alerta acabar acabou acaba ameaça invadir invadiu roubo vazou""".split())
IMPERATIVES = set("""pare parem rouba roube copie copia apague apaga tente tenta veja olha olhe assista leia salve salva use usa
faça escreva escreve mande manda pegue pega comece começa nunca sempre coloque rode confira troque troca corte corta teste testa
grave grava pergunte responda""".split())
# Comparadas palavra por palavra com o começo da linha.
WEAK_OPENERS = """então|oi|olá|opa|e aí|gente|galera|pessoal|bom|bem|tudo bem|hoje|basicamente|sinceramente|escuta|assim|tipo
|deixa eu|vou|eu queria|eu quero|eu vou|uma das|um dos|você já|você sabia|vocês já|nesse vídeo|neste vídeo|a questão|existe
|existem|tem|isso é|isto é|esse é|este é|essa é|esta é|sabe""".replace("\n", "").split("|")

NUMBER_RE = re.compile(
    r"R?\$\s?\d[\d.]*(?:,\d+)?(?:\s(?:mil|milhões)\b)?"
    r"|\b\d[\d.]*(?:,\d+)?\s?(?:%|mil\b|milhões\b|x\b|h\b|horas?\b|min\b|minutos?\b|segundos?\b|dias?\b|semanas?\b|mês\b|meses\b|anos?\b)?",
    re.IGNORECASE)
PROPER_RE = re.compile(r"(?<!^)(?<![.!?]\s)\b[A-ZÀ-Ý][a-zà-ÿ]{2,}\b")
PRICE_RE = re.compile(r"R?\$\s?\d")
WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9$%'’-]+")
VIEWER_RE = re.compile(r"\b(?:você|vocês|cê|te|teu|tua|teus|tuas|seu|sua|seus|suas|contigo)\b")
FIRST_RE = re.compile(
    r"\b(?:eu|me|mim|meu|minha|meus|minhas|nós|nosso|nossa|nossos|nossas|a gente|sou|estou|tô|tenho|vou|faço|fui|fiz|tive|vi|disse"
    r"|perdi|vendi|aprendi|recebi|decidi|demiti|desisti|desperdicei|pedi|abri|consegui|descobri|\w{2,}(?:amos|emos)|\w{2,}ei)\b")
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+")                       # não quebra "R$ 18.000"
STOPWORDS = set("""o a os as um uma uns umas e ou mas se de do da dos das em no na nos nas por pelo pela para pra pro com sem que
isto isso este esta esse essa aquilo é são foi era ser está estão eu você vocês ele ela eles elas nós me te lhe meu minha seu sua
seus suas meus minhas não nem já só ao aos à às como mais muito tem ter tinha vai vou aqui agora até quando""".split())

GREETING = re.compile(r"(?i)^\s*(?:oi|olá|ola|opa|e aí|bom dia|boa tarde|boa noite|bem[- ]vind\w+|fala,? (?:galera|pessoal|gente))(?!\w)")
PREAMBLE = re.compile(r"(?i)\b(?:n[eo]ss?t?[ea] (?:vídeo|video|reel)|no (?:vídeo|video|reel) de hoje|vou (?:te |lhe |ensinar |mostrar )?(?:mostrar|ensinar|explicar) (?:como|o que|a|o|você))(?!\w)")
BEG = re.compile(r"(?i)^\s*(?:par[ae] de rolar|não (?:role|passe|pule|rola|passa|pula)\b|espera,? não)")

_PT = set("""que não de um uma para pra com você vocês eu mais foi isso este esta esse essa em da dos das ao os por ele ela são
também quando meu minha meus minhas seu sua seus suas é está tem quem como mas muito agora hoje dia dias mês meses ano anos hora
horas semana semanas depois se fui te nos nas pelo pela aqui olha isto cliente clientes jeito rápido fazer faço fiz toda todo todos
melhor maior proposta legenda oi olá gente galera comente roubar carrossel o é chegou novo nova modelo aceita vai último última grátis parte coisas nosso nossa""".split()) | SPOKEN_NUMBERS | MONEY_WORDS | STAKES | IMPERATIVES
_EN = set("""the a an and or of to is are was in on that it for with you your we i my me this but not no do does did don't they them he
she his her how what when why who stop never nobody one here here's there every if from now used take takes watch steal first need
be been have has had will can at by out up all just people more get got made make it's i'm you're""".split())
_AMBIG = {"mas", "a", "as", "no", "do", "me", "use", "he", "is", "real", "zero", "corte", "grave", "teste", "tem", "mil", "die", "te", "sem", "dos", "das"}
PT_WORDS = _PT - _EN - _AMBIG
EN_WORDS = _EN - _PT - {"a", "no", "do", "me"}


def detect_lang(text, default="en"):
    toks = [t.replace("’", "'") for t in re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)?", text.lower())]
    pt = sum(t in PT_WORDS for t in toks) + sum(bool(re.search("[ãõçáéíóúâêô]", t)) for t in toks)
    if re.search(r"R\$\s?\d", text):
        pt += 1
    en = sum(t in EN_WORDS for t in toks)
    return "pt" if pt > en else "en" if en > pt else default


def words(text):
    """'R$ 18.000' é uma palavra só, como '$18,000' na versão em inglês."""
    text = re.sub(r"(?<=\d)[.,](?=\d)", "", text)
    text = re.sub(r"R\$\s+(?=\d)", "R$", text)
    return [w for w in WORD_RE.findall(text) if re.search(r"\w|[$%]", w)]


def weak_opener(low):
    for weak in WEAK_OPENERS:
        parts = weak.split()
        if low[:len(parts)] == parts:
            return weak
    return None


PACK = SimpleNamespace(
    lang="pt", spoken=SPOKEN_NUMBERS, money=MONEY_WORDS, stakes=STAKES, imperatives=IMPERATIVES,
    number=NUMBER_RE, proper=PROPER_RE, price=PRICE_RE, viewer=VIEWER_RE, first=FIRST_RE,
    words=words, weak=weak_opener,
    dealbreakers=[
        (BEG, "Pede para não rolar a tela. Pedir atenção prova que você ainda não a mereceu."),
        (PREAMBLE, "Preâmbulo de vídeo. Apague e abra pela entrega."),
        (GREETING, "Saudação. Ninguém veio ao feed para ser cumprimentado."),
    ])
