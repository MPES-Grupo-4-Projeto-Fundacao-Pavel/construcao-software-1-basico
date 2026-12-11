import pandas as pd

#Arquivo com ponto e vírgula como separador
df = pd.read_csv('../dados/produtos.csv', sep=';', encoding='cp1252')

#Arquivos com tabulação como separador
#df = pd.read_csv('../dados/produtos.csv', sep='\t', encoding='cp1252')

print(df)

#Quantidade de Produtos
print('Número de Produtos: ', len(df))
#ou
print('Número de Produtos: ', df.shape[0])


