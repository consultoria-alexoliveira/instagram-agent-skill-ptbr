---
name: ig-human
description: >-
  Tira a marca de máquina de rascunhos para o Instagram (travessões, clichês de
  IA, caracteres invisíveis) e dá uma nota em cinco critérios antes de publicar.
  Use sempre que um texto de Instagram precisar soar humano, quando o usuário
  disser "humaniza essa legenda", "isso parece IA?", "tira os travessões",
  "isso está com cara de ChatGPT", ou antes de mostrar ao usuário qualquer
  legenda, roteiro, comentário, resposta ou mensagem de Instagram.
---

# ig-human

Duas ferramentas ficam nesta pasta e as duas rodam de verdade. Use-as. Não avalie
no olho.

```bash
python -X utf8 humanize.py rascunho.txt --report    # limpa e mostra o que mudou
python -X utf8 detect.py rascunho.txt               # dá a nota, cinco critérios
python -X utf8 detect.py antes.txt depois.txt       # compara as duas versões
```

## Texto em português: use os scripts da li-human

Os scripts **desta pasta são só para textos em inglês**: a lista troca palavras por
palavras em inglês ("crucial" vira "important") e a nota procura pronomes e
contrações do inglês. Para texto em português, rode os mesmos comandos com os
scripts da pasta vizinha `../li-human/`, que têm lista e nota em português. Depois
confira à mão os clichês de Instagram, que aquela lista não cobre: "pare de rolar",
"no vídeo de hoje", "assista até o final", "segue para mais", "marca alguém que
precisa ver isso", "você não vai acreditar", "corre que". Se a pasta `../li-human/`
não existir, limpe à mão e diga que não houve nota.

## Por que isso importa mais no Instagram do que parece

Legendas são curtas e roteiros são ditos em voz alta. Uma linha com cara de texto
escrito, numa legenda de 600 caracteres, é uma parte maior do todo do que a mesma
linha num artigo, e uma narração que ninguém diria naturalmente fica óbvia na
primeira gravação. O problema aqui não é um detector marcar o post. É a pessoa
passar direto por algo que parece marca, ou o criador tropeçar no próprio roteiro.

## O que é corrigido sozinho

**1. Caracteres invisíveis.** Espaços e conectores de largura zero, hífens
opcionais, marcas de ordem de bytes, caracteres de etiqueta Unicode, separadores
invisíveis, espaços fixos e estreitos. Um teclado não produz isso. Eles sobrevivem
ao copiar e colar e não aparecem em nenhum editor. O `humanize.py` apaga ou troca
por espaço comum todos eles, inclusive os que não conhece pelo nome.

**2. Tipografia.** Travessão vira vírgula, meia-risca vira hífen, aspas curvas
viram retas, reticências viram três pontos, marcador vira hífen. Depois a pontuação
dobrada que sobra é limpa.

**3. Os clichês em inglês.** O `slop.json` tem 154 palavras e frases prontas, com
trocas em inglês simples. O último bloco de cada lista é específico de Instagram:
"stop scrolling", "in today's video", "follow for more", "tag someone who needs
this". Preserva maiúsculas e não mexe em links. É para editar: se o usuário tem uma
palavra que sempre usa e a lista tira, remova do arquivo.

## O que NÃO é corrigido sozinho

Estruturas típicas de IA são **apontadas, não reescritas**, porque mudar o formato
de uma frase pede julgamento:

- "Não é só X, é Y" e "não só X, mas também Y"
- Listas de três
- Pergunta retórica sozinha na linha: "O resultado?"
- O preâmbulo de vídeo: "neste vídeo vou te mostrar"
- Listas com emoji como marcador
- Três ou mais palavras seguidas em maiúsculas
- Paredão de hashtags
- Isca automática: "segue para mais", "marca alguém que", "curte se"

Essa lista é trabalho seu. Reescreva à mão cada linha apontada, mantendo o sentido,
e rode o `detect.py` de novo. É isso que leva a nota de REVISAR para APROVADO, e é a
parte que um script não faz.

## Os cinco critérios

O `detect.py` dá nota de 0 a 100 em cinco sinais; quanto maior, mais humano:

| critério | o que mede | como a máquina escreve |
| --- | --- | --- |
| RITMO | variação do tamanho das frases | todas as frases do mesmo tamanho |
| CONCRETUDE | números, nomes e marcas concretas por 100 palavras | substantivos abstratos, sem números |
| CLICHÊS | itens da lista por 100 palavras | vocabulário pronto |
| MARCAS DE IA | invisíveis, travessões e aspas curvas por mil caracteres | tipografia perfeita |
| VOZ | contrações, pessoa e estruturas de IA | impessoal, suspense ensaiado |

A nota final usa 60% da média e 40% do **critério mais fraco**, porque um sinal
basta. APROVADO exige 70 ou mais no geral e nenhum critério abaixo de 55.

## Diga isto com honestidade

São cinco estimativas locais, inspiradas nos sinais que os detectores públicos usam.
Rodam só no computador do usuário e nada é enviado. **Não** são GPTZero,
Originality, Copyleaks, Winston nem Turnitin, não chamam esses serviços e não
prometem o resultado deles. Corrigir o que elas medem costuma melhorar aqueles
números, porque medem as mesmas coisas. A afirmação é essa. Não faça uma maior em
nome do usuário e não diga que o texto dele é indetectável.

## Ordem de trabalho

1. `python -X utf8 humanize.py rascunho.txt -o limpo.txt --report`
2. Leia as estruturas apontadas. Reescreva essas linhas você mesmo.
3. `python -X utf8 detect.py rascunho.txt limpo.txt` para mostrar o antes e o
   depois.
4. Se não der APROVADO, corrija o ponto mais fraco indicado na saída e repita. Duas
   rodadas é normal. Cinco significa que o rascunho foi escrito por fórmula, e a
   solução é outro rascunho, não mais passadas.
5. Mostre ao usuário o texto limpo e a nota. Nunca só a nota.
