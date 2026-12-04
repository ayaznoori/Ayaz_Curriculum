import pandas as pd
pop=pd.read_csv('data/jio_plan_population.csv')
s=pd.read_csv('data/jio_plan_sample.csv')
print('=== T1 ===')
print(round(pop.satisfaction.mean(),2), round(s.satisfaction.mean(),2))
print('=== Closing ===')
print(len(s))
