import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

print("Loading all 3 datasets...")

# ── Load Dataset 1: Yahoo Finance (Commodities) ──
commodities = pd.read_csv(
    "data/processed/commodities_monthly.csv",
    parse_dates=["Date"], index_col="Date"
)
print(f"  ✅ Commodities : {len(commodities)} months")

# ── Load Dataset 2: RBI (Repo Rate + CPI) ──
rbi = pd.read_csv(
    "data/processed/rbi_monthly.csv",
    parse_dates=["Date"], index_col="Date"
)
print(f"  ✅ RBI Macro   : {len(rbi)} months")

# ── Load Dataset 3: Vahan (Two-Wheeler Sales) ──
vahan = pd.read_csv(
    "data/processed/vahan_monthly.csv",
    parse_dates=["Date"], index_col="Date"
)
print(f"  ✅ Vahan Sales : {len(vahan)} months")

# ── Merge all 3 on Date ──
print("\nMerging all datasets...")
master = vahan[["TwoWheeler_Registrations"]].copy()
master = master.join(rbi[["Repo_Rate", "CPI"]], how="left")
master = master.join(
    commodities[["Aluminum_INR", "Steel_INR", "USDINR"]],
    how="left"
)

# ── Create Estimated Revenue column ──
# ASP = Average Selling Price estimate (₹90,000 for Indian 2-wheeler)
ASP = 90_000
master["Est_Revenue_Cr"] = (
    master["TwoWheeler_Registrations"] * ASP
) / 1e7  # Convert to Crore ₹

# ── Fill any missing values ──
master = master.fillna(method="ffill")

# ── Filter from 2019 onwards ──
master = master[master.index >= "2019-01-01"]
master = master.sort_index()

# ── Save master file ──
master.to_csv("data/processed/master_dataset.csv")

# ── Print summary ──
print(f"\n{'='*50}")
print(f"  🎉 MASTER DATASET CREATED!")
print(f"{'='*50}")
print(f"  Total months  : {len(master)}")
print(f"  Date range    : {master.index[0].date()} → {master.index[-1].date()}")
print(f"  Columns       : {list(master.columns)}")
print(f"\n  📊 Preview (last 4 months):")
print(master.tail(4).round(2).to_string())
print(f"\n  💰 Estimated Annual Revenue:")
print(f"     {master['Est_Revenue_Cr'].sum():,.0f} ₹ Crore (full period)")