#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import numpy as np

servings_list = [140, 185, 160, 172, 198]
servings_arr = np.array(servings_list)
print("=== T1 list vs array type ===")
print(type(servings_list[-1]).__name__, type(servings_arr[-1]).__name__)
print("shape", servings_arr.shape, "dtype", servings_arr.dtype)

print("=== T1 index slice ===")
print(servings_arr[0], servings_arr[1:3])

all_servings = np.array([140, 185, 160, 172, 198, 205, 190, 210, 188, 176])
print("=== T2 from list ===")
print(len(all_servings), all_servings[2], all_servings[-1])

print("=== T3 vector add ten ===")
bonus = all_servings + 10
print(bonus[0], bonus[-1], bonus.mean())

print("=== T3 broadcast scalar ===")
scaled = all_servings * 1.05
print(round(float(scaled[0]), 1), round(float(scaled.mean()), 1))

blocks = np.array([140, 150, 160])
adjust = np.array([[0], [5], [10]])
print("=== T3 broadcast columns ===")
print((blocks.reshape(3, 1) + adjust).ravel()[:5])

full = np.array([120, 132, 145, 150, 160, 158, 170, 180, 175, 190, 200, 210])
print("=== T4 mean metric ===")
print("mean", round(float(full.mean()), 1))
print("max", int(full.max()), "above_170", int((full > 170).sum()))