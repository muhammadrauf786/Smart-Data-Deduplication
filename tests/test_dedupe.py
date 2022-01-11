import sys
import pandas as pd
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from fuzzy_blocker import get_candidate_pairs
from ai_resolver import deduplicate_dataset

def test_fuzzy_candidate_blocking():
    df = pd.DataFrame({
        "Name": ["John Doe", "J. Doe", "Alice Smith", "Bob Jones"]
    })
    
    pairs = get_candidate_pairs(df, "Name", threshold=70)
    assert (0, 1) in pairs or (1, 0) in pairs
    assert len(pairs) == 1

def test_deduplicate_dataset_flow():
    df = pd.DataFrame({
        "Name": ["John Doe", "J. Doe", "Alice Smith"],
        "Age": [30, None, 25]
    })
    
    # Under mock settings, John Doe and J. Doe are recognized as duplicates
    res = deduplicate_dataset(df, "Name", threshold=70, survivorship="completeness")
    assert len(res) == 2
    assert "John Doe" in res["Name"].values or "J. Doe" in res["Name"].values
