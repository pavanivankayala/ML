# -*- coding: utf-8 -*-
"""
Created on Wed Jan 21 18:29:10 2026

@author: pavan
"""

import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("train.csv")
df.head()

df['Survived'].value_counts().plot(kind='bar')
plt.xlabel("Survival Status (0 = No, 1 = Yes)")
plt.ylabel("Number of Passengers")
plt.title("Survival Count of Passengers")
plt.show()
