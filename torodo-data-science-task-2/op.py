from pathlib import Path
import pandas as pd

folder = Path(__file__).parent  # works whichever folder you run it from

for path in sorted(folder.glob("*.csv")):
    df = pd.read_csv(path)
    print(f"\n=== {path.name} {df.shape} ===")
    print(df.head())
    print(df.dtypes)
    print("Missing values:\n", df.isna().sum())
    print("Duplicate rows:", df.duplicated().sum())