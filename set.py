import pandas as pd
import numpy as np

df = pd.read_csv("data.csv")

df["Price_per_sqft"] = df["Price"] / df["Size_sqft"]

df["Listing_month"] = pd.to_datetime(
    df["Listing_date"]
).dt.month

df["is_new_construction"] = np.where(
    df["Year Built"] >= 2000,
    1,
    0
)

print(df)