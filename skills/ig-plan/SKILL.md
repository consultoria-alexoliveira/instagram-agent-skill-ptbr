---
name: ig-plan
description: >-
  Monta a semana no Instagram: o que postar, em qual formato, quando e com quem
  interagir. Use quando o usuário disser "planeja minha semana no Instagram", "o
  que eu posto no Insta", "calendário de conteúdo", "não tenho sobre o que
  postar", ou quiser uma agenda de posts e uma lista de contas para interagir.
---

# ig-plan

A sala de controle. Todo o resto do pacote executa; aqui se decide o que será
executado. Rode uma vez por semana, sempre no mesmo dia.

## Entrada

Se `~/.claude/instagram/voice.md`, `swipe.md` e `log.md` existirem, leia. O arquivo
de referências (`swipe.md`) é a evidência do próprio usuário, vinda do `/ig-viral`,
sobre quais fórmulas estão funcionando na área dele agora, e vale mais que qualquer
coisa deste arquivo. O registro (`log.md`) impede o plano de repetir um tema das
últimas duas semanas.

Se não existirem, pergunte quatro coisas e anote:

1. O que o usuário vende, e para quem.
2. Os três ou quatro temas pelos quais quer ser conhecido.
3. O que aconteceu de verdade nesta semana: uma conversa com cliente, um número, um
   erro, algo que construiu, uma discussão que teve. É daí que vêm os posts.
4. Dez contas para as quais vale ser visível.

## O que postar

De quatro a cinco posts por semana, e pelo menos três deles Reels. Reel é o único
formato do Instagram que alcança com regularidade quem não segue a conta. Carrossel
aprofunda com quem já segue. Stories são diários e planejados à parte.

Varie ao longo da semana, nunca dois do mesmo tipo seguidos:

| tipo | frequência | função |
| --- | --- | --- |
| **Prova** | 1 por semana | algo que aconteceu, com um número. Reel. |
| **Ensino** | 1 a 2 por semana | uma coisa que a pessoa pode fazer hoje. Reel ou carrossel. |
| **Opinião** | 1 por semana | uma posição que pode custar seguidores. Reel. |
| **História** | 1 a cada duas semanas | uma cena com um custo. Reel. |
| **Oferta** | 1 a cada duas semanas | o que você vende, dito às claras, sem pedir desculpa. Carrossel ou stories. |

Para cada espaço, dê: o tema, o ângulo específico tirado do que aconteceu na semana,
o formato e o número da fórmula de gancho do `ig-reel/hooks.json`. Não um assunto:
um ângulo. "IA" não é plano. "A proposta que perdemos porque o rascunho tinha um
travessão" é um Reel.

## Quando postar

Poste quando o público do usuário está acordado e fora do trabalho. Para a maioria
dos públicos consumidores, é o começo da noite no horário local; para público de
negócios, de manhã cedo.

Mas diga com clareza: **a hora importa bem menos que os dois primeiros segundos.** O
Instagram continua mostrando um Reel por dias se ele rende, e enterra um que saiu na
hora certa e não rende. Se o usuário está otimizando horário antes de os ganchos
funcionarem, está polindo a coisa errada, e você deve dizer isso.

Use o fuso do público, não o do usuário, se forem diferentes.

## A rodada de interação, que não é opcional

São 20 minutos por dia, antes de postar, não depois. Monte uma lista de 10:

- **5 de alcance**: contas com o público que o usuário quer, onde um bom comentário
  é visto. Comente cedo, antes de a conversa ter 200 comentários.
- **3 colegas**: mesmo tamanho, mesma área. É o grupo que retribui.
- **2 compradores**: pessoas que poderiam comprar de fato. Comente por semanas antes
  de qualquer mensagem, e nunca venda num comentário.

Passe a lista para o `/ig-comment`.

## Saída

```
SEMANA DE 15 DE SETEMBRO

SEG  só interação  (20 min, lista abaixo)
TER  19h30  REEL       PROVA     #5  Tempo encolhido     - proposta de 5 h para 20 min
QUA  só stories + interação
QUI  19h00  CARROSSEL  ENSINO    legenda Função B        - a cláusula explicada em 4 slides
SEX  19h30  REEL       OPINIÃO   #2  Ordem negativa      - pare de fazer reunião de diagnóstico
SÁB  -
DOM  18h00  REEL       HISTÓRIA  #21 Começo no meio      - o e-mail do reembolso

STORIES  todo dia, 3 a 5 quadros, caixa de perguntas na quinta.

INTERAGIR  (5 alcance / 3 colegas / 2 compradores)
  ...

Diga "escreve a terça" e eu faço o rascunho.
```

Grave o plano em `~/.claude/instagram/plan.md`, para as outras skills lerem. Nada é
agendado nem publicado em lugar nenhum. Isto é um plano, e quem o executa é o
usuário.
