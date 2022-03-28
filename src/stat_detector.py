"""
Day 071 - Smart Outlier Explainer
src/stat_detector.py

Uses statistical z-scores to isolate outlier rows.
Validates the presence of context columns.
"""

import pandas as pd
import numpy as np
from scipy import stats
from typing import List, Tuple

def find_zscore_outliers(df: pd.DataFrame, num_col: str, threshold: float = 3.0) -> Tuple[pd.Series, bool]:
    """
    Computes absolute z-scores for numeric column.
    Returns boolean series where True indicates outliers, and whether context validation checks passed.
    """
    if num_col not in df.columns:
        return pd.Series([False]*len(df), index=df.index), False
        
    # Check context columns count (must have at least 2 non-numeric or date columns)
    context_cols = [
        col for col in df.columns 
        if col != num_col and (df[col].dtype == "object" or "date" in col.lower() or "time" in col.lower())
    ]
    
    passed_validation = len(context_cols) >= 2
    
    # Calculate z-score
    col_data = df[num_col].dropna()
    if len(col_data) < 3:
        return pd.Series([False]*len(df), index=df.index), passed_validation
        
    z_scores = np.abs(stats.zscore(col_data))
    outlier_indices = col_data.index[z_scores > threshold]
    
    is_outlier = pd.Series([False]*len(df), index=df.index)
    is_outlier.loc[outlier_indices] = True
    
    return is_outlier, passed_validation
