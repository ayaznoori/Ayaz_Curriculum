import pandas as pd
df=pd.read_csv('data/blinkit_zone_deliveries.csv')
print('=== T1 ===')
print(round((df.on_time=='yes').mean()*100,1))
print('=== Closing ===')
print(int(df.shape[0]))
