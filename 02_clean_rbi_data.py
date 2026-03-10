import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

print("Reading RBI data...")

# ── Read Repo Rate from Daily sheet ──
daily = pd.read_excel(
    "data/raw/rbi_macro.xlsx",
    sheet_name="Daily",
    header=1
)

daily.columns = daily.columns.str.strip()
daily = daily[["Reporting Date", "REPO RATE (OVERNIGHT)"]].copy()
daily.columns = ["Date", "Repo_Rate"]
daily["Date"] = pd.to_datetime(daily["Date"], dayfirst=True, errors="coerce")
daily = daily.dropna(subset=["Date", "Repo_Rate"])
daily = daily.sort_values("Date")

# Convert to monthly
repo = daily.set_index("Date")["Repo_Rate"].resample("MS").last()

# ── Read CPI from Monthly sheet ──
monthly = pd.read_excel(
    "data/raw/rbi_macro.xlsx",
    sheet_name="Monthly",
    header=1
)

monthly.columns = monthly.columns.str.strip()

# Get CPI column
cpi_col = "All India New Consumer  Price Index - Rural,Urban,Combined (Base 2012 = 100)"
monthly = monthly[["Reporting Date", cpi_col]].copy()
monthly.columns = ["Date", "CPI"]
monthly["Date"] = pd.to_datetime(monthly["Date"], format="%b-%Y", errors="coerce")
monthly = monthly.dropna(subset=["Date", "CPI"])
monthly = monthly.sort_values("Date")
cpi = monthly.set_index("Date")["CPI"]

# ── Combine ──
df = pd.DataFrame({
    "Repo_Rate": repo,
    "CPI":       cpi
}).dropna()

# Filter 2019 onwards
df = df[df.index >= "2019-01-01"]

df.to_csv("data/processed/rbi_monthly.csv")
print(f"SUCCESS! {len(df)} months of RBI data saved.")
print(df.tail(5).round(2))