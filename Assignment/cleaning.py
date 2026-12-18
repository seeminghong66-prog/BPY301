

import pandas as pd
 
 
def clean_births(path):

    df = pd.read_csv(path)
 
    df["state"] = df["state"].str.strip()

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
 
    df["abs"] = pd.to_numeric(df["abs"], errors="coerce")

    df["rate"] = pd.to_numeric(df["rate"], errors="coerce")
 
    df = df.dropna(subset=["state", "date", "abs", "rate"])
 
    df = df.drop_duplicates()
 
    if df.duplicated(["state", "date"]).any():

        raise ValueError("Duplicate birth state and date records found.")
 
 
    df["year"] = df["date"].dt.year
 
    df = df[["state", "date", "year", "abs", "rate"]]

    df = df.sort_values(["state", "date"]).reset_index(drop=True)
 
    return df
 
 
def clean_population(path):

    df = pd.read_csv(path)
 
 
    df["state"] = df["state"].str.strip()
 
    

    for col in ["sex", "age", "ethnicity"]:

        df[col] = df[col].str.strip().str.lower()
 
   

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    df["population"] = pd.to_numeric(

        df["population"], errors="coerce"

    )
 
    

    df = df[

        (df["sex"] == "both") &

        (df["age"] == "overall") &

        (df["ethnicity"] == "overall")

    ].copy()
 
    

    df = df.dropna(subset=["state", "date", "population"])

    df = df.drop_duplicates()
 
    if df.duplicated(["state", "date"]).any():

        raise ValueError(

            "Duplicate population state and date records found."

        )
 
   

    df["year"] = df["date"].dt.year
 
    

    df["population"] = df["population"] * 1000
 
    

    df = df[

        ["state", "date", "year", "population"]

    ]
 
    df = df.sort_values(

        ["state", "date"]

    ).reset_index(drop=True)
 
    return df

 