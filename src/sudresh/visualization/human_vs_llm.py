from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd


def plot_human_vs_llm(df: pd.DataFrame, human_col: str, llm_col: str) -> plt.Figure:
    """Scatter plot comparing human scores to LLM-as-a-Judge scores."""

    fig, ax = plt.subplots()
    ax.scatter(df[llm_col], df[human_col])
    ax.set_xlabel(f"LLM judge ({llm_col})")
    ax.set_ylabel(f"Human ({human_col})")
    ax.set_title("Human vs. LLM judge")
    fig.tight_layout()
    return fig
