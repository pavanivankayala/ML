# -*- coding: utf-8 -*-
"""
Created on Thu Jan  8 10:24:35 2026

@author: pavan
"""

import pandas as pd

df = pd.DataFrame({
    'Name': ['A', 'B', 'C', 'D', 'E'],
    'Marks': [45, 67, 89, 56, 78]
})

print(df)
print(df['Marks'])
print(df['Marks'].mean())
print(df['Marks'].max())
print(df['Marks'].min())
print(df[df['Marks'] > 60])

