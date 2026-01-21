# -*- coding: utf-8 -*-
"""
Created on Thu Jan 15 10:02:10 2026

@author: pavan
"""

#For categorical columns, display: Top 5 most frequent values and their counts 

import pandas as pd
df = pd.read_csv("train.csv")
print(df["Name"].value_counts().head(5))
