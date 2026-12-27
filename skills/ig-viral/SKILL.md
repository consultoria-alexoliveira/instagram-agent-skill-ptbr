---
name: ig-viral
description: >-
  Procura os Reels que estão funcionando agora na área do usuário, classifica pelo
  quanto cada um superou a própria conta, dá nome à fórmula de gancho de cada um e
  transforma isso num arquivo de referências para gravar. Use quando o usuário
  disser "acha vídeos virais", "o que está funcionando agora", "o que estão
  postando na minha área", "faz engenharia reversa dessa conta", "monta um arquivo
  de referências", "por que esse Reel está bombando", ou perguntar o que gravar em
  seguida sem ter evidência para responder.
---

# ig-viral

A skill de pesquisa. Todo o resto do pacote escreve; esta vai lá e olha. Rode todo mês, não todo
dia. Uma fórmula dura uma temporada.

Há uma ferramenta nesta pasta e ela roda:

```bash
python -X utf8 swipe.py coletados.tsv --out ~/.claude/instagram/swipe.md
```

O programa dá nome às fórmulas e nota aos ganchos em português e em inglês, linha por linha. As
expressões ficam no `ig-reel/hooks.json` (`match_pt` e `match`). Nas capas
brasileiras testadas, a maioria ficou "sem classificação" e a nota não acompanhou as visualizações: em
português, guie-se pelo múltiplo da conta e leia os "sem classificação" à mão.

## A ideia que faz isso valer a pena

**Visualizações brutas não são evidência.** Uma conta com dois milhões de seguidores que faz 400.000
visualizações teve uma terça-feira calma. Uma conta com quatro mil seguidores que faz 400.000
encontrou alguma coisa, e essa coisa dá para copiar.

Então tudo aqui é ordenado pelo **múltiplo fora da curva**: visualizações divididas pela mediana
recente da própria conta. Acima de 3x é um sinal. Abaixo de 1,5x é um dia normal daquela conta e não
ensina nada, por maior que o número pareça.

Colete contas de **até umas 10 vezes o tamanho do usuário**. Uma fórmula que funciona com 2 milhões de
seguidores muitas vezes funciona porque há 2 milhões de seguidores.

## Passo 1: escolha as contas

Peça ao usuário de 6 a 12 contas, ou proponha e peça aprovação:

- **4 diretas**: mesma área, mesma oferta, um pouco à frente.
- **4 vizinhas**: outra área, mesmo público. É daí que se pegam formatos emprestados antes que alguém
  da área os tenha.
- **De 2 a 4 gigantes**: contas bem maiores, só pelo formato, nunca pelo ritmo ou pelo tom.

Peça também que abra os próprios **Salvos**. É a fonte mais rápida e mais relevante que existe, e já
vem filtrada pelo gosto dele.

## Passo 2: vá olhar

Use a ferramenta de navegação que esta sessão tiver: um navegador interno, uma extensão ligada ao Chrome
do usuário ou uma ferramenta de uso do computador. Não existe API para isso e nem precisa, porque o
volume é pequeno o bastante para ler.

**Regras inegociáveis:**

- **Nunca entre no Instagram pelo usuário e nunca peça senha.** Se uma página pede login, quem já está
  logado é o usuário. Conduza o navegador com ele presente, ou peça que cole.
- **Isto é ler, não extrair.** Dez contas, uma dúzia de Reels de cada, em velocidade humana. Coleta
  automática em volume viola os Termos de Uso do Instagram e leva a bloqueio de ações. Não construa um
  robô de coleta, não use serviço de extração e não deixe isso repetindo em segundo plano.
- **Copie a fórmula, nunca o vídeo.** O formato do gancho, a estrutura, a duração, o padrão de cortes.
  Não o roteiro, não a voz, não a edição. Atribua cada linha do arquivo à conta de onde veio.

**O que registrar de cada Reel**, nas palavras do criador:

| campo | observações |
| --- | --- |
| conta | o @ |
| seguidores | do perfil |
| mediana | olhe os últimos 12 Reels e pegue a visualização do meio |
| visualizações | deste Reel |
| gancho | a primeira linha, falada ou na tela, ao pé da letra, com os erros de português |
| na tela | o primeiro cartão de texto, se for diferente |
| duração | segundos |
| pedido | o que pediram no fim |

A mediana é a importante. Sem ela você volta a ordenar por número de seguidores, que é exatamente o que
esta skill existe para impedir.

**Quando o Instagram não mostrar o suficiente:** a mesma gramática de gancho vale no YouTube Shorts, em
que visualizações e transcrições são públicas e não há login. É uma segunda fonte legítima, e o gancho
falado é mais fácil de pegar. Exige o programa `yt-dlp` instalado; se não estiver, pergunte ao usuário
antes de instalar:

```bash
# visualizações dos Shorts de um canal
python -X utf8 -m yt_dlp --flat-playlist --playlist-end 40 -J \
  "https://www.youtube.com/@CANAL/shorts" > canal.json

# a primeira fala de um Short, pelas legendas automáticas
python -X utf8 -m yt_dlp --skip-download --write-auto-subs --sub-langs "pt.*,en.*" \
  --sub-format json3 -o gancho "https://www.youtube.com/watch?v=ID_DO_VIDEO"
```

Pegue toda palavra da legenda com tempo abaixo de 3,0 segundos. Esse é o gancho como foi dito, não como
foi escrito.

## Passo 3: classifique

Preencha um arquivo separado por tabulação, com uma linha de cabeçalho, e rode o script. Os nomes das
colunas ficam em inglês, porque é assim que o programa as reconhece (`account` = conta, `followers` =
seguidores, `median` = mediana, `views` = visualizações, `hook` = gancho):

```
account	followers	median	views	hook
@alguem	48000	11000	412000	ninguém te conta que seus 30 primeiros Reels vão flopar
```

```bash
python -X utf8 swipe.py coletados.tsv --out ~/.claude/instagram/swipe.md
```

Ele calcula o múltiplo fora da curva, dá nome à fórmula com as mesmas 26 fórmulas do `/ig-reel`, dá nota
a cada gancho com o `hookscore.py` e mostra o que separa o terço de cima do terço de baixo.

## Passo 4: diga o que significa, com cuidado

Relate três coisas e nada mais:

1. **Quais fórmulas aparecem mais** no terço de cima, com contagens. Duas fórmulas aparecendo quatro vezes
   cada em seis contas é um achado. Uma aparecendo duas vezes não é.
2. **O que o terço de cima tem em comum na estrutura** e o de baixo não tem: tamanho do gancho, se a
   entrega é visual, se o primeiro quadro se move, onde fica o pedido.
3. **As linhas sem classificação.** Todo gancho que o programa não soube nomear é ruído ou uma fórmula que
   ainda não está no `hooks.json`. Leia à mão. É a coluna mais valiosa da saída, e é por isso que o script
   mostra a contagem.

Depois diga o tamanho da amostra e a confiança em palavras simples. Quarenta Reels em seis contas
sustentam uma afirmação. Doze não, e dizer isso é a diferença entre pesquisa e horóscopo.

## Passo 5: transforme em algo para gravar

Para as três melhores fórmulas, escreva **a versão do usuário**: a história dele, o número dele, no formato
que está funcionando. Passe cada uma para o `/ig-reel` já com o número da fórmula escolhido.

Nunca devolva "faz um Reel igual a este". Devolva uma linha de gancho que ele possa dizer amanhã.

## Saída

```
REFERÊNCIAS  ·  38 Reels  ·  7 contas  ·  base: mediana da conta

FORA DA CURVA (acima de 3x)
  38,4x  gancho 86  #3  Ninguém te conta   @conta_a    412.000  (mediana 10.700)
  11,2x  gancho 79  #9  Pode roubar        @conta_c    180.000  (mediana 16.100)
  ...

O QUE APARECE MAIS
  #3 Ninguém te conta    x5 no terço de cima, 0 no de baixo
  #2 Ordem negativa      x4
  tamanho mediano        8 palavras em cima, 19 embaixo

SEM CLASSIFICAÇÃO (6)
  Duas têm o mesmo formato, que não está no hooks.json: um gancho que abre com o
  comentário de outra pessoa lido em voz alta. Vale acrescentar.

A SUA VERSÃO
  #3  "Ninguém te conta que as 20 primeiras propostas são para perder."
  ...
```

Grave o arquivo em `~/.claude/instagram/swipe.md`. O `/ig-reel` e o `/ig-plan` o leem, e a ideia é essa:
depois que isto roda uma vez, o resto do pacote trabalha com a evidência do próprio usuário, e não com
padrões genéricos.

Esta skill não publica, não segue, não curte e não manda mensagem. Ela lê.
