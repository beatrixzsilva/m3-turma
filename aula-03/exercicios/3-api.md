# Exercícios · API da FIPE

A FIPE responde em inglês. São só dois campos:

| Campo | O que significa |
|---|---|
| `code` | código, usado para pedir mais detalhes |
| `name` | nome |

E na URL: `motorcycles` quer dizer motos, `cars` quer dizer carros, `brands` quer dizer marcas e `models` quer dizer modelos.

## Básico (feito junto na aula)
**1.** Abra no navegador: https://fipe.parallelum.com.br/api/v2/motorcycles/brands

**2.** Complete os 4 passos do `coletar_marcas.py` e rode depois de cada um:
```
uv run python coletar_marcas.py
```
Enquanto faltar algum passo, o log avisa qual é (o passo 3 é o único sem aviso: confira se a linha apareceu).

**Deu certo se** o log mostra quantas marcas vieram e o arquivo `dados/marcas_motos.json` apareceu. Cole no chat quantas marcas vieram.

Apareceu "A FIPE não respondeu. Usando os dados salvos"? O script continuou com os dados de reserva. Confira também se a URL está certa.

## Intermediário (para casa)
Salve os **modelos de uma marca**, usando o código dela na URL, com uma linha INFO no log.

1. Faça uma cópia do `coletar_marcas.py` pronto, com o nome `coletar_modelos.py`.
2. Crie, na configuração, `CODIGO_MARCA = "80"` (80 é a Honda).
3. A URL dos modelos é a das marcas com mais dois pedaços no fim: `/CÓDIGO/models`.
4. Mude também o nome do arquivo que salva e o da reserva: `dados/reserva/modelos_motos_80.json`.

A reserva tem os modelos de quatro marcas de moto: Honda (80), Yamaha (101), Suzuki (99) e BMW (67). Outra marca só funciona com a FIPE no ar; sem ela, o log avisa que não há dados salvos.

**Deu certo se** o log diz quantos modelos vieram e o arquivo tem nomes que você reconhece.

## Desafio (para casa)
Faça o `coletar_marcas.py` ler o tipo de veículo do `.env`, para trocar de motos para carros **sem mudar o código**.

- O `.env` já tem a linha `TIPO_VEICULO=motos`.
- Atenção à ordem: só dá para ler o `.env` depois do `load_dotenv()`. Tudo o que usa o `TIPO` precisa descer para depois dele: o aviso "PAREI AQUI", o `ARQUIVO_SAIDA` e o `ARQUIVO_RESERVA`.

**Deu certo se**, mudando só o `.env` para `carros`, o script salva `dados/marcas_carros.json`.
