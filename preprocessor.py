import pandas as pd


def preprocess(df, region_df):
    # Add readable country/region names.
    df = df.merge(region_df, on="NOC", how="left")

    # Remove exact duplicate rows.
    df = df.drop_duplicates().copy()

    # Create numeric medal columns.
    medal_dummies = pd.get_dummies(
        df["Medal"],
        dtype=int
    )

    df = pd.concat(
        [df, medal_dummies],
        axis=1
    )

    # Guarantee the three columns exist even if input data changes.
    for medal in ["Gold", "Silver", "Bronze"]:
        if medal not in df.columns:
            df[medal] = 0

    return df
