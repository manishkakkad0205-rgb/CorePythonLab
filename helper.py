import numpy as np
import pandas as pd


def country_year_list(df):
    years = sorted(df["Year"].dropna().unique().tolist())
    years.insert(0, "Overall")

    countries = sorted(df["region"].dropna().unique().tolist())
    countries.insert(0, "Overall")

    return years, countries


def fetch_medal_tally(df, year, country):
    medal_df = df.drop_duplicates(
        subset=[
            "Team", "NOC", "Games", "Year", "Season",
            "City", "Sport", "Event", "Medal"
        ]
    )

    if year == "Overall" and country == "Overall":
        temp_df = medal_df

    elif year == "Overall" and country != "Overall":
        temp_df = medal_df[medal_df["region"] == country]

    elif year != "Overall" and country == "Overall":
        temp_df = medal_df[medal_df["Year"] == int(year)]

    else:
        temp_df = medal_df[
            (medal_df["Year"] == int(year))
            & (medal_df["region"] == country)
        ]

    if temp_df.empty:
        return pd.DataFrame(
            columns=["region", "Gold", "Silver", "Bronze", "total"]
        )

    if year == "Overall" and country != "Overall":
        result = (
            temp_df.groupby("Year")[["Gold", "Silver", "Bronze"]]
            .sum()
            .sort_index()
            .reset_index()
        )
    else:
        result = (
            temp_df.groupby("region")[["Gold", "Silver", "Bronze"]]
            .sum()
            .sort_values("Gold", ascending=False)
            .reset_index()
        )

    result["total"] = (
        result["Gold"] + result["Silver"] + result["Bronze"]
    )

    return result


def nation_over_time(df, col):
    result = (
        df.drop_duplicates(["Year", col])["Year"]
        .value_counts()
        .reset_index()
        .sort_values("Year")
    )
    result.columns = ["Year", "count"]
    return result


def most_successful(df, sport):
    temp_df = df.dropna(subset=["Medal"])

    if sport != "Overall":
        temp_df = temp_df[temp_df["Sport"] == sport]

    return (
        temp_df[["Name", "Sport", "region"]]
        .value_counts()
        .reset_index(name="Medals")
        .head(15)
    )


def country_medals_by_sport(df, country):
    medal_df = df.dropna(subset=["Medal"]).copy()

    medal_df = medal_df.drop_duplicates(
        subset=[
            "Team", "NOC", "Games", "Year",
            "Sport", "Event", "Medal"
        ]
    )

    if country != "Overall":
        medal_df = medal_df[
            medal_df["region"] == country
        ]

    if medal_df.empty:
        return pd.DataFrame(
            columns=["Sport", "Gold", "Silver", "Bronze", "Total"]
        )

    sport_tally = (
        medal_df.groupby("Sport")[["Gold", "Silver", "Bronze"]]
        .sum()
        .reset_index()
    )

    sport_tally["Total"] = (
        sport_tally["Gold"]
        + sport_tally["Silver"]
        + sport_tally["Bronze"]
    )

    return sport_tally.sort_values(
        "Total",
        ascending=False
    ).reset_index(drop=True)


def country_sport_heatmap(df, country, top_n=20):
    medal_df = df.dropna(subset=["Medal"]).copy()

    medal_df = medal_df.drop_duplicates(
        subset=[
            "Team", "NOC", "Games", "Year",
            "Sport", "Event", "Medal"
        ]
    )

    if country != "Overall":
        medal_df = medal_df[
            medal_df["region"] == country
        ]

    if medal_df.empty:
        return pd.DataFrame()

    # Count medals by sport and Olympic year.
    heatmap_data = medal_df.pivot_table(
        index="Sport",
        columns="Year",
        values="Medal",
        aggfunc="count",
        fill_value=0,
    )

    # Keep the strongest sports so the chart stays readable.
    strongest_sports = (
        heatmap_data.sum(axis=1)
        .sort_values(ascending=False)
        .head(top_n)
        .index
    )

    heatmap_data = heatmap_data.loc[strongest_sports]
    heatmap_data = heatmap_data.sort_index()

    return heatmap_data.astype(int)
