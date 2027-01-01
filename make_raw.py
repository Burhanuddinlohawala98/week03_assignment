import pandas as pd, numpy as np

rng = np.random.default_rng(42)

n = 1000
df = pd.DataFrame({
"order_id": range(1, n + 1),
"city": rng.choice(["Chennai","Mumbai","Delhi","Kolkata"], n),
"amount": rng.integers(100, 5000, n).astype(str)})
df.loc[::50, "city"] = " chennai "
df.loc[::97, "amount"] = None
df.loc[::120, "amount"] = "abc"
df = pd.concat([df, df.head(20)])
df.to_csv("sales_raw.csv", index=False)