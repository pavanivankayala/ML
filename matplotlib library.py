# -*- coding: utf-8 -*-
"""
Created on Thu Jan  8 10:13:57 2026

@author: pavan
"""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ml.csv")

plt.plot(df["Name"], df["Marks"])
plt.xlabel("Name")
plt.ylabel("Marks")
plt.title("students vs marks")
plt.show()
