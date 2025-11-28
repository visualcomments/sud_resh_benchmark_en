from pathlib import Path

import pandas as pd
import pytest

from sudresh import data_loading


def test_compute_overall_score_shapes():
    # Create a small dummy DataFrame
    df = pd.DataFrame(
        {
            "evaluation.accuracy": [5, 7],
            "evaluation.completeness": [6, 8],
            "evaluation.clarity": [7, 9],
        }
    )
    out = data_loading.compute_overall_score(df)
    assert "overall" in out.columns
    assert pytest.approx(out.loc[0, "overall"]) == (5 + 6 + 7) / 3
