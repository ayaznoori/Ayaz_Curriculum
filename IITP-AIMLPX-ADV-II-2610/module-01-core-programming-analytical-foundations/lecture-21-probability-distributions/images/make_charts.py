import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
fig, ax = plt.subplots(figsize=(7,4), dpi=200)
xs=np.arange(0,5)
p=0.08;n=12
ax.bar(xs, stats.binom.pmf(xs,n,p), color="#2563eb")
ax.set_xlabel("late stops k"); ax.set_ylabel("probability")
fig.tight_layout(); fig.savefig("01_binomial_pmf.png"); plt.close()
x=np.linspace(-3,3,200)
ax=plt.subplots(figsize=(7,4), dpi=200)[1]
ax.plot(x, stats.norm.pdf(x))
ax.axvline(1, color="#dc2626"); ax.set_title("z=1 on standard normal")
fig=ax.figure; fig.tight_layout(); fig.savefig("02_normal_curve_z.png"); plt.close()
