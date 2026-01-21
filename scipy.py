# -*- coding: utf-8 -*-
"""
Created on Thu Jan  8 10:07:11 2026

@author: pavan
"""

from scipy import integrate

result, error = integrate.quad(lambda x: x**2, 0, 3)
print(result)
