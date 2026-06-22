import pandas as pd
df =pd.read_csv('battery_dataset.csv')
print(df.head())
print(df.describe())    
print(df.info())