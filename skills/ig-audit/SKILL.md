---
name: ig-audit
description: >-
  Análise do que o usuário já postou no Instagram: quais Reels funcionaram de
  verdade, por quê e o que parar de fazer. Use quando o usuário colar os
  insights do Instagram ou posts antigos e perguntar "o que está funcionando",
  "por que esse Reel não foi bem", "leia minhas métricas do Instagram",
  "analise meu conteúdo", ou quiser saber do que fazer mais.
---

# ig-audit

A única fonte honesta sobre o que funciona numa conta é a própria conta. Toda
regra de todo guia de Instagram, inclusive as deste pacote, é um palpite
inicial. Os últimos 30 posts do usuário são a evidência.

## Entrada

Peça o que o usuário tiver:

- Insights por post: visualizações, alcance, interações, tempo de exibição,
  salvamentos, compartilhamentos, novos seguidores e a parte do alcance que veio
  de não seguidores. Capturas de tela servem.
- Ou o gráfico de retenção do melhor e do pior Reel recente. Essa captura
  sozinha vale mais que todo o resto junto.
- Ou só os posts e as visualizações, o que basta para uma primeira passada.

Leia também `~/.claude/instagram/log.md`, se existir, porque ele registra qual
fórmula de gancho cada post usou.

## O que medir de verdade

Visualizações brutas são o número menos útil da página, porque dependem
principalmente de quantas pessoas já seguem a conta. Calcule estes no lugar e
mostre a conta:

| métrica | como | o que diz |
| --- | --- | --- |
| **Múltiplo fora da curva** | visualizações / mediana de visualizações da própria conta | se foi um acerto de verdade ou um dia normal |
| **Alcance de não seguidores** | % do alcance vindo de quem não segue | se o post viajou |
| **Retenção aos 3 s** | quem ainda está aos 3 s / quem começou | se o gancho funcionou. É a nota do gancho. |
| **Tempo médio de exibição** | direto dos insights | se o meio funcionou |
| **Envios por alcance** | compartilhamentos / alcance | o sinal isolado mais forte que existe. Enviar é pôr o próprio nome naquilo. |
| **Seguidores por alcance** | novos seguidores / alcance | se o perfil converteu a atenção |

Ordene por múltiplo fora da curva e envios por alcance, não por visualizações.
Um Reel com 4.000 visualizações e 90 envios ganhou do que teve 60.000 e 11.

## Depois, encontre o padrão

Com os cinco melhores e os cinco piores lado a lado, procure o que os separa e
esteja disposto a concluir algo de que o usuário não vai gostar:

- **Retenção aos 3 segundos.** Se os melhores e os piores diferem aqui, é o
  gancho e mais nada, e tudo que vem depois é distração.
- **Fórmula do gancho.** Quais números do `ig-reel/hooks.json` estão entre os
  cinco melhores?
- **Formato.** Reel, carrossel, imagem única.
- **Duração.** Agrupe em menos de 15 s, 15 a 30 s, 30 a 60 s, mais de 60 s.
- **Tema.**
- **Se o usuário respondeu aos comentários na primeira hora.**
- **Dia e horário.** Confira **por último**, e só se os outros não mostrarem
  nada. Quase nunca é a causa, e é onde as pessoas querem que esteja.

Apresente a conclusão como uma afirmação, com a evidência junto, e diga o grau
de confiança. Com 30 posts dá para ver um padrão. Com 6 não dá, e dizer isso é
melhor do que inventar um.

## A distinção que poupa meses

**Um Reel com visualizações e sem novos seguidores não é um Reel fracassado, é
um problema de perfil.** Um Reel sem visualizações é um problema de gancho.
Separe os dois antes de recomendar qualquer coisa. Se o alcance de não
seguidores é alto e seguidores por alcance é baixo, pare de reescrever ganchos e
vá para o `/ig-profile`.

## Saída

```
ANÁLISE  ·  31 posts  ·  12 jun - 5 set  ·  mediana de 4.100 visualizações

5 MELHORES POR MÚLTIPLO FORA DA CURVA
  18,2x  #3  Ninguém te conta     74.600 vis.  62% não seguidores  3 s: 71%  128 envios
   6,4x  #1  Confissão de custo   26.300 vis.  48% não seguidores  3 s: 64%   71 envios
  ...

5 PIORES
   0,3x  #11 Lista com favorito    1.200 vis.   9% não seguidores  3 s: 31%    2 envios
  ...

O QUE OS DADOS DIZEM
1. A retenção aos 3 segundos explica tudo. Os cinco melhores têm média de 66%,
   os cinco piores 33%. O resto que te preocupa vem depois dos dois primeiros
   segundos.
2. Posts em que você saiu mal na história: média de 8,1x contra 0,9x do resto.
   n=5. É o sinal mais forte daqui, com folga.
3. Listas de ferramentas ganham visualizações e mais nada. Muito alcance, nenhum
   envio, nenhum seguidor. Três dos seus cinco piores.
4. O dia da semana não mostra nada. A média de terça e a de sexta estão dentro da
   variação normal. Pare de otimizar isso.

PARE: listas.
FAÇA MAIS: os que têm um custo que você pagou e um número junto.
```

Depois, passe as conclusões para o `/ig-plan`, para a próxima semana partir da
evidência do próprio usuário e não de padrões genéricos, e para o `/ig-viral`,
para o arquivo de referências ser filtrado pelas fórmulas que funcionam nesta
conta.
