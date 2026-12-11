
import pandas as pd

def clean_data(path):
   
    raw = pd.read_csv(path)

    df = raw.copy()

    df.columns = df.columns.str.strip()

   
    df["Date"] = pd.to_datetime(
        df["Date"],
        dayfirst=True,
        errors="coerce"
    )

    df["Outlet Name"] = df["Outlet Name"].str.strip().str.title()

    df["Outlet Name"] = df["Outlet Name"].replace({
        "Ss2": "SS2"
    })

    df["Drink"] = df["Drink"].str.strip().str.title()

    df["Cups Sold"] = pd.to_numeric(
        df["Cups Sold"],
        errors="coerce"
    )

    df.loc[df["Cups Sold"] < 0, "Cups Sold"] = pd.NA

    df["Price (RM)"] = (
        df["Price (RM)"]
        .astype("string")
        .str.replace("RM", "", regex=False)
        .str.strip()
    )

    df["Price (RM)"] = pd.to_numeric(
        df["Price (RM)"],
        errors="coerce"
    )

    return df
