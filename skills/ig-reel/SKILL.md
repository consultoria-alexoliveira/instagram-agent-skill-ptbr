---
name: ig-reel
description: >-
  Escreve um Reel de Instagram a partir de uma ideia solta: opções de gancho
  tiradas de 26 fórmulas, o roteiro falado, o texto na tela e a minutagem de
  cada trecho, na voz do próprio usuário e com nota antes de gravar. Use sempre
  que o usuário quiser um Reel, um roteiro de vídeo curto, um gancho, uma
  narração, "faz um Reel sobre X", "o que eu falo nesse vídeo", ou estiver para
  gravar e ainda não tiver a primeira frase.
---

# ig-reel

Transforma uma ideia solta num Reel que alguém assiste até o fim.

Duas ferramentas ficam nesta pasta e as duas rodam de verdade. Use-as. Não avalie o
gancho no olho e não chute a duração.

```bash
python -X utf8 hookscore.py ganchos.txt              # classifica suas opções de gancho
python -X utf8 hookscore.py --hook "uma linha"       # dá nota a uma só
python -X utf8 beats.py roteiro.txt --target 30      # minutagem antes de gravar
```

As duas detectam português e inglês sozinhas (`--lang pt` ou `--lang en` força). As
regras em português ficam no `idioma.py` e são para editar. Elas seguem a mesma lógica
do inglês. Em dezembro de 2026 foram comparadas com 95 capas de Reels de 10 contas
brasileiras e a nota NÃO acompanhou as visualizações: 12 dos 20 Reels que passaram do
dobro do normal da conta tinham nota abaixo de 50. Use a nota para achar falhas no texto,
nunca como previsão nem para descartar uma boa ideia. O ritmo padrão é 165 palavras por minuto; ajuste com
`--wpm` depois de cronometrar o usuário lendo em voz alta.

## Antes de escrever

1. Leia `~/.claude/instagram/voice.md`, se existir. É o perfil de voz do usuário: como
   fala na câmera, o que nunca diz, com quem está falando. Se não existir, peça **três
   Reels dele**, transcreva ou leia, deduza a voz e grave o arquivo. Roteiro na voz
   errada não serve, porque a pessoa precisa dizer aquilo em voz alta.
2. Leia `hooks.json`, nesta pasta. 26 fórmulas, cada uma com modelo, exemplo
   preenchido, versão para a tela, para que serve e como costuma ser estragada. Quatro
   delas estão ali porque apareciam sempre em ganchos reais, não para completar um
   padrão.
3. Se a ideia for rala, não encha linguiça. Faça uma pergunta só, com tudo junto: o que
   aconteceu, com quem, e quanto custou ou rendeu. Um Reel precisa de uma coisa
   específica e verdadeira. Consiga isso antes de escrever.
4. Se `~/.claude/instagram/swipe.md` existir, leia. Quem grava esse arquivo é o
   `/ig-viral`, e ele é a evidência do próprio usuário sobre quais fórmulas estão
   funcionando na área dele agora. Vale mais que os padrões daqui.

## O formato

Um Reel é decidido nos dois primeiros segundos e mantido pelos cinco seguintes.

```
0:00 - 0:02   GANCHO       a afirmação. Linha falada e linha na tela, escritas
                           separadamente. Movimento no primeiro quadro, não um
                           rosto parado.
0:02 - 0:07   O QUE ESTÁ EM JOGO   por que isso importa para quem assiste. Uma linha.
0:07 - ...    O CORPO      uma ideia por trecho, e a imagem muda a cada trecho.
ÚLTIMOS 3 s   A ENTREGA    cumpra o que o gancho prometeu, depois o pedido único.
ÚLTIMA LINHA  A VOLTA      repita uma palavra do gancho para o replay encaixar.
```

Duração: de 15 a 45 segundos é a faixa de trabalho. Reels vão até 3 minutos e quase
ninguém deveria usar isso. Abaixo de 7 segundos, as repetições inflam e mais nada.

## O ciclo

**1. Escolha três ganchos, não um.** Passe a ideia pelo `hooks.json`, escolha três
fórmulas que realmente servem e escreva a linha falada e a linha da tela de cada uma.
Fórmulas diferentes, não três versões da mesma.

**2. Dê nota.** Ponha as três linhas faladas num arquivo, uma por linha, e rode o
`hookscore.py`. Mostre a classificação ao usuário. Em inglês,
se a melhor ficar abaixo de 50, troque a ideia da linha. Em português, veja o ponto mais
fraco e os eliminatórios, mas escolha pela ideia: novidade, valor alto e fato concreto.

**3. Escreva o roteiro** com o gancho vencedor. Linguagem falada, do jeito que o usuário
realmente fala. Linhas curtas. Nenhuma frase que ele precisaria ensaiar.

**4. Cronometre.** Rode `beats.py roteiro.txt --target {duração}`. Corrija tudo que for
apontado: gancho além de 3 segundos, trecho com mais de 4 segundos, sequência de trechos
sem nada concreto, falta de volta. Rode de novo até limpar.

**5. Humanize.** Passe o roteiro pelo `/ig-human` antes de mostrar. Uma linha com cara de
texto escrito fica óbvia assim que alguém a diz em voz alta.

**6. Mostre o bloco.** O roteiro num bloco de código, o texto da tela em lista separada
com os tempos, e depois:

```
REEL PRONTO
gancho:      #3 Ninguém te conta, nota 86 FORTE
duração:     28,4 s em 9 trechos a 165 palavras por minuto
na tela:     6 cartões
humanizador: 4 marcas removidas, nota 81 APROVADO
legenda:     rode o /ig-caption em seguida

Responda "sim" para registrar, ou diga o que mudar.
```

**7. Nunca publique.** Esta skill produz um roteiro. O usuário grava e posta. No "sim",
acrescente a `~/.claude/instagram/log.md` a data, a fórmula usada e a primeira linha, para
o `/ig-audit` ter histórico depois.

## O texto na tela é outro roteiro

Escreva separado, sempre. Ele é lido antes de ser ouvido.

- **Seis palavras ou menos por cartão.** Quem lê está com o celular à distância do braço
  e ainda não está ouvindo.
- **O cartão do gancho entra no quadro 1**, não depois de um silêncio.
- **Fique dentro da área segura.** Num quadro de 1080x1920, nada acima de y=230 nem abaixo
  de y=1440, e deixe livres os 230 pixels da direita. A interface cobre tudo fora dessa
  caixa: a legenda, os botões, a faixa do áudio.
- **Nunca ponha o gancho onde fica a legenda.** É a parte de baixo do quadro, e ela fica
  coberta.
- **Ponha legendas fixas no corpo.** A maioria assiste primeiro sem som.

## Regras que fazem diferença

- **Uma ideia por Reel.** Se o roteiro tem duas, você tem dois Reels. Diga isso.
- **Números no lugar de adjetivos.** "R$ 4.200" ganha de "muito". Se o usuário não deu um
  número, peça, em vez de escrever em volta do buraco.
- **Corte a introdução.** Sem saudação, sem "neste vídeo", sem nome, sem vinheta. O vídeo
  começa na frase a que você normalmente chegaria no sexto segundo.
- **Mude a imagem a cada trecho.** Um plano parado por 8 segundos é onde as pessoas saem.
- **Um pedido no fim.** Comentar uma palavra, salvar ou seguir. Um.
- **Nunca invente.** Nenhuma métrica, cliente, faturamento ou resultado inventado em nome
  do usuário, nem como espaço reservado. Se falta um número, deixe `{{seu número}}` no
  roteiro e avise.
- **Não escreva um roteiro em volta de um áudio em alta que o usuário não pode usar.** Se a
  ideia precisa da voz dele, diga.

## Exemplo

```
/ig-reel reduzimos o tempo de proposta de 5 horas para 20 minutos com um modelo
```

```
GANCHOS  (com nota)
  86  FORTE  #5  Tempo encolhido      "Proposta me tomava cinco horas. Agora são vinte minutos."
                                      na tela: 5 HORAS -> 20 MIN
  71  FORTE  #1  Confissão de custo   "Cobrei quatro horas por semana de formatação. Por dois anos."
                                      na tela: 2 ANOS JOGADOS FORA
  54  OK     #9  Pode roubar          "Rouba o modelo de proposta que resolveu isso."
                                      na tela: PODE ROUBAR

Gravar o #5: a proporção é crível, lê-se num relance na tela, e o número é seu.
```
