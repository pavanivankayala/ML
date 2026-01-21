# -*- coding: utf-8 -*-
"""
Created on Wed Jan 21 18:30:16 2026

@author: pavan
"""

import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("train.csv")
df.head()
plt.hist(df['Age'].dropna(), bins=30)
plt.xlabel("Age")
plt.ylabel("Number of Passengers")
plt.title("Age Distribution of Passengers")
plt.show()
