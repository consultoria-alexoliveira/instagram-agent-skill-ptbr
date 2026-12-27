---
name: ig-carousel
description: >-
  Monta um carrossel de Instagram: a capa que faz a pessoa deslizar, o texto de
  cada slide e os arquivos 1080x1350 para subir. Use quando o usuário disser
  "carrossel para o Instagram", "slides", "post de arrastar", "transforma isso
  em carrossel", ou tiver uma ideia em lista ou em etapas que morreria como
  imagem única.
---

# ig-carousel

Carrossel é o formato que mais segura as pessoas na grade, porque deslizar é uma
interação e rolar a tela não é. Ele também ganha uma segunda chance: o Instagram
pode mostrar o carrossel de novo, começando por um slide mais adiante, para quem
não interagiu na primeira vez. Por isso o slide dois também precisa se sustentar
sozinho.

O formato premia uma ideia dividida em etapas. E castiga uma legenda cortada em
pedaços.

## Quando usar no lugar de um Reel

Use carrossel quando a ideia tem **sequência e precisa ser relida**: etapas, um
método com partes, um antes e depois, uma lista que vale a captura de tela. Use
Reel quando a ideia tem movimento, um rosto ou um resultado que precisa ser visto
acontecendo.

Se a ideia é uma afirmação só, não é nenhum dos dois. Passe para o `/ig-reel` e
diga isso.

## Estrutura

De 6 a 10 slides. O máximo é 20, e 20 quase sempre é um livro que ninguém
termina. Com menos de 5, a pessoa nem começa a deslizar.

```
1         CAPA      o gancho. 6 palavras ou menos, num tamanho legível na
                    miniatura da grade. Uma linha de promessa embaixo.
2         O QUE ESTÁ EM JOGO   por que isso importa, em uma frase. Este slide
                    também é uma segunda capa, então não pode ser preparação.
3 a N     UMA IDEIA POR SLIDE. Um título de 3 a 7 palavras e no máximo 25
                    palavras abaixo. Se precisa de um parágrafo, são dois slides.
N+1       RESUMO    tudo em lista. É o slide da captura de tela.
ÚLTIMO    CHAMADA   uma ação. Salvar, comentar uma palavra ou seguir. Uma.
```

## Regras do texto dos slides

- **A capa é 80% do resultado.** Seis palavras. Grandes. Nada salva uma capa que
  ninguém desliza.
- **Desenhe pensando no corte da grade.** A grade do perfil corta em um retângulo
  mais alto que largo, e a proporção exata já mudou mais de uma vez. Monte em
  1080x1350 e deixe o texto da capa bem no centro, a pelo menos 120 pixels de
  cada borda, e o corte deixa de importar.
- **Numere os slides** (3/8). Mais gente termina quando dá para ver o fim.
- **Nenhum slide é um parágrafo.** Se não cabe em 25 palavras, divida.
- **O slide de resumo é o que as pessoas fotografam e enviam.** Envio é o sinal
  mais forte que existe. Faça com que se sustente sozinho, legível sem contexto.
- **O @ em todos os slides**, pequeno, no canto de baixo. Capturas de tela
  circulam sem você.
- **Texto alternativo, no mínimo na capa.** Leitores de tela leem, e o Instagram
  também.

## Como montar os arquivos

O Instagram pede 1080x1350 (4:5), JPEG ou PNG, até 20 itens. Monte em HTML e
imprima cada slide:

```bash
# uma <section> por slide, 1080x1350, page-break-after: always
# depois Chrome headless --print-to-pdf, ou qualquer HTML para imagem que você já use
```

Escreva o HTML com `width:1080px; height:1350px`, uma única cor de destaque e
letra de no mínimo 32px, porque isso é lido no celular, a um terço do tamanho
real. Se o projeto tiver uma skill de marca ou um design system, use, e não
invente uma paleta.

## Saída

Primeiro o texto slide a slide, em lista numerada que o usuário lê em dez
segundos e edita antes de qualquer arte. Depois a **legenda**, que num carrossel
é a Função B do `/ig-caption`: aqui a legenda trabalha, porque a capa já gastou
suas seis palavras.

Passe os dois pelo `/ig-human`. Só monte os arquivos depois que o usuário aprovar
o texto.

```
CARROSSEL  ·  8 slides

1  CAPA    A CLÁUSULA DE R$ 18.000
           Uma linha que hoje ponho em todo contrato.
2  EM JOGO Aprovaram o trabalho. Nove dias depois pediram o dinheiro de volta.
3          O QUE ELA DIZ
           Pagamento na entrega, não na aprovação.
...
7  RESUMO  As quatro linhas, em ordem.
8  CHAMADA Comente CONTRATO e eu mando a cláusula completa.

Legenda: Função B, gancho na linha 1, um pedido, 3 hashtags.
```

Nada é enviado ao Instagram. Quem posta é o usuário.
