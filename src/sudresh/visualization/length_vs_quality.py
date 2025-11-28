from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd


def plot_length_vs_quality(df: pd.DataFrame, quality_col: str = "overall", length_col: str = "output_len") -> plt.Figure:
    """Plot quality vs. length as a scatter plot at the model level."""

    grouped = df.groupby("model_name")[[quality_col, length_col]].mean().reset_index()
    fig, ax = plt.subplots()
    ax.scatter(grouped[length_col], grouped[quality_col])
    for _, row in grouped.iterrows():
        ax.annotate(row["model_name"], (row[length_col], row[quality_col]))
    ax.set_xlabel("Mean length")
    ax.set_ylabel("Mean quality")
    ax.set_title("Quality–length trade-off")
    fig.tight_layout()
    return fig
