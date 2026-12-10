import pandas as pd


def first_look(df):
    """Return (shape, summary) where summary has one row per column of df."""
    shape = df.shape
    column = df.columns.tolist()  
    dtype = df.dtypes.astype(str).tolist()
    missing = df.isnull().sum().tolist()
    unique = df.nunique().tolist()
    summary = pd.DataFrame({
    "column": column,
    "dtype": dtype,
    "missing": missing,
    "unique": unique
})
    return shape,summary

