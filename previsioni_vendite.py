import pandas as pd
import numpy as np


# ======================================================
# CONFIGURAZIONE
# ======================================================
USE_CSV = False           
CSV_PATH = "vendite.csv"  # Nome/percorso del CSV se USE_CSV = True


# ======================================================
# PARTE 0 (solo se non c'è un file): dataset di esempio
# ======================================================
def create_sample_dataset() -> pd.DataFrame:
    """
    Dataset di esempio con problemi reali:
    - date come string + una data non valida
    - stringhe con spazi e maiuscole/minuscole incoerenti
    - valori mancanti
    - vendite come testo
    - righe duplicate
    """
    df = pd.DataFrame({
        "Data": [
            "2025-01-01", "2025-01-01", "2025-01-02", "2025-01-03",
            "2025-01-03", "2025-01-04", "fecha_mala", "2025-01-05"
        ],
        "Prodotto": [
            " Pasta", "pasta ", "Vino", "VINO", "VINO",
            None, "Olio", "Olio"
        ],
        "Vendite": [
            "10", "10", 5, None, 2, 3, 4, "7"
        ],
        "Prezzo": [
            2.5, 2.5, 12.0, 12.0, 12.0, 8.0, None, 8.0
        ]
    })

    # Duplicato intenzionale (ripete esattamente la riga 1)
    df = pd.concat([df, df.iloc[[1]]], ignore_index=True)
    return df


# ======================================================
# PARTE 1: CARICAMENTO ED ESPLORAZIONE
# ======================================================
def load_data() -> pd.DataFrame:
    """
    Carica i dati da CSV oppure crea un dataset di esempio se non c'è un file.
    """
    if USE_CSV:
        return pd.read_csv(CSV_PATH)
    return create_sample_dataset()


def explore_data(df: pd.DataFrame, title: str) -> None:
    """
    Mostra head(), info() e describe() come richiesto dalla consegna.
    """
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    print("\n1) Prime righe (head):")
    print(df.head())

    print("\n2) Struttura (info):")
    df.info()

    print("\n3) Statistiche (describe):")
    print(df.describe(include="all"))


# ======================================================
# PARTE 2: PULIZIA
# ======================================================
def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Pulizia richiesta:
    3) gestire valori mancanti (0 o media)
    4) rimuovere duplicati
    5) verificare i tipi corretti (date datetime, vendite numeriche, ecc.)
    """
    df = df.copy()

    
    df.columns = [c.strip().lower() for c in df.columns]

   
    required = {"data", "prodotto", "vendite"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(
            f"Mancano colonne obbligatorie: {missing}. "
            f"Colonne trovate: {list(df.columns)}"
        )

   
    df["data"] = pd.to_datetime(df["data"], errors="coerce")

    
    df["vendite"] = pd.to_numeric(df["vendite"], errors="coerce")

    
    if "prezzo" in df.columns:
        df["prezzo"] = pd.to_numeric(df["prezzo"], errors="coerce")

    
    df = df.dropna(subset=["data"])

    
    df = df.dropna(subset=["prodotto"])

    df["prodotto"] = df["prodotto"].astype(str).str.strip().str.title()

    
    df["vendite"] = df["vendite"].fillna(0)

    
    if "prezzo" in df.columns:
        df["prezzo"] = df["prezzo"].fillna(df["prezzo"].mean())

    
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)
    print(f"\nDuplicati rimossi: {before - after}")

    
    df["vendite"] = df["vendite"].astype(int)

    return df


# ======================================================
# PARTE 3: ANALISI ESPLORATIVA
# ======================================================
def exploratory_analysis(df: pd.DataFrame) -> None:
    """
    6) vendite totali per prodotto
    7) prodotto più venduto e meno venduto (gestendo eventuali pareggi)
    8) vendite medie giornaliere
    """
    print("\n" + "=" * 60)
    print("PARTE 3 — ANALISI ESPLORATIVA")
    print("=" * 60)

    
    vendite_per_prodotto = (
        df.groupby("prodotto")["vendite"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n6) Vendite totali per prodotto:")
    print(vendite_per_prodotto)

    
    if len(vendite_per_prodotto) > 0:
        max_v = vendite_per_prodotto.max()
        min_v = vendite_per_prodotto.min()

        prodotti_piu = vendite_per_prodotto[vendite_per_prodotto == max_v].index.tolist()
        prodotti_meno = vendite_per_prodotto[vendite_per_prodotto == min_v].index.tolist()

        print("\n7) Prodotto(i) più venduto(i):")
        print(f"{prodotti_piu} -> {max_v}")

        print("\n7) Prodotto(i) meno venduto(i):")
        print(f"{prodotti_meno} -> {min_v}")

    
    vendite_per_giorno = df.groupby("data")["vendite"].sum()

    
    media_giornaliera = vendite_per_giorno.mean()

    print("\n8) Vendite per giorno (totale per data):")
    print(vendite_per_giorno)

    print(f"\n8) Vendite medie giornaliere: {media_giornaliera:.2f}")


# ======================================================
# MAIN
# ======================================================
def main() -> None:
    print("=== PROGETTO #1 — PREVISIONI VENDITE (Parte 1–3) ===")

    
    df_raw = load_data()
    explore_data(df_raw, "PARTE 1 — ESPLORAZIONE (prima della pulizia)")

    
    df_clean = clean_data(df_raw)
    explore_data(df_clean, "PARTE 2 — DOPO PULIZIA (controllo finale)")

    
    exploratory_analysis(df_clean)


if __name__ == "__main__":
    main()
