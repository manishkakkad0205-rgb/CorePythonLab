import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
import helper
import preprocessor

# -----------------------------
# Page configuration
# -----------------------------
pio.templates.default = "plotly_dark"

st.set_page_config(
    page_title="Olympic Analytics",
    page_icon="🏅",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------
# Custom styling
# -----------------------------
st.markdown(
    """
    <style>
    /* ===== Dark dashboard ===== */
    .stApp {
        background: #0b1220;
        color: #e5e7eb;
    }

    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #070d18 0%, #0f1b2d 55%, #102a43 100%);
        border-right: 1px solid #243447;
    }

    [data-testid="stSidebar"] * {
        color: #f8fafc !important;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        padding: 9px 12px;
        border-radius: 10px;
    }

    .hero {
        padding: 28px 32px;
        border-radius: 20px;
        background: linear-gradient(135deg, #07111f 0%, #123a63 55%, #075985 100%);
        color: #f8fafc;
        margin-bottom: 24px;
        border: 1px solid #25476a;
        box-shadow: 0 12px 35px rgba(0, 0, 0, .35);
    }

    .hero h1 {
        margin: 0;
        font-size: 38px;
        font-weight: 800;
        color: #ffffff;
    }

    .hero p {
        margin: 8px 0 0 0;
        font-size: 16px;
        color: #cbd5e1;
    }

    .section-title {
        font-size: 24px;
        font-weight: 750;
        color: #f8fafc;
        margin: 22px 0 12px 0;
    }

    .info-card {
        background: #111c2d;
        border-radius: 16px;
        padding: 18px;
        border: 1px solid #26364a;
        box-shadow: 0 8px 24px rgba(0, 0, 0, .22);
        margin-bottom: 16px;
    }

    div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #111c2d, #0e1726);
        border: 1px solid #26364a;
        padding: 16px;
        border-radius: 16px;
        box-shadow: 0 8px 24px rgba(0, 0, 0, .22);
    }

    div[data-testid="stMetric"] label {
        color: #94a3b8 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #f8fafc !important;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #26364a;
        border-radius: 14px;
        overflow: hidden;
    }

    div[data-baseweb="select"] > div {
        background: #111c2d;
        border-color: #334155;
        color: #f8fafc;
    }

    .stButton > button {
        border-radius: 10px;
        background: #123a63;
        color: #f8fafc;
        border: 1px solid #315b84;
    }

    .stCaption {
        color: #94a3b8 !important;
    }

    hr {
        border-color: #26364a;
    }

    footer {visibility: hidden;}

    /* Responsive layout: tablets and mobile phones */
    html, body, [data-testid="stAppViewContainer"], .stApp {
        max-width: 100%;
        overflow-x: hidden;
    }
    [data-testid="stMainBlockContainer"] {
        width: 100%;
        max-width: 100%;
        box-sizing: border-box;
    }
    .stPlotlyChart, [data-testid="stDataFrame"], [data-testid="stTable"] {
        max-width: 100%;
        min-width: 0;
    }
    @media (max-width: 768px) {
        .main .block-container, [data-testid="stMainBlockContainer"] {
            padding: 1rem 0.75rem 2rem 0.75rem !important;
        }
        .hero {
            padding: 20px 16px;
            margin-bottom: 16px;
            border-radius: 15px;
        }
        .hero h1 {
            font-size: clamp(24px, 6vw, 32px);
            line-height: 1.2;
            overflow-wrap: anywhere;
        }
        .hero p {
            font-size: 14px;
            line-height: 1.5;
        }
        .section-title {
            font-size: 20px;
            line-height: 1.3;
            margin-top: 18px;
        }
        .info-card { padding: 14px; }
        div[data-testid="stMetric"] {
            padding: 12px 10px;
            border-radius: 12px;
        }
        div[data-testid="stMetricLabel"] {
            font-size: 0.8rem;
            white-space: normal;
        }
        div[data-testid="stMetricValue"] {
            font-size: clamp(1.1rem, 5vw, 1.7rem);
            overflow-wrap: anywhere;
        }
        [data-testid="stHorizontalBlock"] {
            flex-wrap: wrap !important;
            gap: 0.75rem !important;
        }
        [data-testid="stHorizontalBlock"] > [data-testid="column"] {
            min-width: min(100%, 260px) !important;
            flex: 1 1 100% !important;
            width: 100% !important;
        }
        [data-testid="stTabs"] button {
            white-space: normal;
            font-size: 0.85rem;
            padding: 0.45rem 0.55rem;
        }
        [data-testid="stSidebar"] {
            min-width: 0;
        }
        [data-testid="stSidebar"] [data-testid="stRadio"] label {
            padding: 8px 10px;
        }
        [data-testid="stDataFrame"] {
            overflow-x: auto;
        }
        .stButton > button, [data-testid="stDownloadButton"] button {
            width: 100%;
            min-height: 42px;
            white-space: normal;
        }
    }
    @media (max-width: 420px) {
        .main .block-container, [data-testid="stMainBlockContainer"] {
            padding-left: 0.55rem !important;
            padding-right: 0.55rem !important;
        }
        .hero { padding: 16px 13px; }
        .hero h1 { font-size: 24px; }
        div[data-testid="stMetric"] { padding: 10px 8px; }
        [data-testid="stTabs"] [role="tab"] { font-size: 0.78rem; }
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# Load data
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("athlete_events.csv")
    region_df = pd.read_csv("noc_regions.csv")
    return preprocessor.preprocess(df, region_df)


df = load_data()

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.markdown("## 🏅 Olympic Analytics")
st.sidebar.caption("Explore 120+ years of Olympic data")

user_menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Medal Tally",
        "Overall Analysis",
        "Country-wise Analysis",
        "Athlete-wise Analysis",
    ],
)

st.sidebar.markdown("---")
st.sidebar.info(
    "Use the Summer and Winter tabs at the top to switch Olympic seasons."
)


# -----------------------------
# Reusable UI
# -----------------------------
def hero(title, subtitle):
    st.markdown(
        f"""
        <div class="hero">
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section(title):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)




# -----------------------------
# Dashboard overview (additive)
# -----------------------------
def show_dashboard(season_df, season):
    hero(
        "🏅 Olympic Analytics Dashboard",
        f"Your {season.lower()} Olympics at a glance — participation, medals and leading nations.",
    )

    medal_df = season_df.dropna(subset=["Medal"]).copy()
    if not medal_df.empty:
        medal_df = medal_df.drop_duplicates(
            subset=["Team", "NOC", "Games", "Year", "Sport", "Event", "Medal"]
        )

    editions = int(season_df["Year"].nunique())
    nations = int(season_df["region"].nunique())
    athletes = int(season_df["Name"].nunique())
    sports = int(season_df["Sport"].nunique())
    total_medals = int(len(medal_df))

    section("The Games in Numbers")
    metrics = st.columns(5)
    for col, label, value in zip(
        metrics,
        ["Olympic Editions", "Nations", "Athletes", "Sports", "Medals Awarded"],
        [editions, nations, athletes, sports, total_medals],
    ):
        col.metric(label, f"{value:,}")

    section("Medal Leaders")
    left, right = st.columns([1.35, 1])

    if not medal_df.empty:
        country_medals = (
            medal_df.groupby("region")[["Gold", "Silver", "Bronze"]]
            .sum()
            .assign(Total=lambda x: x.sum(axis=1))
            .sort_values(["Gold", "Silver", "Bronze"], ascending=False)
            .head(10)
            .reset_index()
        )
        with left:
            fig = px.bar(
                country_medals.sort_values("Total"),
                x="Total", y="region", orientation="h",
                color="Total", text="Total",
                color_continuous_scale=["#164e63", "#06b6d4", "#a5f3fc"],
                labels={"region": "Nation", "Total": "Total medals"},
                title="Top 10 Nations by Total Medals",
            )
            fig.update_traces(textposition="outside", cliponaxis=False)
            fig.update_layout(
                height=440, coloraxis_showscale=False,
                margin=dict(l=10, r=35, t=55, b=10),
                template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
            )
            st.plotly_chart(fig, use_container_width=True)

        with right:
            medal_mix = pd.DataFrame({
                "Medal": ["Gold", "Silver", "Bronze"],
                "Count": [
                    int(medal_df["Gold"].sum()),
                    int(medal_df["Silver"].sum()),
                    int(medal_df["Bronze"].sum()),
                ],
            })
            fig = px.pie(
                medal_mix, names="Medal", values="Count", hole=0.62,
                color="Medal",
                color_discrete_map={
                    "Gold": "#fbbf24", "Silver": "#cbd5e1", "Bronze": "#c08457"
                },
                title="Medal Distribution",
            )
            fig.update_layout(
                height=440, margin=dict(l=10, r=10, t=55, b=10),
                legend_title_text="", template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            )
            st.plotly_chart(fig, use_container_width=True)

        section("Olympic Activity Through Time")
        trend = (
            season_df.groupby("Year")
            .agg(Athletes=("Name", "nunique"), Events=("Event", "nunique"))
            .reset_index()
            .sort_values("Year")
        )
        fig = px.line(
            trend, x="Year", y=["Athletes", "Events"], markers=True,
            labels={"value": "Count", "Year": "Olympic year", "variable": "Measure"},
            title="Athletes and Events by Olympic Year",
        )
        fig.update_layout(
            height=390, margin=dict(l=10, r=10, t=55, b=10),
            template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)", legend_title_text="",
        )
        st.plotly_chart(fig, use_container_width=True)

        section("Top Nations — Quick View")
        st.dataframe(
            country_medals.rename(columns={
                "region": "Nation", "Gold": "🥇 Gold", "Silver": "🥈 Silver",
                "Bronze": "🥉 Bronze", "Total": "🏅 Total",
            }),
            use_container_width=True, hide_index=True,
        )
    else:
        st.info("No medal records are available for this Olympic season.")


# -----------------------------
# Medal tally
# -----------------------------
def show_medal_tally(season_df, season):
    hero(
        f"🏅 {season} Medal Tally",
        "Compare medal performance by Olympic year and country.",
    )

    years, countries = helper.country_year_list(season_df)

    col1, col2 = st.columns(2)
    selected_year = col1.selectbox(
        "📅 Select Year",
        years,
        key=f"{season}_year",
    )
    selected_country = col2.selectbox(
        "🌎 Select Country",
        countries,
        key=f"{season}_medal_country",
    )

    medal_tally = helper.fetch_medal_tally(
        season_df,
        selected_year,
        selected_country,
    )

    if medal_tally.empty:
        st.warning("No medal data is available for this selection.")
        return

    section("Medal Standings")
    st.dataframe(
        medal_tally,
        use_container_width=True,
        hide_index=True,
    )


# -----------------------------
# Overall analysis
# -----------------------------
def show_overall_analysis(season_df, season):
    hero(
        f"📈 {season} Olympics",
        "A high-level view of participation, events, sports and nations.",
    )

    editions = season_df["Year"].nunique()
    cities = season_df["City"].nunique()
    sports = season_df["Sport"].nunique()
    events = season_df["Event"].nunique()
    athletes = season_df["Name"].nunique()
    nations = season_df["region"].nunique()

    cols = st.columns(6)
    metrics = [
        ("🏟️ Editions", editions),
        ("🏙️ Host Cities", cities),
        ("🏅 Sports", sports),
        ("🎯 Events", events),
        ("👥 Athletes", athletes),
        ("🌎 Nations", nations),
    ]

    for col, (label, value) in zip(cols, metrics):
        col.metric(label, f"{value:,}")

    section("Participation Over Time")

    nation_over_time = helper.nation_over_time(season_df, "region")
    events_over_time = helper.nation_over_time(season_df, "Event")
    athletes_over_time = helper.nation_over_time(season_df, "Name")

    c1, c2, c3 = st.columns(3)

    with c1:
        fig = px.line(
            nation_over_time,
            x="Year",
            y="count",
            markers=True,
            title="Nations",
        )
        fig.update_layout(height=350, margin=dict(l=10, r=10, t=50, b=10), template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig = px.line(
            events_over_time,
            x="Year",
            y="count",
            markers=True,
            title="Events",
        )
        fig.update_layout(height=350, margin=dict(l=10, r=10, t=50, b=10), template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    with c3:
        fig = px.line(
            athletes_over_time,
            x="Year",
            y="count",
            markers=True,
            title="Athletes",
        )
        fig.update_layout(height=350, margin=dict(l=10, r=10, t=50, b=10), template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    section("Events by Sport and Olympic Year")

    event_df = season_df.drop_duplicates(["Year", "Sport", "Event"])
    event_heatmap = event_df.pivot_table(
        index="Sport",
        columns="Year",
        values="Event",
        aggfunc="count",
        fill_value=0,
    )

    # Keep the most active sports so the chart remains readable.
    event_heatmap = event_heatmap.loc[
        event_heatmap.sum(axis=1).sort_values(ascending=False).head(20).index
    ]

    fig = px.imshow(
        event_heatmap,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="Blues",
        labels={"x": "Year", "y": "Sport", "color": "Events"},
    )
    fig.update_layout(height=700, margin=dict(l=10, r=10, t=20, b=10), template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)


# -----------------------------
# Country analysis
# -----------------------------
def show_country_analysis(season_df, season):
    hero(
        f"🌎 {season} Country Analysis",
        "Explore medal performance, strongest sports and medal trends by country.",
    )

    country_list = sorted(
        season_df["region"].dropna().unique().tolist()
    )
    country_list.insert(0, "Overall")

    selected_country = st.selectbox(
        "🌎 Select Country",
        country_list,
        key=f"{season}_country_analysis",
    )

    sport_tally = helper.country_medals_by_sport(
        season_df,
        selected_country,
    )

    if sport_tally.empty:
        st.warning(f"No medal data found for {selected_country}.")
        return

    gold = int(sport_tally["Gold"].sum())
    silver = int(sport_tally["Silver"].sum())
    bronze = int(sport_tally["Bronze"].sum())
    total = int(sport_tally["Total"].sum())

    cols = st.columns(4)
    cols[0].metric("🥇 Gold", f"{gold:,}")
    cols[1].metric("🥈 Silver", f"{silver:,}")
    cols[2].metric("🥉 Bronze", f"{bronze:,}")
    cols[3].metric("🏆 Total", f"{total:,}")

    section(f"🏆 {selected_country} — Strongest Sports")

    top_sports = sport_tally.head(15)

    fig = px.bar(
        top_sports,
        x="Sport",
        y="Total",
        color="Total",
        color_continuous_scale="Blues",
        text="Total",
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(
        height=500,
        xaxis_title="Sport",
        yaxis_title="Total Medals",
        coloraxis_showscale=False,
        margin=dict(l=10, r=10, t=20, b=10),
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig, use_container_width=True)

    section(f"🔥 {selected_country} — Medal Heatmap")

    st.caption(
        "Each cell shows the number of medals won in a sport during an Olympic year. "
        "Only the 20 strongest sports are shown to keep the heatmap readable."
    )

    heatmap_data = helper.country_sport_heatmap(
        season_df,
        selected_country,
        top_n=20,
    )

    if heatmap_data.empty:
        st.info("No medal data is available for this country.")
    else:
        fig = px.imshow(
            heatmap_data,
            text_auto=True,
            aspect="auto",
            color_continuous_scale="Blues",
            labels={
                "x": "Olympic Year",
                "y": "Sport",
                "color": "Medals",
            },
        )

        fig.update_layout(
            height=max(550, 30 * len(heatmap_data) + 180),
            margin=dict(l=10, r=10, t=30, b=10),
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis=dict(side="bottom"),
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    section("📋 Sport Medal Breakdown")
    st.dataframe(
        sport_tally,
        use_container_width=True,
        hide_index=True,
    )


# -----------------------------
# Athlete analysis
# -----------------------------
def show_athlete_analysis(season_df, season):
    hero(
        f"🏃 {season} Athlete Analysis",
        "Find the most successful athletes and explore individual medal records.",
    )

    athletes = sorted(season_df["Name"].dropna().unique().tolist())

    selected_athlete = st.selectbox(
        "🏃 Select Athlete",
        ["Overall"] + athletes,
        key=f"{season}_athlete_select",
    )

    if selected_athlete == "Overall":
        athlete_df = season_df.dropna(subset=["Medal"]).copy()

        athlete_counts = (
            athlete_df.groupby(["Name", "region"])
            .size()
            .reset_index(name="Medals")
            .sort_values("Medals", ascending=False)
            .head(20)
        )

        section("🥇 Top 20 Athletes by Medal Count")

        fig = px.bar(
            athlete_counts.sort_values("Medals"),
            x="Medals",
            y="Name",
            orientation="h",
            color="Medals",
            color_continuous_scale="Blues",
            hover_data=["region"],
        )

        fig.update_layout(
            height=650,
            coloraxis_showscale=False,
            margin=dict(l=10, r=10, t=20, b=10),
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        athlete_df = season_df[
            season_df["Name"] == selected_athlete
        ].copy()

        medal_df = athlete_df.dropna(subset=["Medal"])

        gold = int((medal_df["Medal"] == "Gold").sum())
        silver = int((medal_df["Medal"] == "Silver").sum())
        bronze = int((medal_df["Medal"] == "Bronze").sum())
        total = gold + silver + bronze

        cols = st.columns(4)
        cols[0].metric("🥇 Gold", gold)
        cols[1].metric("🥈 Silver", silver)
        cols[2].metric("🥉 Bronze", bronze)
        cols[3].metric("🏆 Total", total)

        section("📊 Medal Record")

        record = (
            medal_df.groupby(["Year", "Sport", "Event", "Medal"])
            .size()
            .reset_index(name="Count")
            .sort_values("Year")
        )

        st.dataframe(
            record,
            use_container_width=True,
            hide_index=True,
        )


# -----------------------------
# Page router
# -----------------------------
def show_page(season_df, season):
    if user_menu == "Dashboard":
        show_dashboard(season_df, season)
    elif user_menu == "Medal Tally":
        show_medal_tally(season_df, season)
    elif user_menu == "Overall Analysis":
        show_overall_analysis(season_df, season)
    elif user_menu == "Country-wise Analysis":
        show_country_analysis(season_df, season)
    else:
        show_athlete_analysis(season_df, season)


summer_df = df[df["Season"] == "Summer"].copy()
winter_df = df[df["Season"] == "Winter"].copy()

summer_tab, winter_tab = st.tabs(
    ["☀️ Summer Olympics", "❄️ Winter Olympics"]
)

with summer_tab:
    show_page(summer_df, "Summer")

with winter_tab:
    show_page(winter_df, "Winter")
