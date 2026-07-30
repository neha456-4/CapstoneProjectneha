# Data Dictionary

## 1. fact_nav

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | INTEGER | Unique AMFI code of the mutual fund |
| date | DATE | NAV date |
| nav | REAL | Net Asset Value |

## 2. fact_transactions

| Column | Data Type | Description |
|--------|-----------|-------------|
| investor_id | TEXT | Unique investor ID |
| transaction_date | DATE | Transaction date |
| amfi_code | INTEGER | Mutual fund AMFI code |
| transaction_type | TEXT | SIP / Lumpsum / Redemption |
| amount_inr | REAL | Investment amount |
| state | TEXT | Investor state |
| city | TEXT | Investor city |
| payment_mode | TEXT | Payment method |

## 3. fact_performance

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | INTEGER | Mutual fund AMFI code |
| aum_crore | REAL | Assets Under Management |
| expense_ratio_pct | REAL | Expense ratio percentage |
| morningstar_rating | INTEGER | Fund rating |
| risk_grade | TEXT | Risk category |