# Name: Ansh Tiwari
# ERP ID: RU-25-10235
# Unit: 5
# Question Number: 5.3

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

BASE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(11)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.array([220, 235, 250, 240, 270, 290, 310, 305, 320, 340, 360, 400]) * 1000
expenses = (revenue * rng.uniform(0.62, 0.78, 12)).round(-2)
ad_spend = (revenue * rng.uniform(0.04, 0.09, 12)).round(-2)
df = pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses, "AdSpend": ad_spend})
df["Profit"] = df["Revenue"] - df["Expenses"]
categories = {"Electronics": 520000, "Clothing": 410000, "Grocery": 680000, "Books": 190000, "Toys": 260000}
order_values = rng.gamma(shape=5, scale=40, size=500)

print(df.to_string(index=False))

k_fmt = FuncFormatter(lambda x, _: f"{x / 1000:.0f}K")

fig, axes = plt.subplots(2, 2, figsize=(14, 9))
fig.suptitle("Executive Business Analytics Dashboard - FY 2026", fontsize=18, fontweight="bold")

ax = axes[0, 0]
ax.plot(df["Month"], df["Revenue"], marker="o", color="#2E86AB", linewidth=2, label="Revenue")
ax.plot(df["Month"], df["Expenses"], marker="s", color="#E4572E", linewidth=2, label="Expenses")
ax.set_title("Monthly Revenue vs Expenses")
ax.set_xlabel("Month")
ax.set_ylabel("Amount (Rs.)")
ax.yaxis.set_major_formatter(k_fmt)
ax.grid(alpha=0.3)
ax.legend()

ax = axes[0, 1]
sc = ax.scatter(df["AdSpend"], df["Profit"], c=range(12), cmap="viridis", s=90, edgecolor="black", label="Month")
m, c = np.polyfit(df["AdSpend"], df["Profit"], 1)
xs = np.linspace(df["AdSpend"].min(), df["AdSpend"].max(), 50)
ax.plot(xs, m * xs + c, "r--", label="Trend line")
ax.set_title("Ad Spend vs Profit")
ax.set_xlabel("Ad Spend (Rs.)")
ax.set_ylabel("Profit (Rs.)")
ax.xaxis.set_major_formatter(k_fmt)
ax.yaxis.set_major_formatter(k_fmt)
ax.grid(alpha=0.3)
ax.legend()
fig.colorbar(sc, ax=ax, label="Month index (0=Jan)")

ax = axes[1, 0]
bars = ax.bar(categories.keys(), categories.values(),
              color=["#2E86AB", "#F6AE2D", "#55A868", "#9B5DE5", "#E4572E"], label="Category sales")
ax.bar_label(bars, labels=[f"{v / 1000:.0f}K" for v in categories.values()], padding=3)
ax.set_ylim(0, max(categories.values()) * 1.2)
ax.set_title("Category-wise Sales")
ax.set_xlabel("Category")
ax.set_ylabel("Sales (Rs.)")
ax.yaxis.set_major_formatter(k_fmt)
ax.grid(axis="y", alpha=0.3)
ax.legend()

ax = axes[1, 1]
ax.hist(order_values, bins=20, color="#8E7DBE", edgecolor="white", label="Orders")
ax.axvline(order_values.mean(), color="red", linestyle="--", label=f"Mean = Rs.{order_values.mean():.0f}")
ax.set_title("Order Value Distribution")
ax.set_xlabel("Order value (Rs.)")
ax.set_ylabel("Number of orders")
ax.grid(alpha=0.3)
ax.legend()

fig.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig(os.path.join(BASE, "dashboard.png"), dpi=200)
print("\nSaved dashboard.png")
plt.close(fig)
