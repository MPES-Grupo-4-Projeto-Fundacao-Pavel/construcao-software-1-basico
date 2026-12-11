"""Leitura dos CSVs da aula.

Os arquivos do professor vêm do Excel no Windows: separador ";", vírgula como
separador decimal e nomes de coluna com maiúscula ou espaço sobrando. Esta
função resolve tudo isso num lugar só, e os nomes de coluna saem sempre em
minúsculas.

Encoding: categorias.csv está em cp1252 (Windows), mas produtos.csv foi salvo
em cp850 (o padrão antigo do DOS). Lido como cp1252, "Calças" vira "Cal‡as".
Por isso cada arquivo tem o seu encoding aqui.
"""
from pathlib import Path

import pandas as pd

PASTA_DADOS = Path(__file__).parent / "dados"

ENCODING_PADRAO = "cp1252"
ENCODING_POR_ARQUIVO = {"produtos.csv": "cp850"}


def ler_csv(nome: str) -> pd.DataFrame:
    encoding = ENCODING_POR_ARQUIVO.get(nome, ENCODING_PADRAO)
    df = pd.read_csv(PASTA_DADOS / nome, sep=";", encoding=encoding, decimal=",")
    df.columns = df.columns.str.strip().str.lower()
    return df
