from pathlib import Path
import pandas   as pd

def ler_e_filtrar_anp(caminho:Path) -> pd.DataFrame:
    try:
        df = pd.read_csv(caminho, sep=";", decimal=",", encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(caminho, sep=";", decimal=",", encoding="latin-1")

    filtro_ce = df["Estado - Sigla"] == "CE"
    return df[filtro_ce].copy()

if __name__ == "__main__":
    arquivos = sorted(Path("data/raw").glob("*.csv"))
    print(f"Arquivos encontrados: {len(arquivos)}")

    dfs = []
    for arquivo in arquivos:
        print(f"Lendo:{arquivo.name}")
        df_ce = ler_e_filtrar_anp(arquivo)
        dfs.append(df_ce)

    df_anp = pd.concat(dfs, ignore_index=True)

    print("\n--- RESULTADO FINAL ---")
    print("Shape (linhas, colunas):", df_anp.shape)
    print("\nInfo:")
    print(df_anp.info())
    print("\nNulos por coluna:")
    print(df_anp.isna().sum())