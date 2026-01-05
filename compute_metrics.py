"""
compute_metrics.py
------------------
Script pour calculer les métriques définies dans les RQs.
"""

import pandas as pd

def compute_acceptance_rate(df: pd.DataFrame) -> float:
    """Calcule le taux d'acceptation des PRs."""
    return (df["state"] == "merged").mean()

def compute_task_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """Retourne la distribution des PRs par type de tâche et état."""
    return df.groupby(["pr_task_type", "state"]).size().unstack(fill_value=0)

def compute_review_time(df: pd.DataFrame) -> float:
    """Calcule le temps moyen de review en jours."""
    df["review_time"] = (df["merged_at"] - df["created_at"]).dt.days
    return df["review_time"].mean()

if __name__ == "__main__":
    df = pd.read_parquet("pull_request.parquet")
    print("Taux d'acceptation :", round(compute_acceptance_rate(df)*100, 2), "%")
    print("Distribution par tâche :\n", compute_task_distribution(df))
    print("Temps moyen de review :", compute_review_time(df), "jours")
