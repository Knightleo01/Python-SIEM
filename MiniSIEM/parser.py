import pandas as pd

df = pd.read_csv(
    "logs-windows.csv",
    encoding="utf-8"
)

print(df.columns)