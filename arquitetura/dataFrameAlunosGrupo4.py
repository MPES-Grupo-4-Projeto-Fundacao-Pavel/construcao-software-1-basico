
import pandas as pd

# ==========================================
# 1. CRIANDO O DATAFRAME DE ALUNOS
# ==========================================

df_alunos = pd.DataFrame({
    "nome": ["Ana", "Bruno", "Carla", "Diego", "Eva"],
    "idade": [20, 22, 21, 23, 20],
    "nota": [92.5, 75.0, 88.0, 61.5, 95.0]
})

# Exibir todos os alunos
print("\n===== LISTA COMPLETA DE ALUNOS =====")
print(df_alunos)


# ==========================================
# 2. FILTRAR ALUNOS COM NOTA ACIMA DE 80
# ==========================================

print("\n===== ALUNOS COM NOTA ACIMA DE 80 =====")

alunos_aprovados = df_alunos[df_alunos["nota"] > 80]

print(alunos_aprovados)


# ==========================================
# 3. CALCULAR A MÉDIA DAS NOTAS
# ==========================================

print("\n===== MÉDIA DAS NOTAS =====")

media = df_alunos["nota"].mean()

print(f"Média da turma: {media:.2f}")


# ==========================================
# 4. EXIBIR A MAIOR NOTA
# ==========================================

print("\n===== MAIOR NOTA =====")

maior_nota = df_alunos["nota"].max()

print(f"Maior nota: {maior_nota}")


# ==========================================
# 5. EXIBIR A MENOR NOTA
# ==========================================

print("\n===== MENOR NOTA =====")

menor_nota = df_alunos["nota"].min()

print(f"Menor nota: {menor_nota}")


# ==========================================
# 6. IDENTIFICAR O ALUNO COM MAIOR NOTA
# ==========================================

print("\n===== ALUNO COM MAIOR NOTA =====")

aluno_destaque = df_alunos.loc[df_alunos["nota"].idxmax()]

print(aluno_destaque)


# ==========================================
# 7. IDENTIFICAR O ALUNO COM MENOR NOTA
# ==========================================

print("\n===== ALUNO COM MENOR NOTA =====")

aluno_menor_nota = df_alunos.loc[df_alunos["nota"].idxmin()]

print(aluno_menor_nota)


print("\n===== FIM DO PROGRAMA =====")
