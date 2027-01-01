from pathlib import Path
import pandas   as pd

def ler_e_filtrar_anp(caminho:Path) -> pd.DataFrame:
    try:
        df = pd.read_csv(caminho, sep=";", decimal=",", encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(caminho, sep=";", decimal=",", encoding="latin-1")

    filtro_ce = df["Estado - Sigla"] == "CE"
    df_ce = df[filtro_ce].copy()

    df_ce = df_ce.drop(columns=["Valor de Compra", "Complemento"])

    df_ce["Bairro"] = df_ce["Bairro"].fillna("NÃO INFORMADO")

    df_ce["Data da Coleta"] = pd.to_datetime(
            df_ce["Data da Coleta"], dayfirst=True
        )
    return df_ce


if __name__ == "__main__":
    arquivos = sorted(Path("data/raw").glob("*.csv"))
    print(f"Arquivos encontrados: {len(arquivos)}")

    dfs = []
    for arquivo in arquivos:
        print(f"Lendo:{arquivo.name}")
        df_ce = ler_e_filtrar_anp(arquivo)
        dfs.append(df_ce)

    df_anp = pd.concat(dfs, ignore_index=True)
    df_anp = df_anp.sort_values(by="Data da Coleta").reset_index(drop=True)

    Path("data/processed").mkdir(parents=True, exist_ok=True)

    caminho_saida = Path("data/processed/anp_ce_limp.csv")
    df_anp.to_csv(caminho_saida, index=False, sep=";", encoding="utf-8")
    print(f"\nArquivo salvo em:{caminho_saida}")

    print("\n--- RESULTADO FINAL ---")
    print("Shape (linhas, colunas):", df_anp.shape)
    print("\nInfo:")
    print(df_anp.info())
    print("\nNulos por coluna:")
    print(df_anp.isna().sum())




