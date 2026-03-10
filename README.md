# 🏍️ Two-Wheeler Revenue Forecast — India
### Portfolio Case Study | FP&A + Data Analytics

---

## 📌 Project Overview
End-to-end revenue forecast model for India's two-wheeler 
sector using **96 months of real public data**.

Built as a portfolio case study to demonstrate FP&A, 
financial modeling, and Python data engineering skills.

---

## 📊 Data Sources
| Source | Data Used | Period |
|--------|-----------|--------|
| Yahoo Finance API | Aluminum & Steel prices (INR) | 2019–2026 |
| RBI Data Warehouse | Repo Rate + CPI Inflation | 2019–2026 |
| Vahan Dashboard (Govt) | Two-Wheeler Registrations | 2019–2026 |

---

## 🔧 Tools & Technologies


![Python](https://img.shields.io/badge/Python-3.12-blue)




![pandas](https://img.shields.io/badge/pandas-2.0-green)




![matplotlib](https://img.shields.io/badge/matplotlib-3.8-orange)



- **Python** — Data engineering & modeling
- **pandas** — Data wrangling & merging
- **yfinance** — Yahoo Finance API
- **openpyxl** — Excel file processing
- **matplotlib** — Chart generation

---

## 📁 Project Structure
two-wheeler-revenue-forecast/
├── 01_pull_yahoo_finance.py   # Pull commodity & FX data
├── 02_clean_rbi_data.py       # Clean RBI macro data
├── 03_clean_vahan_data.py     # Process Vahan registrations
├── 04_merge_master.py         # Merge all 3 datasets
└── 05_forecast_model.py       # Build forecast + chart
---

## 💰 Forecast Results
| Scenario | Annual Revenue Forecast |
|----------|------------------------|
| 🟢 Bull | ₹1,83,526 Crore |
| 🟡 Base | ₹1,77,063 Crore |
| 🔴 Bear | ₹1,68,823 Crore |

---

## 📈 Forecast Chart


![Revenue Forecast](revenue_forecast.png)



---

## 🧠 Key Skills Demonstrated
- Financial modeling & scenario analysis (FP&A)
- API data consumption (Yahoo Finance)
- Government data processing (RBI, Vahan)
- Time-series forecasting
- Python data engineering

---

*Built by Rohit Ugale | MBA Finance | Bajaj Auto*  
*[LinkedIn](https://www.linkedin.com/in/rohit-ugale-903b7a237)*
