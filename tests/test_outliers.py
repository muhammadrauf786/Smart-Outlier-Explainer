import sys
import pandas as pd
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from stat_detector import find_zscore_outliers

def test_zscore_detection():
    # Make a series with clear outlier (mean=10, std=1, val=100)
    df = pd.DataFrame({
        "Values": [10, 11, 9, 10, 100, 10, 11, 9, 10, 11],
        "Date": ["2023-01-01"]*10,
        "Store": ["A"]*10
    })
    
    is_outlier, passed = find_zscore_outliers(df, "Values", threshold=2.0)
    
    assert is_outlier.sum() == 1
    assert is_outlier.iloc[4] is True
    assert passed is True
