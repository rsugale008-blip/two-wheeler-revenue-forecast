import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import os

os.makedirs("data/output", exist_ok=True)

# ── Load Master Dataset ──
df = pd.read_csv(
    "data/processed/master_dataset.csv",
    parse_dates=["Date"], index_col="Date"
)
print(f"✅ Loaded {len(df)} months of data")

# ── Calculate 12-Month Moving Average ──
df["MA_12"] = df["TwoWheeler_Registrations"].rolling(12).mean()

# ── Last 12 months average as base ──
last_12_avg = df["TwoWheeler_Registrations"].iloc[-12:].mean()
base_asp    = 90_000  # ₹

# ── Forecast Dates (next 12 months) ──
last_date = df.index[-1]
future_dates = pd.date_range(
    last_date + pd.offsets.MonthBegin(1),
    periods=12, freq="MS"
)

# ── 3 Scenarios ──
scenarios = {
    "Bull 🟢": {"vol": 0.12, "asp": 0.05, "color": "#22c55e"},
    "Base 🟡": {"vol": 0.07, "asp": 0.03, "color": "#eab308"},
    "Bear 🔴": {"vol": 0.00, "asp": 0.01, "color": "#ef4444"},
}

results = {}
print("\n📊 12-Month Revenue Forecast (₹ Crore)\n" + "="*45)

for name, p in scenarios.items():
    vols, revs = [], []
    for i in range(12):
        vol = last_12_avg * ((1 + p["vol"]) ** (1/12)) ** (i+1)
        asp = base_asp   * ((1 + p["asp"]) ** (1/12)) ** (i+1)
        rev = (vol * asp) / 1e7
        vols.append(round(vol))
        revs.append(round(rev, 1))

    results[name] = pd.DataFrame({
        "Date": future_dates,
        "Forecast_Volume": vols,
        "Forecast_Rev_Cr": revs
    }).set_index("Date")

    annual = sum(revs)
    print(f"  {name:10s}: ₹{annual:>10,.0f} Cr/year")

# ── Plot ──────────────────────────────────────────
fig, axes = plt.subplots(2, 1, figsize=(14, 10))
fig.suptitle(
    "Two-Wheeler Revenue Forecast — India\nPortfolio Case Study · Public Data Only",
    fontsize=14, fontweight="bold", y=0.98
)

# Chart 1: Historical + Forecast Volume
ax1 = axes[0]
ax1.plot(df.index, df["TwoWheeler_Registrations"],
         color="#3b82f6", linewidth=1.5, label="Historical Registrations")
ax1.plot(df.index, df["MA_12"],
         color="#f97316", linewidth=2, linestyle="--", label="12M Moving Avg")

for name, p in scenarios.items():
    ax1.plot(results[name].index, results[name]["Forecast_Volume"],
             color=p["color"], linewidth=2, linestyle=":", label=f"Forecast {name}")

ax1.axvline(x=df.index[-1], color="gray", linestyle="--", alpha=0.5)
ax1.set_title("Monthly Registrations + 12-Month Forecast", fontweight="bold")
ax1.set_ylabel("Units Registered")
ax1.legend(fontsize=8)
ax1.grid(alpha=0.3)
ax1.xaxis.set_major_formatter(mdates.DateFormatter("%b'%y"))
ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=6))
plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)

# Chart 2: Estimated Revenue
ax2 = axes[1]
ax2.bar(df.index, df["Est_Revenue_Cr"],
        color="#3b82f6", alpha=0.6, width=20, label="Historical Est. Revenue")

for name, p in scenarios.items():
    ax2.plot(results[name].index, results[name]["Forecast_Rev_Cr"],
             color=p["color"], linewidth=2.5, marker="o",
             markersize=4, label=f"{name}")

ax2.axvline(x=df.index[-1], color="gray", linestyle="--", alpha=0.5)
ax2.set_title("Estimated Revenue (₹ Crore) + Scenarios", fontweight="bold")
ax2.set_ylabel("₹ Crore")
ax2.legend(fontsize=8)
ax2.grid(alpha=0.3)
ax2.xaxis.set_major_formatter(mdates.DateFormatter("%b'%y"))
ax2.xaxis.set_major_locator(mdates.MonthLocator(interval=6))
plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45)

plt.tight_layout()
chart_path = "data/output/revenue_forecast.png"
plt.savefig(chart_path, dpi=150, bbox_inches="tight")
print(f"\n📊 Chart saved → {chart_path}")

# ── Save forecast CSVs ──
for name, res in results.items():
    clean = name.split()[0].lower()
    res.to_csv(f"data/output/forecast_{clean}.csv")

print("\n🎉 ALL DONE! Your portfolio forecast is complete!")
print("   05Check data/output/ for your charts and CSVs")