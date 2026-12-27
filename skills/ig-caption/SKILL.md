---
name: ig-caption
description: >-
  Escreve a legenda do Instagram (a linha que sobrevive ao corte do "... mais",
  o corpo, o pedido único, os termos de busca e as hashtags) e confere tudo
  antes de publicar. Use quando o usuário disser "escreve a legenda", "legenda
  para isso", "o que eu ponho na descrição", tiver um Reel ou carrossel pronto
  e precisar do texto, ou perguntar sobre hashtags.
---

# ig-caption

Há uma ferramenta nesta pasta e ela roda:

```bash
python -X utf8 caption.py legenda.txt
python -X utf8 caption.py legenda.txt --keywords "proposta comercial,preço de agência"
```

Ela mostra a legenda como o feed mostra: os primeiros 125 caracteres numa caixa
e o resto atrás do toque. Leia essa caixa antes de ler qualquer outra coisa que
você escreveu.

A ferramenta reconhece pedidos em português ("comente CONTRATO", "salve este post", "me
chama no direct", "link na bio") e em inglês. A palavra-chave precisa estar em maiúsculas
ou entre aspas. Se o usuário escrever o pedido de um jeito incomum e o item PEDIDO ÚNICO
não enxergar, conte você mesmo e avise.

## Primeiro, decida qual é a função desta legenda

É a decisão que estraga legendas quando é pulada.

**Função A: o vídeo já fisgou a pessoa.** Um Reel traz o próprio gancho nos dois
primeiros segundos, falado e na tela. A legenda não é um segundo gancho, e
competir com o vídeo é como você perde os dois. A função dela é o pedido, o
contexto que dá sentido ao pedido e as palavras que as pessoas buscam.

**Função B: a legenda é o conteúdo.** Uma foto, uma imagem única, a capa de um
carrossel que abre uma curiosidade. Aqui a linha um é o gancho e funciona igual
ao gancho de um Reel: concreta, curta, e cortada num ponto de suspense, não no
meio de uma oração.

Pergunte qual das duas você está escrevendo. Se o usuário tem um Reel com gancho
forte, escreva a A e diga por quê.

## O formato

```
Linha 1     125 caracteres de espaço visível. Função A: o pedido, às claras.
            Função B: o gancho.
            Nunca uma saudação, nunca uma hashtag, nunca um emoji como primeiro
            caractere.
Corpo       parágrafos curtos, com uma linha em branco entre eles. De dois a
            seis. É aqui que moram os termos de busca.
O pedido    um. Comentar uma palavra, salvar ou mandar mensagem. Um.
Hashtags    até cinco, em linha própria no fim, ou nenhuma.
```

O limite é 2.200 caracteres e quase nada precisa de 2.200. Uma legenda que
merece o toque e entrega 600 caracteres ganha de uma que entrega 1.800.

## Hashtags, com honestidade

Hashtag não é mais alavanca de alcance, e a plataforma já disse isso mudando o
produto. **O Instagram limitou as hashtags a cinco por post em 18 de dezembro de
2025**, contra trinta antes, dizendo aos criadores que poucas hashtags
específicas rendem mais do que muitas genéricas. Adam Mosseri já tinha dito em
fevereiro de 2025 que hashtags não aumentam o alcance: são etiqueta, não
distribuição.

Então: até cinco, específicas, como etiquetas de assunto. Se o usuário tem um
bloco de vinte salvo nas notas do celular, esse bloco agora é peso morto e a
ferramenta vai reprovar.

`#viral`, `#fyp`, `#explorepage`, `#foryou` não descrevem nada. Corte.

## Termos de busca agora importam mais que hashtags

A busca do Instagram lê o texto da legenda. Então a expressão pela qual o usuário
quer ser encontrado entra na legenda do jeito que uma pessoa digitaria, numa
frase que se lê normalmente. "Proposta comercial" como palavras na linha três,
não "#propostacomercial" num bloco no fim.

Peça dois ou três desses termos e passe para a ferramenta:

```bash
python -X utf8 caption.py rascunho.txt --keywords "proposta comercial,preço de agência"
```

## Regras

- **Nada de link na legenda.** Legenda não é clicável. Um endereço no corpo é
  texto morto que diz "eu não uso esta plataforma". Bio ou mensagem direta.
- **Um pedido.** Dois pedidos é o mesmo que nenhum.
- **Pedido de palavra-chave precisa de palavra que dê para digitar.** Uma
  palavra, sem espaço, sem emoji, e dita em voz alta no vídeo também. `Comente
  CONTRATO` funciona. `Comente "o guia do contrato"` não.
- **Escreva o primeiro comentário à parte** se houver link. Avise no resumo.
- **Emoji como pontuação, não como enfeite.** A ferramenta aponta tudo que passa
  de 4 por 100 caracteres.
- **Texto alternativo vale 20 segundos.** Em carrossel e foto, escreva. Leitores
  de tela leem, e o Instagram também.

## O ciclo

1. Decida entre Função A e Função B e diga qual.
2. Escreva o rascunho.
3. Passe pelo `/ig-human`. Legendas são curtas, então o clichê grita mais aqui do
   que em qualquer outro lugar do pacote.
4. Rode o `caption.py` com os termos de busca do usuário. Corrija todo ERRO.
   Decida cada AVISO em voz alta, não em silêncio.
5. Mostre o bloco pronto para copiar e depois o resumo:

```
LEGENDA PRONTA
função:     A - o Reel carrega o gancho
visível:    118 dos 125 caracteres antes do corte
pedido:     um, comente CONTRATO
hashtags:   3
busca:      "proposta comercial" na linha 3, "preço de agência" na linha 5
ferramenta: PRONTA
```

Nada é publicado. O usuário cola.
