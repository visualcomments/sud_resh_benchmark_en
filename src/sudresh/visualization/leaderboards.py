from __future__ import annotations

from typing import Sequence

import matplotlib.pyplot as plt
import pandas as pd


def plot_leaderboard(df: pd.DataFrame, metrics: Sequence[str] = ("evaluation.accuracy", "evaluation.completeness", "evaluation.clarity")) -> plt.Figure:
    """Plot a bar chart of model-level scores for the given metrics.

    Parameters
    ----------
    df:
        DataFrame with columns ``model_name`` and the requested metrics.
    metrics:
        Iterable of metric column names to display.

    Returns
    -------
    matplotlib.figure.Figure
        The created figure.
    """

    grouped = df.groupby("model_name")[list(metrics)].mean().reset_index()
    fig, ax = plt.subplots()
    x = range(len(grouped))
    width = 0.25
    for i, m in enumerate(metrics):
        ax.bar([xi + i * width for xi in x], grouped[m], width=width, label=m)

    ax.set_xticks([xi + width for xi in x])
    ax.set_xticklabels(grouped["model_name"], rotation=45, ha="right")
    ax.set_ylabel("Score")
    ax.set_title("Model-level leaderboard")
    ax.legend()
    fig.tight_layout()
    return fig
