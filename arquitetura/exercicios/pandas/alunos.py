"""Exercício 1 (slides 25 a 27): DataFrame de alunos."""
import pandas as pd


def criar_df_alunos() -> pd.DataFrame:
    return pd.DataFrame({
        "nome": ["Ana", "Bruno", "Carla", "Diego", "Eva"],
        "idade": [20, 22, 21, 23, 20],
        "nota": [92.5, 75.0, 88.0, 61.5, 95.0],
    })


def alunos_acima_de(df: pd.DataFrame, corte: float = 80) -> pd.DataFrame:
    return df[df["nota"] > corte]


if __name__ == "__main__":
    df_alunos = criar_df_alunos()
    print("=== DataFrame completo ===")
    print(df_alunos)

    print("\n=== Alunos com nota > 80 ===")
    print(alunos_acima_de(df_alunos))

    print("\n=== Estatísticas das notas ===")
    print(f"Média: {df_alunos['nota'].mean():.1f}")
    print(f"Máxima: {df_alunos['nota'].max()}")
    print(f"Mínima: {df_alunos['nota'].min()}")
