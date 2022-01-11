"""
Day 065 - Smart Data Deduplication
src/fuzzy_blocker.py

Implements local fuzzy string matching (using thefuzz) to find candidate duplicate row pairs.
"""

import pandas as pd
from thefuzz import fuzz
from typing import List, Tuple

def get_candidate_pairs(df: pd.DataFrame, key_col: str, threshold: int = 70) -> List[Tuple[int, int]]:
    """
    Computes fuzzy distances between all pairs of rows in key_col.
    Returns list of candidate index pairs (i, j) that score above the threshold.
    """
    candidates = []
    n = len(df)
    
    # Simple nested comparison (O(N^2) but constrained by dataset size and fuzzy threshold)
    for i in range(n):
        val_i = str(df.iloc[i][key_col]) if pd.notna(df.iloc[i][key_col]) else ""
        if not val_i.strip():
            continue
            
        for j in range(i + 1, n):
            val_j = str(df.iloc[j][key_col]) if pd.notna(df.iloc[j][key_col]) else ""
            if not val_j.strip():
                continue
                
            score = fuzz.token_set_ratio(val_i, val_j)
            if score >= threshold:
                candidates.append((df.index[i], df.index[j]))
                
    return candidates
