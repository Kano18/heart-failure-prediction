"""
Utility helpers for Heart Failure Prediction.
"""
from pathlib import Path
import pandas as pd

def load_data(filename: str = "hf_dataset.csv") -> pd.DataFrame:
    """Load CSV from data/ folder."""
    path = Path("data") / filename
    return pd.read_csv(path)
