
import pandas as pd

VALID_COUNTIES = [
    "Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"
]

VALID_CHANNELS = [
    "Referral", "Social", "Agent", "Search"
]

VALID_PRODUCTS = [
    "Airtime", "Bill Pay", "Send Money", "Merchant Pay"
]

def clean_customers(df):
    df = df.copy()
    log = []

    before = len(df)
    df = df.drop_duplicates(subset="customer_id", keep="first")
    log.append({
        "table": "customers",
        "issue": "Duplicate customer IDs",
        "rows_affected": before - len(df),
        "action": "Removed duplicate customer records"
    })

    for column in ["county", "acquisition_channel"]:
        missing = df[column].isna().sum()
        df[column] = df[column].fillna("Unknown")

        log.append({
            "table": "customers",
            "issue": f"Missing {column}",
            "rows_affected": int(missing),
            "action": "Replaced missing values with Unknown"
        })

    df["signup_date"] = pd.to_datetime(
        df["signup_date"], errors="coerce"
    )

    before = len(df)
    df = df.dropna(subset=["customer_id", "signup_date"])
    log.append({
        "table": "customers",
        "issue": "Missing customer ID or invalid signup date",
        "rows_affected": before - len(df),
        "action": "Removed records without essential identifiers or dates"
    })

    return df, log


def clean_transactions(df, customers):
    df = df.copy()
    log = []

    before = len(df)
    df = df.drop_duplicates(subset="transaction_id", keep="first")
    log.append({
        "table": "transactions",
        "issue": "Duplicate transaction IDs",
        "rows_affected": before - len(df),
        "action": "Removed duplicate transactions"
    })

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"], errors="coerce"
    )

    df["amount"] = pd.to_numeric(
        df["amount"], errors="coerce"
    )

    before = len(df)
    df = df.dropna(
        subset=[
            "transaction_id",
            "customer_id",
            "transaction_date",
            "amount",
            "product"
        ]
    )

    log.append({
        "table": "transactions",
        "issue": "Missing or invalid essential fields",
        "rows_affected": before - len(df),
        "action": "Removed incomplete transaction records"
    })

    before = len(df)
    df = df[df["amount"] > 0]

    log.append({
        "table": "transactions",
        "issue": "Non-positive transaction amounts",
        "rows_affected": before - len(df),
        "action": "Removed invalid amounts"
    })

    before = len(df)
    df = df[df["product"].isin(VALID_PRODUCTS)]

    log.append({
        "table": "transactions",
        "issue": "Invalid product categories",
        "rows_affected": before - len(df),
        "action": "Removed invalid product categories"
    })

    customer_dates = customers[
        ["customer_id", "signup_date"]
    ]

    df = df.merge(
        customer_dates,
        on="customer_id",
        how="inner",
        validate="many_to_one"
    )

    before = len(df)
    df = df[
        df["transaction_date"] >= df["signup_date"]
    ]

    log.append({
        "table": "transactions",
        "issue": "Transactions before customer signup",
        "rows_affected": before - len(df),
        "action": "Removed transactions occurring before signup"
    })

    df = df.drop(columns=["signup_date"])

    return df, log


def clean_experiments(df, customers):
    df = df.copy()
    log = []

    before = len(df)
    df = df.drop_duplicates(subset="customer_id", keep="first")

    log.append({
        "table": "experiments",
        "issue": "Duplicate experiment customer records",
        "rows_affected": before - len(df),
        "action": "Kept one experiment record per customer"
    })

    before = len(df)
    df = df[
        df["experiment_group"].isin(["A", "B"])
    ]

    log.append({
        "table": "experiments",
        "issue": "Invalid experiment group",
        "rows_affected": before - len(df),
        "action": "Removed groups outside A and B"
    })

    before = len(df)
    df = df.dropna(subset=["converted"])

    log.append({
        "table": "experiments",
        "issue": "Missing conversion outcome",
        "rows_affected": before - len(df),
        "action": "Removed records with missing outcomes"
    })

    df["converted"] = pd.to_numeric(
        df["converted"], errors="coerce"
    )

    before = len(df)
    df = df[df["converted"].isin([0, 1])]

    log.append({
        "table": "experiments",
        "issue": "Invalid conversion values",
        "rows_affected": before - len(df),
        "action": "Kept only binary conversion outcomes"
    })

    df = df[
        df["customer_id"].isin(customers["customer_id"])
    ]

    return df, log
