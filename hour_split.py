import csv
import pandas as pd

df = pd.read_csv('jan-11-2024-26-roots-data.csv')

def hour_split(s):
    hour = s.split(':')[0]
    time = hour + ':00:00'
    return time


df['Hour'] = df['Time'].apply(lambda s: hour_split(s))

df.to_csv('jan-11-2024-26-roots-data-updated.csv')
