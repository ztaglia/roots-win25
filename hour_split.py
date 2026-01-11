import csv
import pandas as pd

df = pd.read_csv('items-2025-08-01-2025-12-19.csv')

def hour_split(s):
    hour = s.split(':')[0]
    time = hour + ':00:00'
    return time

def month_split(d):
    month = d.split('-')[1]
    return month

df['Hour'] = df['Time'].apply(lambda s: hour_split(s))

df['Month'] = df['Date'].apply(lambda m: month_split(m))
num_unique_workdays_per_month = df.groupby('Month')['Date'].nunique()
df['Num Unique Workdays Per Month'] = df['Month'].apply(lambda m: num_unique_workdays_per_month[m])

df.to_csv('items-updated-2025-08-01-2025-12-19.csv')
