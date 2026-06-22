import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('battery_dataset.csv')
df['Timestamp'] = pd.to_datetime(df['Timestamp'])

plt.plot(df['Timestamp'], df['Voltage'])
plt.xlabel('Time')
plt.ylabel('Voltage')
plt.title('Voltage vs Time')
plt.show()