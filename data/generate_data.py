
import numpy as np
import pandas as pd
from pathlib import Path

# Reproducible random generator
rng = np.random.default_rng(77)

# Output directory
OUTPUT_DIR = Path(__file__).resolve().parent / "generated"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Generate customers
users = pd.DataFrame({
    "user_id": range(1, 3001),
    "signup_date": (
        pd.to_datetime("2026-01-01")
        + pd.to_timedelta(rng.integers(0, 120, 3000), unit="D")
    ),
    "county": rng.choice(
        ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"],
        3000
    ),
    "acquisition_channel": rng.choice(
        ["Referral", "Social", "Agent", "Search"],
        3000
    )
})

# 2. Generate transactions
m = 12000

transactions = pd.DataFrame({
    "txn_id": range(1, m + 1),
    "user_id": rng.integers(1, 3001, m),
    "txn_date": (
        pd.to_datetime("2026-01-15")
        + pd.to_timedelta(rng.integers(0, 150, m), unit="D")
    ),
    "product": rng.choice(
        ["Airtime", "Bill Pay", "Send Money", "Merchant Pay"],
        m,
        p=[0.3, 0.2, 0.35, 0.15]
    ),
    "amount": rng.lognormal(6.8, 0.9, m).round(0)
})

# 3. Generate A/B experiment
experiment = pd.DataFrame({
    "user_id": range(1, 3001),
    "group": rng.choice(["A", "B"], 3000)
})

is_b = experiment["group"] == "B"

experiment["converted"] = np.where(
    is_b,
    rng.random(3000) < 0.14,
    rng.random(3000) < 0.11
).astype(int)

# 4. Combine datasets into the main analytical dataset
main_dataset = (
    transactions
    .merge(users, on="user_id", how="left")
    .merge(experiment, on="user_id", how="left")
)

# Format dates for CSV
for df, columns in [
    (users, ["signup_date"]),
    (transactions, ["txn_date"]),
    (main_dataset, ["txn_date", "signup_date"])
]:
    for column in columns:
        df[column] = pd.to_datetime(df[column]).dt.strftime("%Y-%m-%d")

# 5. Save datasets
users.to_csv(OUTPUT_DIR / "users.csv", index=False)
transactions.to_csv(OUTPUT_DIR / "transactions.csv", index=False)
experiment.to_csv(OUTPUT_DIR / "experiment.csv", index=False)
main_dataset.to_csv(OUTPUT_DIR / "pesapap_main.csv", index=False)

# 6. Display dataset information
print("PesaPap data generation complete!")
print("\nMain dataset shape:", main_dataset.shape)
print("\nMain dataset columns:")
print(main_dataset.columns.tolist())

print("\nSupporting datasets:")
print("Users:", users.shape)
print("Transactions:", transactions.shape)
print("Experiment:", experiment.shape)
