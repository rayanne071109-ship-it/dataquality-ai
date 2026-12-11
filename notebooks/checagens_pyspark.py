# DataQuality AI - checagens de qualidade de dados (PySpark)
# Databricks notebook - as mesmas 4 checagens do src/checagens.py,
# agora em PySpark, para rodar no fim de um pipeline no Databricks.
#
# 1. Nulos - tem valor vazio em alguma coluna?
# 2. Duplicados - tem linha repetida?
# 3. Faixa válida - valor entre 0 e 10.000 e quantidade maior que 0?
# 4. Formato de data - data_venda no formato AAAA-MM-DD?

from pyspark.sql.functions import col, to_date

# Caminho de entrada - trocar pelo seu volume / catálogo no Databricks
CAMINHO_ENTRADA = "/Volumes/workspace/dataquality-ai/raw/dados_exemplo.csv"

df = spark.read.option("header", True).option("inferSchema", True).csv(CAMINHO_ENTRADA)

total = df.count()
print(f"Total de linhas: {total}")

# 1. Nulos: conta linhas com valor ou data_venda vazios
nulos = df.filter(col("valor").isNull() | col("data_venda").isNull()).count()
print(f"1. Nulos: {nulos} - {'FALHOU' if nulos else 'OK'}")

# 2. Duplicados: total menos o total sem repetir linhas
duplicados = total - df.dropDuplicates().count()
print(f"2. Duplicados: {duplicados} - {'FALHOU' if duplicados else 'OK'}")

# 3. Faixa válida: valor fora de 0 a 10.000, ou quantidade menor ou igual a 0
fora_de_faixa = df.filter(
    (col("valor") < 0) | (col("valor") > 10000) | (col("quantidade") <= 0)
).count()
print(f"3. Faixa válida: {fora_de_faixa} fora da faixa - {'FALHOU' if fora_de_faixa else 'OK'}")

# 4. Formato de data: to_date devolve nulo quando a data não está em AAAA-MM-DD
datas_invalidas = df.filter(to_date(col("data_venda"), "yyyy-MM-dd").isNull()).count()
print(f"4. Formato de data: {datas_invalidas} fora do formato - {'FALHOU' if datas_invalidas else 'OK'}")
