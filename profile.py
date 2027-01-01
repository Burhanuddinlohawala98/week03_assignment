import pandas as pd

df = pd.read_csv("sales_raw.csv")

with open("profile.txt", "w") as f:
    f.write(f"Rows and columns: {df.shape}\n\n")

    f.write(f"Data types:\n{df.dtypes}\n\n")

    f.write(f"Missing:\n{df.isna().sum()}\n\n")

    f.write(f"Duplicates: {df.duplicated().sum()}\n\n")

    f.write(f"Cities:\n{df['city'].value_counts()}\n")