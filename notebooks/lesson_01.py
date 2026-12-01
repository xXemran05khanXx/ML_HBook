import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data/house_prices.csv")

X = df[["area","bedrooms","age"]]
Y = df["price"]

print("\nFeatures (X):")
print(X.head())

print("\nTarget (Y):")
print(Y.head())

print("\nFeature shape:", X.shape)
print("Target shape:", Y.shape)