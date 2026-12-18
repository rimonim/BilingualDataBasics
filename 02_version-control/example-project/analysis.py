import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from statsmodels.nonparametric.smoothers_lowess import lowess


dat = pd.read_csv("data.csv")

dat["holiday"] = dat["holiday"].map({0: "No", 1: "Yes"}).astype("category").cat.set_categories(["No", "Yes"])
dat["temp"] = dat["temp"] * 41

dat["log_casual"] = np.log(dat["casual"])

fig, ax = plt.subplots(figsize=(8, 5))

style = {
    "No": {"color": "#1f77b4", "marker": "o"},
    "Yes": {"color": "#d62728", "marker": "^"},
}

for label in ["No", "Yes"]:
    subset = dat.loc[dat["holiday"] == label]
    ax.scatter(
        subset["temp"],
        subset["log_casual"],
        c=style[label]["color"],
        marker=style[label]["marker"],
        alpha=0.75,
        label=label,
    )

smoothed = lowess(
    endog=dat["log_casual"],
    exog=dat["temp"],
    frac=0.3,
    return_sorted=True,
)

ax.plot(smoothed[:, 0], smoothed[:, 1], color="black", linewidth=2)

ax.set_xlabel("Temperature")
ax.set_ylabel("Number of Casual Users")
ax.xaxis.set_major_formatter(FuncFormatter(lambda val, pos: f"{val:.0f}°"))
ax.legend(title="Holiday")
ax.grid(alpha=0.25)

plt.tight_layout()
plt.show()
