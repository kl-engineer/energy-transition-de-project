import pandas as pd

from src.validation import validate_columns

def test_validate_columns_all_present():
    required_columns = {"country", "year"}

    df = pd.DataFrame({
        "country": ["Poland"],
        "year": [2025],
        "co2": [8.2]
    })

    result = validate_columns(df, required_columns)
    
    assert result["is_valid"] == True
    assert result["missing_columns"] == []


