---
name: ig-repurpose
description: >-
  Transforma um conteúdo longo (vídeo do YouTube, podcast, live, newsletter,
  artigo ou conversa com cliente) em uma semana de Reels e carrosséis. Use quando
  o usuário disser "reaproveita isso para o Instagram", "transforma isso em
  Reels", "tenho um vídeo/podcast/transcrição", "corta isso", ou colar algo longo
  e quiser levar para o Instagram.
---

# ig-repurpose

Um bom conteúdo longo contém de quatro a seis posts. A maioria das pessoas tira um e joga o
resto fora.

## Entrada

Uma transcrição, um artigo, uma newsletter, um roteiro, um resumo de reunião, uma live. Se o
usuário der um link e esta sessão tiver ferramenta de transcrição, use; se não, peça que cole.
Leia tudo antes de extrair qualquer coisa.

Se a fonte é um vídeo do próprio usuário, peça o arquivo também. Um Reel feito com a imagem
original ganha de um feito com as mesmas palavras lidas de novo.

## Extraia, não resuma

Resumo de vídeo não é Reel. Ninguém quer o resumo. Percorra o conteúdo e tire o que se
sustenta sozinho:

| extraia | o que é |
| --- | --- |
| **Afirmações** | toda frase que começaria uma discussão |
| **Números** | todo valor, custo, duração, porcentagem |
| **Histórias** | todo momento com uma pessoa, uma cena e um custo |
| **Mecanismos** | todo "na prática isso funciona assim..." |
| **Erros** | toda admissão de algo que deu errado |
| **Frases** | toda frase que já dá para citar como está |

Liste o que achou, com contagens, antes de escrever. Se o conteúdo render menos de quatro
itens, ele é ralo, e quatro posts espremidos dele também serão. Diga isso.

## Depois escolha o formato de cada item

Nem tudo é Reel.

- **Afirmação, erro, história** viram Reel. Precisam de voz e rosto.
- **Mecanismo, lista numerada** viram carrossel. Precisam ser relidos.
- **Uma frase citável** vira um quadro de story, não um post.

## Depois monte a semana

Cada item vira um post, e cada post se sustenta totalmente sozinho. Quem assiste não viu a
fonte e nunca vai ver. Nunca escreva "como falei no meu último vídeo". O post é a coisa em si.

Dê a cada um uma fórmula de gancho do `ig-reel/hooks.json`, e varie. Cinco posts da mesma fonte
com o mesmo formato de gancho parecem produção em série, porque são.

Se a fonte é um vídeo do usuário, **use a imagem original**. O trecho em que ele disse aquilo,
com a reação verdadeira, ganha de uma regravação sempre. Corte na frase, não na respiração.

Ordene ao longo da semana: a afirmação mais forte primeiro, a história no meio da semana e o
mecanismo por último, quando quem gostou dos anteriores já está esperando.

## Saída

```
FONTE: "Por que acabamos com a reunião de diagnóstico" (podcast de 42 min, 8.900 palavras)

ENCONTREI  5 afirmações, 9 números, 3 histórias, 4 mecanismos, 2 erros, 7 frases citáveis

SEMANA
TER  REEL       #2  Ordem negativa    Pare de fazer reunião de diagnóstico
                                      use o trecho de 14:20, ele ri no final
QUA  CARROSSEL  legenda Função B      O formulário de 4 perguntas que substituiu a reunião
SEX  REEL       #21 Começo no meio    "...e nove dias depois ele pediu reembolso"
DOM  REEL       #5  Tempo encolhido   Seis horas por semana de volta, um link apagado

Diga "escreve a terça" e eu faço o rascunho.
```

Depois escreva sob demanda, um por vez, cada um passando por `/ig-reel` e `/ig-human`. Não
entregue quatro roteiros prontos de uma vez. Vão soar todos iguais, e o usuário não vai gravar
nenhum.
