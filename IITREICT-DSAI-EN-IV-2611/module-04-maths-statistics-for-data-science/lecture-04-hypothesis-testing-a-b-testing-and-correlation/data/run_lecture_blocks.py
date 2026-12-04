import pandas as pd
from scipy import stats
ab=pd.read_csv('data/ola_eta_ab.csv')
a=ab.loc[ab.variant=='A','booked']
b=ab.loc[ab.variant=='B','booked']
print('=== T1 ===')
print(round(a.mean(),3), round(b.mean(),3))
print('=== T2 ===')
print(round(float(stats.ttest_ind(a,b,equal_var=False).pvalue),4))
print('=== Closing ===')
print(int(ab.shape[0]))
