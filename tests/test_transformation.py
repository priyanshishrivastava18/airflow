import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
from scripts.transformation import transform_data


# =========================
# 🧪 TEST: Remove Duplicates
# =========================
def test_transform_removes_duplicates():
    data = {
        "Name": ["A", "A"],
        "Age": [20, 20]
    }
    df = pd.DataFrame(data)

    result = transform_data(df)

    assert len(result) == 1


# =========================
# 🧪 TEST: Lowercase Columns
# =========================
def test_transform_lowercase_columns():
    df = pd.DataFrame({
        "Name": ["A"],
        "Age": [20]
    })

    result = transform_data(df)

    assert "name" in result.columns
    assert "age" in result.columns


# =========================
# 🧪 TEST: Null Handling
# =========================
def test_transform_fill_nulls():
    df = pd.DataFrame({
        "name": ["A", None],
        "age": [None, 25]
    })

    result = transform_data(df)

    # No nulls
    assert result["name"].isnull().sum() == 0
    assert result["age"].isnull().sum() == 0

    # Correct replacement values
    assert "unknown" in result["name"].values
    assert 0 in result["age"].values


# =========================
# 🧪 TEST: No Column Loss
# =========================
def test_transform_preserves_columns():
    df = pd.DataFrame({
        "Name": ["A"],
        "Age": [20]
    })

    result = transform_data(df)

    assert len(result.columns) == 2