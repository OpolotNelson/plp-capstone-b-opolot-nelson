
import numpy as np
import pandas as pd
from pathlib import Path

SEED = 2026
rng = np.random.default_rng(SEED)

OUTPUT_DIR = Path("/content/pesapap_capstone/data")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------
# 1. CUSTOMERS
# ------------------------------------------------------------

n_customers = 10000

customer_ids = [f"PP{str(i).zfill(6)}" for i in range(1, n_customers + 1)]

signup_dates = pd.to_datetime(
    rng.choice(
        pd.date_range("2024-01-01", "2025-12-31"),
        size=n_customers
    )
)

customers = pd.DataFrame({
    "customer_id": customer_ids,
    "signup_date": signup_dates,
    "county": rng.choice(
        ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"],
        size=n_customers,
        p=[0.35, 0.20, 0.18, 0.15, 0.12]
    ),
    "acquisition_channel": rng.choice(
        ["Referral", "Social", "Agent", "Search"],
        size=n_customers,
        p=[0.30, 0.25, 0.30, 0.15]
    )
})

# Introduce missing values
customers.loc[rng.choice(n_customers, 100, replace=False), "county"] = np.nan
customers.loc[rng.choice(n_customers, 80, replace=False), "acquisition_channel"] = np.nan

# Introduce duplicate customer records
customers = pd.concat(
    [customers, customers.sample(50, random_state=SEED)],
    ignore_index=True
)

# ------------------------------------------------------------
# 2. TRANSACTIONS
# ------------------------------------------------------------

n_transactions = 50000

selected_customers = rng.choice(customer_ids, size=n_transactions)

customer_signup = pd.Series(signup_dates, index=customer_ids)
transaction_start_dates = customer_signup.loc[selected_customers].reset_index(drop=True)

days_after_signup = rng.integers(0, 366, size=n_transactions)

transaction_dates = (
    transaction_start_dates +
    pd.to_timedelta(days_after_signup, unit="D")
)

transactions = pd.DataFrame({
    "transaction_id": [
        f"TX{str(i).zfill(7)}" for i in range(1, n_transactions + 1)
    ],
    "customer_id": selected_customers,
    "transaction_date": transaction_dates,
    "product": rng.choice(
        ["Airtime", "Bill Pay", "Send Money", "Merchant Pay"],
        size=n_transactions
    ),
    "amount": np.round(
        rng.lognormal(mean=7.0, sigma=0.8, size=n_transactions),
        2
    )
})

# Introduce missing transaction dates
missing_date_indices = rng.choice(n_transactions, 100, replace=False)
transactions.loc[missing_date_indices, "transaction_date"] = pd.NaT

# Introduce invalid amounts
invalid_amount_indices = rng.choice(n_transactions, 100, replace=False)
transactions.loc[invalid_amount_indices, "amount"] = -50

# Introduce invalid product categories
invalid_product_indices = rng.choice(n_transactions, 50, replace=False)
transactions.loc[invalid_product_indices, "product"] = "Unknown Product"

# Introduce duplicate transaction records
transactions = pd.concat(
    [transactions, transactions.sample(100, random_state=SEED)],
    ignore_index=True
)

# ------------------------------------------------------------
# 3. EXPERIMENT RECORDS
# ------------------------------------------------------------

experiments = pd.DataFrame({
    "customer_id": customer_ids,
    "experiment_group": rng.choice(
        ["A", "B"],
        size=n_customers
    )
})

# Conversion probability is deliberately different by group
conversion_probabilities = np.where(
    experiments["experiment_group"] == "A",
    0.10,
    0.14
)

experiments["converted"] = rng.binomial(
    1,
    conversion_probabilities
)

# Introduce missing conversion values
experiments.loc[
    rng.choice(n_customers, 40, replace=False),
    "converted"
] = np.nan

# Introduce invalid group labels
experiments.loc[
    rng.choice(n_customers, 20, replace=False),
    "experiment_group"
] = "C"

# Introduce duplicate experiment records
experiments = pd.concat(
    [experiments, experiments.sample(30, random_state=SEED)],
    ignore_index=True
)

# ------------------------------------------------------------
# 4. SAVE RAW DATA
# ------------------------------------------------------------

customers.to_csv(OUTPUT_DIR / "customers_raw.csv", index=False)
transactions.to_csv(OUTPUT_DIR / "transactions_raw.csv", index=False)
experiments.to_csv(OUTPUT_DIR / "experiments_raw.csv", index=False)

print("Synthetic data generation completed.")
print("-" * 50)
print("Customers:", len(customers))
print("Transactions:", len(transactions))
print("Experiments:", len(experiments))
print("Total records:", len(customers) + len(transactions) + len(experiments))
print("\nRaw datasets saved successfully.")
