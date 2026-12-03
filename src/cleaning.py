
import pandas as pd


def clean_pesapap_data(users, transactions, experiment):
    """
    Clean PesaPap datasets and return cleaned tables
    together with a cleaning log.
    """

    cleaning_log = []

    def record(table, action, before, after):
        cleaning_log.append({
            "table": table,
            "action": action,
            "rows_before": before,
            "rows_after": after,
            "rows_removed": before - after
        })

    # 1. Clean users
    clean_users = users.copy()
    before = len(clean_users)

    clean_users["signup_date"] = pd.to_datetime(
        clean_users["signup_date"], errors="coerce"
    )

    clean_users = clean_users.dropna(
        subset=["user_id", "signup_date", "county",
                "acquisition_channel"]
    )

    clean_users = clean_users.drop_duplicates(
        subset=["user_id"]
    )

    record("users", "Remove missing required fields and duplicate user IDs",
           before, len(clean_users))

    # 2. Clean transactions
    clean_transactions = transactions.copy()
    before = len(clean_transactions)

    clean_transactions["txn_date"] = pd.to_datetime(
        clean_transactions["txn_date"], errors="coerce"
    )

    clean_transactions["amount"] = pd.to_numeric(
        clean_transactions["amount"], errors="coerce"
    )

    clean_transactions = clean_transactions.dropna(
        subset=["txn_id", "user_id", "txn_date", "product", "amount"]
    )

    clean_transactions = clean_transactions.drop_duplicates(
        subset=["txn_id"]
    )

    clean_transactions = clean_transactions[
        clean_transactions["amount"] > 0
    ]

    valid_user_ids = set(clean_users["user_id"])

    clean_transactions = clean_transactions[
        clean_transactions["user_id"].isin(valid_user_ids)
    ]

    signup_dates = clean_users.set_index("user_id")["signup_date"]

    clean_transactions = clean_transactions[
        clean_transactions["txn_date"]
        >= clean_transactions["user_id"].map(signup_dates)
    ]

    record("transactions",
           "Remove missing, duplicate, invalid, orphan and pre-signup records",
           before, len(clean_transactions))

    # 3. Clean experiment
    clean_experiment = experiment.copy()
    before = len(clean_experiment)

    clean_experiment = clean_experiment.dropna(
        subset=["user_id", "group", "converted"]
    )

    clean_experiment = clean_experiment.drop_duplicates(
        subset=["user_id"]
    )

    clean_experiment = clean_experiment[
        clean_experiment["user_id"].isin(valid_user_ids)
    ]

    clean_experiment = clean_experiment[
        clean_experiment["group"].isin(["A", "B"])
        & clean_experiment["converted"].isin([0, 1])
    ]

    record("experiment",
           "Remove missing, duplicate and invalid experiment records",
           before, len(clean_experiment))

    # Return cleaned datasets and cleaning log
    cleaning_log = pd.DataFrame(cleaning_log)

    return {
        "users": clean_users,
        "transactions": clean_transactions,
        "experiment": clean_experiment
    }, cleaning_log
