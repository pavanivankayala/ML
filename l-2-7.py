# -*- coding: utf-8 -*-
"""
Created on Wed Jan 21 18:26:08 2026

@author: pavan
"""

import pandas as pd
df = pd.read_csv("train.csv")
df.head()

#a Survival count of males vs females
survival_gender = df.groupby('Sex')['Survived'].value_counts()
print(survival_gender)

#b Filter all female passengers in 1st class
female_1st_class = df[(df['Sex'] == 'female') & (df['Pclass'] == 1)]
female_1st_class.head()

#c Survival count by passenger class (Pclass)
survival_pclass = df.groupby('Pclass')['Survived'].value_counts()
print(survival_pclass)

#d Identify which category has the highest survival rate
survival_rate = df.groupby('Pclass')['Survived'].mean()
print(survival_rate)
