"""DataQuality AI - checagens de qualidade de dados (pandas).

Roda 4 checagens em um arquivo CSV e imprime um relatório:
1. Nulos - tem valor vazio em alguma coluna?
2. Duplicados - tem linha repetida?
3. Faixa válida - valor entre 0 e 10.000 e quantidade maior que 0?
4. Formato de data - data_venda no formato AAAA-MM-DD?

Rodar: python run_local.py
"""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent.parent
ARQUIVO = BASE / "data" / "raw" / "dados_exemplo.csv"


def carregar_dados(caminho=ARQUIVO):
    """Lê o CSV. Mantém data_venda como texto, para checar o formato."""
    return pd.read_csv(caminho, dtype={"data_venda": str})


def checar_nulos(df):
    """Conta quantos valores vazios tem em cada coluna."""
    nulos_por_coluna = df.isna().sum()
    total = int(nulos_por_coluna.sum())
    return total, nulos_por_coluna[nulos_por_coluna > 0].to_dict()


def checar_duplicados(df):
    """Conta quantas linhas estão repetidas (a primeira ocorrência não conta)."""
    return int(df.duplicated().sum())


def checar_faixa_valida(df):
    """Conta linhas com valor fora de 0 a 10.000 ou quantidade menor ou igual a 0."""
    fora_de_faixa = df[(df["valor"] < 0) | (df["valor"] > 10000) | (df["quantidade"] <= 0)]
    return int(len(fora_de_faixa)), fora_de_faixa["id"].tolist()


def checar_formato_data(df):
    """Conta datas que não estão no formato AAAA-MM-DD."""
    datas = pd.to_datetime(df["data_venda"], format="%Y-%m-%d", errors="coerce")
    invalidas = df[datas.isna()]
    return int(len(invalidas)), invalidas["id"].tolist()


def main(caminho=ARQUIVO):
    df = carregar_dados(caminho)

    print("DataQuality AI - relatório de qualidade")
    print(f"Arquivo: {caminho.name}")
    print(f"Total de linhas: {len(df)}")
    print()

    total_nulos, nulos_por_coluna = checar_nulos(df)
    print(f"1. Nulos: {total_nulos} valor(es) vazio(s) {nulos_por_coluna} - {'FALHOU' if total_nulos else 'OK'}")

    duplicados = checar_duplicados(df)
    print(f"2. Duplicados: {duplicados} linha(s) repetida(s) - {'FALHOU' if duplicados else 'OK'}")

    fora_de_faixa, ids_fora = checar_faixa_valida(df)
    print(f"3. Faixa válida: {fora_de_faixa} linha(s) fora da faixa (ids: {ids_fora}) - {'FALHOU' if fora_de_faixa else 'OK'}")

    datas_invalidas, ids_datas = checar_formato_data(df)
    print(f"4. Formato de data: {datas_invalidas} data(s) fora do formato AAAA-MM-DD (ids: {ids_datas}) - {'FALHOU' if datas_invalidas else 'OK'}")

    print()
    falhas = sum([total_nulos > 0, duplicados > 0, fora_de_faixa > 0, datas_invalidas > 0])
    print(f"Resultado: {4 - falhas}/4 checagens OK")


if __name__ == "__main__":
    main()
