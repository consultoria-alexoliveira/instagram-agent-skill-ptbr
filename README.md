# Skills de Instagram para o Claude, em português do Brasil

Versão em português do Brasil da [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill), criada por
**Jake Schincariol** ([opusjake.ai](https://opusjake.ai)). São treze skills que ajudam a cuidar de uma
conta de Instagram. Elas escrevem; quem publica é você.

## Créditos

- **Criação e projeto original:** Jake Schincariol, [opusjake.ai](https://opusjake.ai). Repositório
  original: [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill).
- **Tradução e adaptação para português do Brasil:** Alexsandro de Oliveira
  ([consultoria-alexoliveira](https://github.com/consultoria-alexoliveira)), com apoio do Claude.

Esta é uma versão independente, feita a partir do commit `d03c56b` do original. O autor original não
revisou nem endossa as mudanças.

## Instalação

```bash
git clone https://github.com/consultoria-alexoliveira/instagram-agent-skill-ptbr.git
mkdir -p ~/.claude/skills
cp -r instagram-agent-skill-ptbr/skills/ig-* ~/.claude/skills/
```

Se você já usa a versão original em inglês, estas têm os mesmos nomes e vão substituí-la.

Depois, copie `templates/voice.md` para `~/.claude/instagram/voice.md` e preencha, para os textos
saírem com a sua voz. Para testar, abra o Claude Code e digite `/ig-reel`.

Os programas em Python não precisam de bibliotecas extras e não enviam nada pela internet.

## As treze skills

| comando | o que faz |
| --- | --- |
| `/ig-reel` | Transforma uma ideia em Reel: três ganchos tirados de 26 fórmulas, roteiro, texto na tela e minutagem. |
| `/ig-viral` | Acha o que está funcionando na sua área e classifica pelo quanto superou a própria conta. |
| `/ig-caption` | Escreve a legenda e mostra o que aparece antes do "... mais". |
| `/ig-carousel` | Escreve o carrossel e prepara os arquivos 1080x1350. |
| `/ig-story` | Monta a sequência de Stories do dia e as figurinhas. |
| `/ig-profile` | Dá uma nota de 0 a 100 ao perfil em 12 critérios e reescreve o que perdeu pontos. |
| `/ig-plan` | Monta a semana: o que postar, em qual formato e quando. |
| `/ig-human` | Tira a cara de IA do texto e dá uma nota em cinco critérios. |
| `/ig-comment` | Escreve comentários em posts de outras pessoas. |
| `/ig-reply` | Separa e responde os comentários nos seus posts. |
| `/ig-dm` | Escreve a entrega da palavra-chave, a primeira mensagem, a parceria e dois retornos. |
| `/ig-repurpose` | Transforma um conteúdo longo em uma semana de Reels e carrosséis. |
| `/ig-audit` | Analisa o que você já postou e o que funcionou. |

## O que mudou em relação ao original

- Tradução das 13 skills, dos exemplos e dos relatórios para português do Brasil.
- Gancho, legenda e referências (`/ig-reel`, `/ig-caption` e `/ig-viral`) avaliam português e inglês. As regras em português ficam em `skills/ig-reel/idioma.py`. Os resultados em inglês continuaram iguais nos testes.
- Comparação da nota de gancho com 95 capas de Reels de 10 contas brasileiras.
- Comandos com `python -X utf8`, que funcionam no Windows com acentos.

## Limites

- **A nota do gancho não prevê visualizações.** Na comparação brasileira, 12 dos 20 Reels que passaram do dobro do normal da conta tinham nota abaixo de 50. Use para achar falhas no texto.
- `/ig-human` trata melhor o inglês. Para textos em português, use a `/li-human`, do repositório [linkedin-agent-skill-ptbr](https://github.com/consultoria-alexoliveira/linkedin-agent-skill-ptbr).
- São estimativas feitas no seu computador. Não são o GPTZero nem outro detector, e não garantem o resultado deles.
- As skills só escrevem. Automatizar o Instagram viola os termos de uso e pode bloquear a conta.

## Licença

MIT, a mesma do original, com o aviso de autoria de Jake Schincariol mantido em [LICENSE](LICENSE).
