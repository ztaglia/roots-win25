import pandas as pd
import csv
from pathlib import Path
import os

folder = Path('items-2024-01-11-2025-01-11')
folder_b = Path('items-2025-01-11-2026-01-12')

files = list(folder.glob('*.csv')) + list(folder_b.glob('*.csv'))

df = pd.read_csv(files[0])

for file in files[1:]: 
    df = pd.concat([df, pd.read_csv(file)])

df.to_csv('jan-11-2024-26-roots-data.csv')
    