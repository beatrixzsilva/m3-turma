# Exercícios · API de Nomes do IBGE

A API de Nomes do IBGE conta quantas pessoas têm cada nome. Os dados são do **Censo 2010**. Os campos já vêm em português:

| Campo | O que significa |
|---|---|
| `nome` | o nome pesquisado |
| `localidade` | o lugar: `BR` é o Brasil, `26` é Pernambuco |
| `sexo` | `F`, `M` ou vazio (os dois juntos) |
| `res` | a lista de resultados |
| `periodo` | a década em que a pessoa nasceu |
| `frequencia` | quantas pessoas |
| `ranking` | a posição na lista dos nomes mais comuns |

**Como ler o período:** `[1980,1990[` quer dizer de 1980 até 1989 (o 1990 fica de fora). `1930[` quer dizer antes de 1930.

## Básico (feito junto na aula)
**1.** Abra no navegador, um de cada vez:
- https://servicodados.ibge.gov.br/api/v2/censos/nomes/maria (o nome vai na **rota**)
- https://servicodados.ibge.gov.br/api/v2/censos/nomes/ranking?localidade=26 (a localidade vai na **query**, depois do `?`)

**2.** Complete os 4 passos do `coletar_nomes.py` e rode depois de cada um:
```
uv run python coletar_nomes.py
```
Enquanto faltar algum passo, o log avisa qual é.

**Deu certo se** a última linha diz **COLETA CONCLUÍDA** e o arquivo `dados/nomes_maria_26.json` apareceu.

**3.** Na CONFIGURAÇÃO, troque o nome e rode. Depois use `CONSULTA = "ranking"`, troque a `LOCALIDADE` e rode de novo.

Alguns códigos de localidade: 23 Ceará, 25 Paraíba, 26 Pernambuco, 29 Bahia, 33 Rio de Janeiro, 35 São Paulo, `BR` Brasil.

**Cole no chat só o status e um número**, como a quantidade de uma década. Não cole o JSON. Ninguém precisa usar o próprio nome: Maria e José servem.

**Se algo sair diferente:**
- **`0 linhas na resposta`:** o pedido deu certo (200), mas a base não tem esse nome ou essa localidade.
- **Veio `BR` e você pediu outro lugar:** o código não é um número. O IBGE não avisa: ele responde com o Brasil todo.
- **`O IBGE não respondeu. Usando os dados salvos`:** o script continuou com a cópia de reserva.
- **`404`:** o endereço está errado. Confira o passo 1.

## Intermediário (para casa)
Faça uma consulta com **dois** parâmetros na query: os nomes de mulheres mais comuns em Pernambuco.

1. Faça uma cópia do `coletar_nomes.py` pronto, com o nome `coletar_ranking.py`.
2. Na configuração, use `CONSULTA = "ranking"` e crie `SEXO = "F"`.
3. Acrescente o sexo aos filtros. O dicionário aceita mais um par, separado por vírgula.
4. Dê um nome próprio ao arquivo: `dados/nomes_ranking_26_F.json`. Mude o da reserva do mesmo jeito.
5. Registre uma linha INFO com o nome que ficou em primeiro lugar.

**Deu certo se** a URL do log termina com `localidade=26&sexo=F` e o arquivo novo apareceu. Troque para `"M"` e compare.

## Desafio (para casa)
Faça o `coletar_nomes.py` ler do `.env` o nome e a localidade, para trocar a consulta **sem mudar o código**.

- O `.env` tem as linhas `NOME_CONSULTA=maria` e `LOCALIDADE=26`. Se o seu não tiver, copie as duas do `.env.exemplo`.
- Atenção à ordem: só dá para ler o `.env` depois do `load_dotenv()`. O `ARQUIVO_SAIDA` e o `ARQUIVO_RESERVA` precisam descer para depois dele.
- Se a resposta vier **vazia**, avise em português e não salve o arquivo.
- Se o status for **diferente de 200**, avise em português qual foi e mande conferir o `.env`.

**Deu certo se**, mudando só o `.env`:

| No `.env` | O que acontece |
|---|---|
| `NOME_CONSULTA=jose` | salva `dados/nomes_jose_26.json` |
| `NOME_CONSULTA=xqzwk` | avisa que a resposta veio vazia |
| `NOME_CONSULTA=maria/x` | avisa que o status foi 404 |
