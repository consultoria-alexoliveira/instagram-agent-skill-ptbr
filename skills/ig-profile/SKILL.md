---
name: ig-profile
description: >-
  Dá uma nota de 0 a 100 ao perfil do Instagram em 12 critérios e reescreve as
  partes que perdem pontos: campo de nome, bio, link, destaques, três posts
  fixados e grade. Use quando o usuário disser "otimiza meu perfil do
  Instagram", "arruma minha bio", "dá uma nota para o meu Instagram", "por que
  as pessoas não me seguem", ou colar o perfil e perguntar o que ele transmite.
---

# ig-profile

Quase todo mundo otimiza a coisa errada aqui. O perfil não é uma vitrine que as
pessoas passeiam. É uma **tela de decisão**, aonde se chega vindo de um Reel, e ela
tem uns três segundos para responder a uma pergunta: tem mais disso aqui, e é para
mim?

## Entrada

Peça ao usuário que cole ou capture: o campo de nome, o @, a bio, para onde o link
leva, os nomes dos destaques, o que está fixado e as nove primeiras capas da grade.
Uma captura do topo do perfil com as duas primeiras linhas da grade basta para a
primeira passada.

Não entre no Instagram por ele.

## Dê a nota

Leia `rubric.json`, nesta pasta. Doze itens, 100 pontos, cada um com a descrição da
nota máxima e de como costuma falhar. Avalie todos, mostre a tabela, dê o total. Seja
honesto. A maioria dos perfis fica entre 30 e 50 na primeira passada, e nota generosa
não serve para nada.

```
NOTA DO PERFIL  38/100

  campo de nome      2/12   só o nome, nenhuma palavra que alguém busque
  bio, 1ª linha      3/12   três substantivos e um emoji de café
  três fixados       0/10   nada fixado
  destaques          2/8    "Aleatório", "Vida", "2023"
  leitura da grade   4/8    seis das nove capas são um rosto no meio da fala
  ...
```

## Depois reescreva, nesta ordem

Corrija do item que mais perdeu pontos para o que menos perdeu. Não reescreva tudo de
uma vez: o usuário precisa ir lá e mudar cada um.

**1. O campo de nome (30 caracteres).** A linha em negrito embaixo da foto, não o @.
É o campo que a busca do Instagram consulta, e a maioria das contas põe só um nome
nele. Formato que funciona: `{Nome} | {o que você faz, em palavras que as pessoas
buscam}`. Dê três opções.

**2. Primeira linha da bio.** Para quem é e o que muda. Não um cargo, não adjetivos,
não uma lista de identidades separada por barras. O resto dos 150 caracteres leva uma
prova ou uma oferta clara.

**3. Os três fixados.** Três espaços, três funções diferentes: a melhor prova, a
explicação mais clara da oferta, a melhor apresentação da pessoa. É a correção que
mais rende no perfil inteiro e leva quatro toques. Grade sem fixados mostra o que foi
postado por último, o que é cara ou coroa.

**4. Destaques.** De quatro a seis, com nomes das perguntas que um comprador faz:
Preços, Resultados, Como funciona, Sobre. Nada de "Aleatório". Apague o resto.

**5. O link.** Um destino que cumpre o que a bio acabou de prometer. São permitidos
cinco; dois já é um cardápio, e cardápio converte menos que uma porta.

**6. Capas da grade.** As nove primeiras em tamanho de miniatura. Capa de Reel se
escolhe, não se deixa no primeiro quadro que saiu. Quatro palavras na capa tornam a
grade legível num relance.

## Saída

A tabela de notas, depois os textos novos em blocos prontos para copiar, na ordem de
prioridade, cada um passado pelo `/ig-human`. No fim, dê a nota de novo e mostre a
diferença com honestidade. Se o texto novo chega a 84 e não a 98, diga 84, e diga do
que o resto precisa: em geral uma grade, um hábito de stories e um post fixado que
ainda não existe. Nada disso é texto.

Esta skill não salva nada no Instagram. O usuário edita cada campo.
