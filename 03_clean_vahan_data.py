import openpyxl
import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

years = [2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]
months = ["Jan","Feb","Mar","Apr","May","Jun",
          "Jul","Aug","Sep","Oct","Nov","Dec"]

# Exact names from the file (notice NO space before bracket in NT and T!)
TW_KEYWORDS = [
    "TWO WHEELER (INVALID CARRIAGE)",
    "TWO WHEELER(NT)",
    "TWO WHEELER(T)"
]

all_data = []

for year in years:
    filepath = f"data/raw/vahan_{year}.xlsx"
    if not os.path.exists(filepath):
        print(f"  Skipping {year}")
        continue

    print(f"Processing {year}...")
    wb = openpyxl.load_workbook(filepath)
    ws = wb.active

    # Read all rows into a list
    rows = list(ws.iter_rows(values_only=True))

    # Find TWO WHEELER rows by scanning column 2
    tw_rows = []
    for row in rows:
        if row[1] is not None:
            clean = str(row[1]).strip()
            if clean in TW_KEYWORDS:
                tw_rows.append(row)
                print(f"  ✅ Found: {clean}")

    if not tw_rows:
        print(f"  ⚠️ Nothing found for {year}!")
        continue

    # Sum all TWO WHEELER types for each month
    for i, month in enumerate(months):
        total = 0
        for row in tw_rows:
            val = row[i + 2]  # col 0=SNo, 1=Category, 2=JAN ...
            if val is not None:
                # Remove commas from numbers like "15,72,134"
                clean_val = str(val).replace(",", "").strip()
                try:
                    total += int(float(clean_val))
                except:
                    pass

        if total > 0:
            all_data.append({
                "Date": f"{year}-{str(i+1).zfill(2)}-01",
                "Year": year,
                "Month": month,
                "TwoWheeler_Registrations": total
            })

# Save
result = pd.DataFrame(all_data)
result["Date"] = pd.to_datetime(result["Date"])
result = result.sort_values("Date")
result.to_csv("data/processed/vahan_monthly.csv", index=False)

print(f"\n🎉 SUCCESS! {len(result)} months saved!")
print(result.tail(6).to_string())