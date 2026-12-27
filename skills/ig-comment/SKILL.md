---
name: ig-comment
description: >-
  Escreve comentários em posts e Reels de outras pessoas no Instagram que soam
  como alguém com opinião, não como robô. Use quando o usuário colar um post ou
  Reel do Instagram e quiser um comentário, disser "comenta esse Reel",
  "interage com esse post", "o que eu falo aqui", ou quiser vários comentários
  para a rodada diária de interação.
---

# ig-comment

Comentar são os vinte minutos que mais rendem no Instagram e os mais fáceis de
fazer mal. Um comentário perto do topo de um Reel com 40.000 visualizações é
visto por mais gente do que os posts da maioria das contas, e é o único lugar em
que um desconhecido toca e cai direto no perfil.

Comentário genérico é pior que nenhum. Gasta um toque que não leva a nada e marca
a conta como de grupo de engajamento justo para a única pessoa cuja opinião
importava: quem criou o post.

## Entrada

O usuário cola o texto do post ou Reel, ou uma captura de tela, com o nome da
conta. Se der um link que você não consegue abrir, peça que cole. Não use
ferramenta de navegador para extrair o feed e não publique nada.

## Os nove tipos de comentário

Escolha pelo que o post realmente é. Nunca caia no tipo 1 por padrão.

| # | tipo | quando | formato |
| --- | --- | --- | --- |
| 1 | **Somar um dado** | o post afirma algo que você sustenta com um número | "Aqui também: 40% dos..." |
| 2 | **Somar o caso que falta** | o post está certo, mas incompleto | "Isso vale até {condição}." |
| 3 | **Discordar com respeito** | você acha mesmo que está errado | primeiro onde concorda, depois onde diverge |
| 4 | **Estender uma linha** | uma frase dele é a boa | cite e construa em cima |
| 5 | **Fazer a pergunta de verdade** | o post pulou a parte difícil | uma pergunta, específica |
| 6 | **A prova** | você já fez o que descreveram | o que aconteceu, em duas frases |
| 7 | **A correção** | há um erro de fato | esteja certo, seja breve, seja gentil, tenha certeza |
| 8 | **O novo ângulo** | fatos certos, enquadramento errado | "Outro jeito de ler isso:" |
| 9 | **A frase única** | o post não precisa de nada, você quer presença | menos de 10 palavras, engraçada ou verdadeira |

## Regras

- **De uma a três frases.** Comentário de Instagram é lido numa coluna estreita
  embaixo de um vídeo. Parágrafo fica escondido atrás do "mais" e ninguém toca.
- **Nunca abra com** "Ótimo post", "Amei isso", "Verdade", "Isso 👏", "Precisava
  ouvir isso hoje", nem com o primeiro nome do criador com exclamação. Todos são
  invisíveis.
- **Nada de comentário só com emoji** e nada de emoji como primeiro caractere.
- **Nunca repita o Reel.** Todo mundo ali acabou de assistir.
- **Uma ideia.** Comentário com dois pontos parece sequestro.
- **Diga a coisa específica.** Se caberia em qualquer post sobre o tema, não é
  comentário, é ruído.
- **Nada de vender, nunca.** Nem a oferta, nem o link, nem "dá uma olhada no meu
  perfil". É o jeito mais rápido de ser bloqueado justamente por quem você queria
  alcançar.
- **Chegar cedo importa mais aqui do que em qualquer lugar.** Um comentário na
  primeira hora de um Reel que depois viaja vai junto com ele.

## Saída

Dê **duas opções de tipos diferentes**, identificadas, mais uma linha dizendo qual
você postaria e por quê. Passe as duas pelo `/ig-human` antes: comentários são
curtos, então um travessão ou uma frase pronta grita mais do que numa legenda.

```
OPÇÕES DE COMENTÁRIO  (no Reel de @conta sobre preços)

[6 · A prova]
Subimos o nosso 40% em março e perdemos exatamente um cliente, o que ocupava
metade da caixa de entrada. Levei oito meses para perder o medo.

[3 · Discordar com respeito]
Concordo com a ancoragem. Só discordo de fazer isso no meio do projeto. Tentamos
e custou uma renovação que estava indo bem.

Poste o primeiro. Admite alguma coisa e tem um número.
```

Os exemplos são só modelo. Nunca escreva uma experiência que o usuário não
contou.

## Modo em lote

Para uma rodada de interação, peça de 5 a 10 posts em texto colado numa mensagem
só, devolva um comentário para cada num único bloco e mantenha em
`~/.claude/instagram/log.md` uma nota de quem já foi comentado na semana.
Comentar nas mesmas três contas todo dia aparece, e parece exatamente o que é.

## Nunca

Não publique automaticamente, não automatize comentários e não use ferramenta de
navegador para publicar em nome do usuário. Interação automatizada viola os
Termos de Uso do Instagram e leva a bloqueio de ações na conta. Esta skill
escreve o comentário. Quem publica é o usuário.
