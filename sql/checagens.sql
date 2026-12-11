-- DataQuality AI - checagens de qualidade de dados (SQL)
-- As mesmas 4 checagens do src/checagens.py, em SQL (Databricks / Spark SQL).
-- Troque "vendas" pelo nome da sua tabela.

-- 1. Nulos: quantas linhas têm valor ou data_venda vazios?
SELECT COUNT(*) AS qtd_nulos
FROM vendas
WHERE valor IS NULL OR data_venda IS NULL;

-- 2. Duplicados: quantas linhas estão repetidas?
-- Total de linhas menos o total de linhas distintas.
SELECT
  (SELECT COUNT(*) FROM vendas)
  - (SELECT COUNT(*) FROM (SELECT DISTINCT * FROM vendas)) AS qtd_duplicados;

-- 3. Faixa válida: quantas linhas têm valor fora de 0 a 10.000,
--    ou quantidade menor ou igual a 0?
SELECT COUNT(*) AS qtd_fora_da_faixa
FROM vendas
WHERE valor < 0 OR valor > 10000 OR quantidade <= 0;

-- 4. Formato de data: quantas datas não estão no formato AAAA-MM-DD?
-- TRY_TO_TIMESTAMP devolve NULL quando a data não está no formato.
SELECT COUNT(*) AS qtd_datas_invalidas
FROM vendas
WHERE TRY_TO_TIMESTAMP(data_venda, 'yyyy-MM-dd') IS NULL;
