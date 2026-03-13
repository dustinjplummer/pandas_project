import pandas as pd

df = pd.read_json('./cars.json')

print(df.dtypes)

print(df.info())

print(df.describe())

print(df.describe(include='all'))