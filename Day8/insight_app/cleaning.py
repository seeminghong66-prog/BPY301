"""Clean the messy HIES file. Each step matches one row of the fix log."""
import pandas as pd

NEW_NAMES = {" Date": "date", "State ": "state", "Income Mean": "income_mean",
             "Expenditure_Mean": "expenditure_mean", "GINI": "gini", "poverty (%)": "poverty"}
STATE_FIX = {"Penang": "Pulau Pinang", "Kl": "W.P. Kuala Lumpur"}


def clean_data(path):
    """Load the messy HIES file and return a clean copy. The file is never changed."""
    df = pd.read_csv(path)
    df = df.dropna(how="all")                                    # 1 blank rows
    df = df.rename(columns=NEW_NAMES)                            # 2 column names
    df["state"] = df["state"].str.strip().str.title()            # 3 spaces and capitals
    df["state"] = df["state"].replace(STATE_FIX)                 # 4 one name per state
    iso = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
    dmy = pd.to_datetime(df["date"], format="%d/%m/%Y", errors="coerce")
    df["date"] = iso.fillna(dmy)                                 # 5 two date formats
    money = df["income_mean"].str.replace("RM", "").str.replace(",", "")
    df["income_mean"] = pd.to_numeric(money)                     # 6 RM and commas
    df["income_median"] = pd.to_numeric(df["income_median"], errors="coerce")  # 7 N/A and -
    df["poverty"] = df["poverty"].replace(999, float("nan"))    # 8 999 is a code, not a rate
    pct = df["gini"] > 1
    df.loc[pct, "gini"] = df.loc[pct, "gini"] / 100              # 9 gini written as a percentage
    df = df.drop_duplicates()                                    # 10 duplicate rows
    return df.reset_index(drop=True)
