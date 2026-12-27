import pandas as pd

def validate_columns(df, required_columns):
    actual_columns = set(df.columns)
    missing_columns = set(required_columns) - actual_columns

    is_valid = not missing_columns

    result = {
        "is_valid": is_valid,
        "missing_columns": sorted(missing_columns)
    }

    return result





    
