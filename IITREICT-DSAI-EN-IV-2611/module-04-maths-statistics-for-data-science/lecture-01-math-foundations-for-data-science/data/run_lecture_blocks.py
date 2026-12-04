import numpy as np
import pandas as pd
df=pd.read_csv('data/groww_sip_returns.csv')
v=np.array([df.sip_inr.iloc[0],df.volume.iloc[0]])
w=np.array([df.sip_inr.iloc[1],df.volume.iloc[1]])
print('=== T1 ===')
print(round(float(np.dot(v,w)/(np.linalg.norm(v)*np.linalg.norm(w))),3))
print('=== Closing ===')
print(round(float(df.monthly_return_pct.mean()),2))
