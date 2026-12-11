import pandas as pd

df = pd.read_csv('../dados/produtos.csv', sep=';', encoding='cp1252', decimal=',')

# Remover espaços dos nomes das colunas
df.columns = df.columns.str.strip()

# Converter colunas para valores numéricos
df['Quantidade'] = pd.to_numeric(df['Quantidade'], errors='coerce')
df['Valor_venda'] = pd.to_numeric(df['Valor_venda'], errors='coerce')

# Soma total das quantidades em estoque
soma_qtd = df['Quantidade'].sum()
print('Soma das quantidades:', soma_qtd)

# Média do valor de venda
media_venda = df['Valor_venda'].mean()
print('Média do valor de venda: R$', round(media_venda, 2))