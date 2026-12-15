import pandas as pd

def category_summary(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("category").agg(
        count=("name", "count"),
        total_size=("size_bytes", "sum")
    ).reset_index()
