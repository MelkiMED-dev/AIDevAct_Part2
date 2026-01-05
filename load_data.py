"""
load_data.py
------------
Script pour charger et filtrer le dataset AIDev.
"""

import pandas as pd

def load_dataset(path: str, min_stars: int = 500) -> pd.DataFrame:
    """
    Charge le dataset AIDev et filtre les repositories selon le nombre de stars.
    
    Args:
        path (str): chemin vers le fichier parquet/csv.
        min_stars (int): seuil minimum de stars pour filtrer les repos.
    
    Returns:
        pd.DataFrame: dataset filtré et nettoyé.
    """
    # Charger dataset
    df = pd.read_parquet(path) if path.endswith(".parquet") else pd.read_csv(path)
    
    # Filtrer sur repos populaires
    if "stars" in df.columns:
        df = df[df["stars"] >= min_stars]
    
    # Nettoyer colonnes de dates
    df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")
    df["merged_at"] = pd.to_datetime(df["merged_at"], errors="coerce")
    
    return df

if __name__ == "__main__":
    dataset = load_dataset("pull_request.parquet")
    print("Dataset chargé :", dataset.shape)
