#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import numpy as np
from numpy import array as nparr

units_list = [22, 31, 28, 35, 40]
units = nparr(units_list)
print("=== T1 import and array ===")
print(type(units).__name__, units.shape, units.dtype)

week_a = np.array([22, 31, 28, 35, 40])
week_b = np.array([20, 29, 30, 33, 38])
diff = week_a - week_b
print("=== T2 elementwise ===")
print(diff[0], diff[-1], int(diff.sum()))

bonus = []
for v in units_list:
    bonus.append(v + 5)
arr_bonus = np.array(units_list) + 5
print("=== T3 loop vs vector ===")
print(bonus[0], arr_bonus[0], arr_bonus[-1])

print("=== T4 slice step ===")
print(units[0], units[1:4], units[::2])

zones = np.array([[10, 12], [8, 9], [11, 13]])
adjust = np.array([1, 2])
print("=== T5 broadcast ===")
print((zones + adjust).shape)
print((zones[:, 0:1] + adjust.reshape(1, 2)).shape)

ten = np.array(units_list * 2)
print("=== closing mean ===")
print(round(float(ten.mean()), 1))