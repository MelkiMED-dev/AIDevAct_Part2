"""
visualize_results.py
--------------------
Script pour générer les visualisations des résultats.
"""

import pandas as pd
import matplotlib.pyplot as plt

def plot_acceptance(df: pd.DataFrame):
    """Histogramme des états des PRs."""
    df["state"].value_counts().plot(kind="bar", color=["green", "red", "orange"])
    plt.title("Distribution des états des PRs")
    plt.xlabel("État")
    plt.ylabel("Nombre de PRs")
    plt.show()

def plot_task_distribution(df: pd.DataFrame):
    """Bar chart des PRs par type et état."""
    task_counts = df.groupby(["pr_task_type", "state"]).size().unstack(fill_value=0)
    task_counts.plot(kind="bar", stacked=True)
    plt.title("PRs par type et état")
    plt.xlabel("Type de tâche")
    plt.ylabel("Nombre de PRs")
    plt.show()

def plot_review_time(df: pd.DataFrame):
    """Boxplot du temps de review par état."""
    df["review_time"] = (df["merged_at"] - df["created_at"]).dt.days
    df.boxplot(column="review_time", by="state")
    plt.title("Temps de review par état de PR")
    plt.suptitle("")
    plt.ylabel("Jours")
    plt.show()

if __name__ == "__main__":
    df = pd.read_parquet("pull_request.parquet")
    plot_acceptance(df)
    plot_task_distribution(df)
    plot_review_time(df)
