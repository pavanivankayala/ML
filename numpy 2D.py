# -*- coding: utf-8 -*-
"""
Created on Thu Jan  8 09:57:58 2026

@author: pavan
"""

import numpy as np
a = np.array([[1, 2], [3, 4]])
b=np.array([[3, 4], [5, 6]])
print(a)
print(a+b)
print(a-b)
print(a.T)
print(b.T)
print(np.dot(a, b))