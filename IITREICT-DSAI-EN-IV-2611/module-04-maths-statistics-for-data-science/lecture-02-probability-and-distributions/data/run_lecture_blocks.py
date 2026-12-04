import pandas as pd
df=pd.read_csv('data/airtel_drop_events.csv')
print('=== T1 ===')
print(round(df.dropped_call.mean(),3))
print('=== T2 ===')
print(round(df.loc[df.metro=='Delhi','dropped_call'].mean(),3))
print('=== Closing ===')
print(int(df.shape[0]))
