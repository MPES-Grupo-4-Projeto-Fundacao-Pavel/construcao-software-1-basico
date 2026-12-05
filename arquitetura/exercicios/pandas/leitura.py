"""Leitura dos CSVs da aula.

Os arquivos do professor vêm do Excel no Windows: separador ";", encoding
cp1252, vírgula como separador decimal e nomes de coluna com maiúscula ou
espaço sobrando. Esta função resolve tudo isso num lugar só, e os nomes de
coluna saem sempre em minúsculas.
"""
from pathlib import Path

import pandas as pd

PASTA_DADOS = Path(__file__).parent / "dados"


def ler_csv(nome: str) -> pd.DataFrame:
    df = pd.read_csv(PASTA_DADOS / nome, sep=";", encoding="cp1252", decimal=",")
    df.columns = df.columns.str.strip().str.lower()
    return df
