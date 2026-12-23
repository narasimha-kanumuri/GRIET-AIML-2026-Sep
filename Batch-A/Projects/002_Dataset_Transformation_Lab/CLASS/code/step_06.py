import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                 # no display needed
import matplotlib.pyplot as plt


APPS = ["Chat", "Video", "Study", "Games"]
df = pd.read_csv("day02_usage.csv")
#APPS = df.columns
usage = df[APPS].to_numpy()
days  = df["Day"].to_numpy()
per_day = usage.sum(axis=1)
shares  = usage / per_day[:, None] * 100
#(30,4)/(30,) 
#per_day[None,:]
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 8))

#enumerate (420, APPS)
#p = enumerate(APPS)
#print(next(p))

for i, app in enumerate(APPS):
    ax1.plot(days, usage[:, i], marker="o", markersize=3, linewidth=1.6, label=app)


peak_day = int(per_day.argmax())
ax1.annotate(f"busiest day: {days[peak_day]}",
             xy=(days[peak_day], usage[peak_day].max()),
             xytext=(days[peak_day] + 1, usage[peak_day].max() + 25),
             arrowprops=dict(arrowstyle="->"))

ax1.set_title("Daily minutes per app - 30 days", fontsize=13, fontweight="bold")
ax1.set_xlabel("Day")
ax1.set_ylabel("Minutes")
ax1.legend(ncol=4, frameon=False)
ax1.grid(alpha=0.3)

fig.savefig("uhgijhbk.png")