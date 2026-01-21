# -*- coding: utf-8 -*-
"""
Created on Thu Jan 15 09:48:54 2026

@author: pavan
"""
#For numeric columns, display: Min, Max, Mean, Median, Standard Deviation 
import pandas as pd
df = pd.read_csv("train.csv")
stats = df.describe()
mode = df.select_dtypes(include='number').mode()
print("Minimum:\n", stats.loc["min"])
print("\nMaximum:\n", stats.loc["max"])
print("\nMean:\n", stats.loc["mean"])
print("\nMedian:\n", stats.loc["50%"])
print("\nMode:\n",mode)
print("\nStandard Deviation:\n", stats.loc["std"])
