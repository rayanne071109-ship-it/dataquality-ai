# DataQuality AI — Plataforma de Qualidade de Dados (em desenvolvimento)

Validação, monitoramento e governança dos dados ao longo dos pipelines.

**O problema:** um pipeline pode rodar sem erro e mesmo assim entregar dados ruins — com nulos, duplicados, valores fora de faixa ou datas no formato errado. Quem usa o dado depois não confia no indicador.

**O que este projeto faz:** roda 4 checagens simples em um arquivo de dados e imprime um relatório dizendo o que passou e o que falhou.

## As 4 checagens

| Checagem | O que verifica |
|---|---|
| 1. Nulos | Se tem valor vazio em alguma coluna |
| 2. Duplicados | Se tem linha repetida |
| 3. Faixa válida | Se `valor` está entre 0 e 10.000 e `quantidade` é maior que 0 |
| 4. Formato de data | Se `data_venda` está no formato AAAA-MM-DD |

## Tecnologias

- Python, SQL, PySpark
- pandas (para rodar local, sem Databricks)

## Estrutura

```
dataquality-ai/
├── README.md
├── data/
│   └── raw/
│       └── dados_exemplo.csv   # dados de exemplo, com problemas de propósito
├── src/
│   └── checagens.py            # as 4 checagens, em pandas
├── notebooks/
│   └── checagens_pyspark.py    # as mesmas checagens, em PySpark
├── sql/
│   └── checagens.sql           # as mesmas checagens, em SQL
├── run_local.py                # roda as checagens e imprime o relatório
└── requirements.txt
```

## Como rodar sem Databricks (para testar)

```bash
pip install -r requirements.txt
python run_local.py
```

## Como rodar no Databricks

Importe o arquivo `notebooks/checagens_pyspark.py` como notebook e rode. Ajuste o caminho do arquivo no início do código para o seu volume / catálogo.

O PySpark é opcional para rodar local — só é preciso no Databricks.

## Dados de exemplo

`data/raw/dados_exemplo.csv` — 15 linhas de vendas, com 3 problemas de propósito:

- 1 linha duplicada
- 1 valor nulo
- 1 valor fora de faixa

A ideia é que o relatório mostre esses problemas, e não esconda eles.

## Status

**(em desenvolvimento)** — Projeto de portfólio. Por enquanto, as checagens rodam em um arquivo CSV de exemplo. Próximos passos: rodar as checagens no fim de cada camada do pipeline (Bronze, Silver e Gold), e guardar o resultado em uma tabela de monitoramento.

## Autora

Rayanne da Silva Rosa Fernandes — Engenheira de Dados Júnior
LinkedIn: linkedin.com/in/rayannerosacloud — GitHub: github.com/rayanne071109-ship-it
