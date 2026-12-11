"""Exercício 3 (slides 67 a 70): unir as bases e gerar 4 relatórios.

1. Produtos ordenados pelo nome do fornecedor
2. Quantidade de produtos por marca
3. Quantidade de produtos por categoria
4. Relatório completo: fornecedor, marca, categoria, produto e preços

Os relatórios são gravados em exercicios/pandas/saida/.
"""
from pathlib import Path

from leitura import ler_csv

PASTA_SAIDA = Path(__file__).parent / "saida"


def unir_bases():
    df = (
        ler_csv("produtos.csv")
        .merge(ler_csv("categorias.csv"), on="codigo_categoria", how="left")
        .merge(ler_csv("fornecedores.csv"), on="codigo_fornecedor", how="left")
        .merge(ler_csv("marcas.csv"), left_on="codigo_marca", right_on="codigo", how="left")
    )
    return df.rename(columns={
        "categorias": "nome_categoria",
        "fornecedores": "nome_fornecedor",
        "nome": "nome_marca",
    })


def contar_por(df, coluna):
    return (
        df.groupby(coluna)["codigo_produto"].count()
        .reset_index()
        .rename(columns={"codigo_produto": "quantidade_produtos"})
    )


def gerar_relatorios():
    df = unir_bases()
    return {
        "relatorio1": df[["descricao", "nome_fornecedor"]].sort_values(by="nome_fornecedor"),
        "relatorio2": contar_por(df, "nome_marca"),
        "relatorio3": contar_por(df, "nome_categoria"),
        "relatorio4": df[[
            "nome_fornecedor", "nome_marca", "nome_categoria",
            "descricao", "quantidade", "valor_custo", "valor_venda",
        ]],
    }


if __name__ == "__main__":
    PASTA_SAIDA.mkdir(exist_ok=True)
    for nome, relatorio in gerar_relatorios().items():
        print(f"\n{nome.upper()}")
        print(relatorio.to_string(index=False))
        relatorio.to_csv(PASTA_SAIDA / f"{nome}.csv", index=False)
    print(f"\nRelatórios exportados em {PASTA_SAIDA}")
