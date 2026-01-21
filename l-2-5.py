# -*- coding: utf-8 -*-
"""
Created on Thu Jan 15 10:10:33 2026

@author: pavan
"""
#Find how many rows have at least one NA
import pandas as pd
df = pd.read_csv("train.csv")
print(df.isnull())

#Calculate total number of missing values and fill the missing value
total_missing = df.isnull().sum().sum()
print("Total missing values:", total_missing)
df["Age"] = df["Age"].fillna(df["Age"].median())

#Percentage of the dataset containing missing values
total_cells = df.shape[0] * df.shape[1]
missing_percentage = (total_missing / total_cells) * 100
print("Percentage of missing values:", missing_percentage)

#Display missing value count column-wise
print("Missing values in each column:")
print(df.isnull().sum())
