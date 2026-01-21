# -*- coding: utf-8 -*-
"""
Created on Thu Jan 15 10:19:22 2026

@author: pavan
"""

#Passenger Analysis Based on Age, Fare & Survival
#How many passengers were children (Age < 12)
import pandas as pd
df = pd.read_csv("train.csv")
children = df[df["Age"] < 12]
print("Number of children:", len(children))

#b. How many passengers were senior citizens (Age ≥ 60)
seniors = df[df["Age"] >= 60]
print("Number of senior citizens:", len(seniors))

#c. How many passengers were above 60 and paid fare > 100
senior_high_fare = df[(df["Age"] >= 60) & (df["Fare"] > 100)]
print("Seniors with fare > 100:", len(senior_high_fare))

#d. Compare survival rates across these groups
print("Children survival:")
print(children["Survived"].value_counts())

print("Senior citizens survival:")
print(seniors["Survived"].value_counts())
