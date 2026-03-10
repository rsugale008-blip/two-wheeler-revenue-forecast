import yfinance as yf
import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

START = "2019-01-01"
END   = "2025-01-01"

print("Downloading data...")

# Download all 3 tickers
# Using ALUMINUM ETF (JJU) instead of futures for full history
tickers = yf.download(
    "JJU NUE USDINR=X",
    start=START,
    end=END,
    progress=False,
    auto_adjust=True,
    group_by="ticker"
)

al = tickers["JJU"]["Close"].resample("MS").mean()
st = tickers["NUE"]["Close"].resample("MS").mean()
fx = tickers["USDINR=X"]["Close"].resample("MS").mean()

df = pd.DataFrame({
    "Aluminum_USD": al,
    "Steel_USD":    st,
    "USDINR":       fx
}).dropna()

df["Aluminum_INR"] = df["Aluminum_USD"] * df["USDINR"]
df["Steel_INR"]    = df["Steel_USD"]    * df["USDINR"]

df.to_csv("data/processed/commodities_monthly.csv")
print(f"SUCCESS! {len(df)} months saved.")
print(df.tail(5).round(2))