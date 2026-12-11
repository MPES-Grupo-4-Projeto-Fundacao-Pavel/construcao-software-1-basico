"""Exercício 2 (slides 43 a 47): análise do produtos.csv.

1. Quantos produtos existem
2. Soma das quantidades
3. Média do valor de venda
4. Produtos em ordem decrescente de descrição
5. Fornecedor que mais ofertou produtos
"""
from leitura import ler_csv


def analisar():
    produtos = ler_csv("produtos.csv")
    fornecedores = ler_csv("fornecedores.csv")

    contagem = produtos["codigo_fornecedor"].value_counts()
    codigo_top = contagem.idxmax()
    nome_top = fornecedores.loc[
        fornecedores["codigo_fornecedor"] == codigo_top, "fornecedores"
    ].iloc[0]

    return {
        "quantidade_produtos": len(produtos),
        "soma_quantidades": int(produtos["quantidade"].sum()),
        "media_valor_venda": round(float(produtos["valor_venda"].mean()), 2),
        "ordenados_desc": produtos.sort_values(by="descricao", ascending=False),
        "fornecedor_top": (int(codigo_top), nome_top, int(contagem.max())),
    }


if __name__ == "__main__":
    r = analisar()
    print("Número de produtos:", r["quantidade_produtos"])
    print("Soma das quantidades:", r["soma_quantidades"])
    print(f"Média do valor de venda: R$ {r['media_valor_venda']:.2f}")
    print("\nProdutos em ordem decrescente de descrição (10 primeiros):")
    print(r["ordenados_desc"][["codigo_produto", "descricao"]].head(10).to_string(index=False))
    codigo, nome, total = r["fornecedor_top"]
    print(f"\nFornecedor com mais produtos: {nome} (código {codigo}), {total} produtos")
