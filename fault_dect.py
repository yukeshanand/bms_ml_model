import pandas as pd
df=pd.read_csv('battery_dataset.csv')
print(df['Fault_Status'].value_counts())