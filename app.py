import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path

# ============================================================
# AI-BASED MILITARY INTELLIGENCE DASHBOARD
# Based on Global Terrorism Database Excel File
# ============================================================

st.set_page_config(
    page_title="AI-Based Military Intelligence Dashboard",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# PAGE STYLE
# ============================================================

st.markdown("""
<style>

.main-title {
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 5px;
}

.sub-title {
    font-size: 17px;
    opacity: 0.8;
    margin-bottom: 25px;
}

.metric-box {
    padding: 18px;
    border-radius: 12px;
    border: 1px solid rgba(128,128,128,0.25);
    background: rgba(128,128,128,0.08);
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# FIND EXCEL FILE
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATHS = [
    BASE_DIR / "data" / "globalterrorism.xlsx",
    BASE_DIR / "globalterrorism.xlsx"
]

DATA_PATH = None

for path in DATA_PATHS:
    if path.exists():
        DATA_PATH = path
        break


if DATA_PATH is None:

    st.error("❌ globalterrorism.xlsx was not found.")

    st.info("""
Please keep your files in this structure:

AI_Military_Intelligence
│
├── app.py
│
└── data
    └── globalterrorism.xlsx
""")

    st.stop()


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_resources
def load_data(file_path):

    df = pd.read_excel(
        file_path,
        sheet_name=0,
        engine="openpyxl"
    )

    # Clean column names
    df.columns = [
        str(col).strip()
        for col in df.columns
    ]

    return df


try:

    df = load_data(DATA_PATH)

except Exception as e:

    st.error("❌ Error while reading the Excel file.")

    st.exception(e)

    st.info(
        "If you see an openpyxl error, run:\n\n"
        "python -m pip install openpyxl"
    )

    st.stop()


# ============================================================
# CLEAN COLUMN NAMES
# ============================================================

df.columns = [
    str(c).strip()
    for c in df.columns
]


# ============================================================
# HELPER FUNCTION
# ============================================================

def find_column(possible_names):

    for name in possible_names:

        for col in df.columns:

            if str(col).lower().strip() == name.lower():

                return col

    return None


# ============================================================
# DETECT IMPORTANT COLUMNS
# ============================================================

YEAR_COL = find_column([
    "iyear",
    "year"
])

MONTH_COL = find_column([
    "imonth",
    "month"
])

DAY_COL = find_column([
    "iday",
    "day"
])

COUNTRY_COL = find_column([
    "country_txt",
    "country"
])

REGION_COL = find_column([
    "region_txt",
    "region"
])

STATE_COL = find_column([
    "provstate",
    "state"
])

CITY_COL = find_column([
    "city"
])

LAT_COL = find_column([
    "latitude",
    "lat"
])

LON_COL = find_column([
    "longitude",
    "lon",
    "lng"
])

ATTACK_COL = find_column([
    "attacktype1_txt",
    "attacktype"
])

TARGET_COL = find_column([
    "targtype1_txt",
    "target_type"
])

GROUP_COL = find_column([
    "gname",
    "group"
])

WEAPON_COL = find_column([
    "weaptype1_txt",
    "weapon_type"
])

KILL_COL = find_column([
    "nkill",
    "deaths",
    "killed"
])

WOUND_COL = find_column([
    "nwound",
    "wounded",
    "injured"
])

SUCCESS_COL = find_column([
    "success"
])

SUICIDE_COL = find_column([
    "suicide"
])


# ============================================================
# CONVERT NUMERIC COLUMNS
# ============================================================

for col in [
    YEAR_COL,
    MONTH_COL,
    DAY_COL,
    LAT_COL,
    LON_COL,
    KILL_COL,
    WOUND_COL,
    SUCCESS_COL,
    SUICIDE_COL
]:

    if col is not None:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )


# ============================================================
# FILL TEXT COLUMNS
# ============================================================

for col in [
    COUNTRY_COL,
    REGION_COL,
    STATE_COL,
    CITY_COL,
    ATTACK_COL,
    TARGET_COL,
    GROUP_COL,
    WEAPON_COL
]:

    if col is not None:

        df[col] = (
            df[col]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
        )


# ============================================================
# BASIC VALUES
# ============================================================

TOTAL_INCIDENTS = len(df)

TOTAL_COUNTRIES = (
    df[COUNTRY_COL].nunique()
    if COUNTRY_COL is not None
    else 0
)

TOTAL_REGIONS = (
    df[REGION_COL].nunique()
    if REGION_COL is not None
    else 0
)

TOTAL_DEATHS = (
    int(df[KILL_COL].fillna(0).sum())
    if KILL_COL is not None
    else 0
)

TOTAL_WOUNDED = (
    int(df[WOUND_COL].fillna(0).sum())
    if WOUND_COL is not None
    else 0
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("🧭 Navigation")

st.sidebar.markdown(
    "### Select Module"
)

PAGE = st.sidebar.radio(
    "Select Module",
    [
        "🏠 Home",
        "🌍 Global Threat Map",
        "🌐 Country Analysis",
        "💥 Attack Analysis",
        "📈 Forecasting",
        "🧠 Intelligence Report",
        "📊 Data Explorer",
        "⚙️ Settings"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown("### 📁 Dataset")

st.sidebar.write(
    f"**File:** {DATA_PATH.name}"
)

st.sidebar.write(
    f"**Records:** {len(df):,}"
)

st.sidebar.write(
    f"**Columns:** {len(df.columns):,}"
)


if YEAR_COL is not None:

    valid_years = df[YEAR_COL].dropna()

    if len(valid_years) > 0:

        st.sidebar.write(
            f"**Period:** "
            f"{int(valid_years.min())} - "
            f"{int(valid_years.max())}"
        )


# ============================================================
# HOME
# ============================================================

if PAGE == "🏠 Home":

    st.markdown(
        '<div class="main-title">'
        '🎯 AI-Based Military Intelligence Dashboard'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">'
        'Historical terrorism and threat-pattern analysis '
        'using the Global Terrorism Database.'
        '</div>',
        unsafe_allow_html=True
    )

    st.success(
        "✅ Dashboard successfully loaded from your "
        "globalterrorism.xlsx dataset."
    )

    # --------------------------------------------------------
    # METRICS
    # --------------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Incidents",
        f"{TOTAL_INCIDENTS:,}"
    )

    col2.metric(
        "Countries",
        f"{TOTAL_COUNTRIES:,}"
    )

    col3.metric(
        "Deaths",
        f"{TOTAL_DEATHS:,}"
    )

    col4.metric(
        "Wounded",
        f"{TOTAL_WOUNDED:,}"
    )


    st.markdown("---")

    # --------------------------------------------------------
    # ADDITIONAL METRICS
    # --------------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Regions",
        f"{TOTAL_REGIONS:,}"
    )

    if SUCCESS_COL is not None:

        success_rate = (
            df[SUCCESS_COL]
            .dropna()
            .mean()
            * 100
        )

    else:

        success_rate = 0


    col2.metric(
        "Success Rate",
        f"{success_rate:.1f}%"
    )


    if SUICIDE_COL is not None:

        suicide_count = int(
            df[SUICIDE_COL]
            .fillna(0)
            .sum()
        )

    else:

        suicide_count = 0


    col3.metric(
        "Suicide Incidents",
        f"{suicide_count:,}"
    )


    if LAT_COL is not None and LON_COL is not None:

        valid_locations = df[
            df[LAT_COL].notna()
            &
            df[LON_COL].notna()
        ]

        mapped_count = len(valid_locations)

    else:

        mapped_count = 0


    col4.metric(
        "Mapped Incidents",
        f"{mapped_count:,}"
    )


    # --------------------------------------------------------
    # YEARLY INCIDENTS
    # --------------------------------------------------------

    if YEAR_COL is not None:

        st.markdown(
            "### 📅 Incidents by Year"
        )

        yearly = (
            df.groupby(YEAR_COL)
            .size()
            .rename("Incidents")
        )

        st.line_chart(yearly)


    # --------------------------------------------------------
    # COUNTRY + ATTACK TYPE
    # --------------------------------------------------------

    col1, col2 = st.columns(2)


    with col1:

        if COUNTRY_COL is not None:

            st.markdown(
                "### 🌍 Top 10 Countries"
            )

            country_data = (
                df[COUNTRY_COL]
                .value_counts()
                .head(10)
                .sort_values()
            )

            st.bar_chart(country_data)


    with col2:

        if ATTACK_COL is not None:

            st.markdown(
                "### 💥 Top Attack Types"
            )

            attack_data = (
                df[ATTACK_COL]
                .value_counts()
                .head(10)
                .sort_values()
            )

            st.bar_chart(attack_data)


# ============================================================
# GLOBAL THREAT MAP
# ============================================================

elif PAGE == "🌍 Global Threat Map":

    st.title("🌍 Global Threat Map")

    st.caption(
        "Geographical visualization of historical incidents "
        "using the actual latitude and longitude columns "
        "from your Excel dataset."
    )


    # --------------------------------------------------------
    # CHECK LOCATION COLUMNS
    # --------------------------------------------------------

    if LAT_COL is None or LON_COL is None:

        st.error(
            "❌ Latitude and longitude columns could not be detected."
        )

        st.write(
            "Columns detected in your Excel file:"
        )

        st.write(
            df.columns.tolist()
        )

        st.stop()


    # --------------------------------------------------------
    # PREPARE MAP DATA
    # --------------------------------------------------------

    map_df = df[
        [
            LAT_COL,
            LON_COL
        ]
    ].copy()


    map_df[LAT_COL] = pd.to_numeric(
        map_df[LAT_COL],
        errors="coerce"
    )

    map_df[LON_COL] = pd.to_numeric(
        map_df[LON_COL],
        errors="coerce"
    )


    map_df = map_df.dropna(
        subset=[
            LAT_COL,
            LON_COL
        ]
    )


    map_df = map_df[
        map_df[LAT_COL].between(-90, 90)
        &
        map_df[LON_COL].between(-180, 180)
    ]


    if len(map_df) == 0:

        st.error(
            "❌ No valid geographical coordinates "
            "were found in the dataset."
        )

    else:

        st.success(
            f"📍 {len(map_df):,} incidents have "
            "valid geographical coordinates."
        )


        max_points = st.slider(
            "Number of points to display",
            500,
            min(10000, len(map_df)),
            min(5000, len(map_df)),
            500
        )


        if len(map_df) > max_points:

            map_df = map_df.sample(
                max_points,
                random_state=42
            )


        # Rename for Streamlit
        map_df = map_df.rename(
            columns={
                LAT_COL: "lat",
                LON_COL: "lon"
            }
        )


        st.map(
            map_df,
            zoom=1
        )


        st.markdown(
            "### 📍 Location Data"
        )


        display_columns = []

        for col in [
            YEAR_COL,
            COUNTRY_COL,
            REGION_COL,
            CITY_COL,
            ATTACK_COL,
            TARGET_COL,
            KILL_COL,
            WOUND_COL
        ]:

            if col is not None:

                display_columns.append(col)


        st.dataframe(
            df.loc[
                map_df.index,
                display_columns
            ].head(100),
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# COUNTRY ANALYSIS
# ============================================================

elif PAGE == "🌐 Country Analysis":

    st.title("🌐 Country Analysis")

    st.caption(
        "Historical incident analysis by country."
    )


    if COUNTRY_COL is None:

        st.error(
            "Country column not found."
        )

        st.stop()


    countries = sorted(
        df[COUNTRY_COL]
        .dropna()
        .unique()
        .tolist()
    )


    selected_country = st.selectbox(
        "Select Country",
        countries
    )


    country_df = df[
        df[COUNTRY_COL] == selected_country
    ].copy()


    # Metrics

    col1, col2, col3, col4 = st.columns(4)


    col1.metric(
        "Incidents",
        f"{len(country_df):,}"
    )


    if KILL_COL is not None:

        deaths = int(
            country_df[KILL_COL]
            .fillna(0)
            .sum()
        )

    else:

        deaths = 0


    col2.metric(
        "Deaths",
        f"{deaths:,}"
    )


    if WOUND_COL is not None:

        wounded = int(
            country_df[WOUND_COL]
            .fillna(0)
            .sum()
        )

    else:

        wounded = 0


    col3.metric(
        "Wounded",
        f"{wounded:,}"
    )


    if SUCCESS_COL is not None:

        rate = (
            country_df[SUCCESS_COL]
            .dropna()
            .mean()
            * 100
        )

    else:

        rate = 0


    col4.metric(
        "Success Rate",
        f"{rate:.1f}%"
    )


    # --------------------------------------------------------
    # YEARLY TREND
    # --------------------------------------------------------

    if YEAR_COL is not None:

        st.markdown(
            "### 📅 Incidents Over Time"
        )

        country_year = (
            country_df
            .groupby(YEAR_COL)
            .size()
            .rename("Incidents")
        )

        st.line_chart(
            country_year
        )


    # --------------------------------------------------------
    # ATTACK + TARGET
    # --------------------------------------------------------

    col1, col2 = st.columns(2)


    with col1:

        if ATTACK_COL is not None:

            st.markdown(
                "### 💥 Attack Types"
            )

            data = (
                country_df[ATTACK_COL]
                .value_counts()
                .head(10)
                .sort_values()
            )

            st.bar_chart(data)


    with col2:

        if TARGET_COL is not None:

            st.markdown(
                "### 🎯 Target Types"
            )

            data = (
                country_df[TARGET_COL]
                .value_counts()
                .head(10)
                .sort_values()
            )

            st.bar_chart(data)


    # --------------------------------------------------------
    # GROUPS
    # --------------------------------------------------------

    if GROUP_COL is not None:

        st.markdown(
            "### 👥 Top Groups"
        )

        group_data = (
            country_df[GROUP_COL]
            .value_counts()
            .head(10)
            .sort_values()
        )

        st.bar_chart(group_data)


    # --------------------------------------------------------
    # TABLE
    # --------------------------------------------------------

    st.markdown(
        "### 📋 Recent Records"
    )


    display_columns = []

    for col in [
        YEAR_COL,
        MONTH_COL,
        DAY_COL,
        COUNTRY_COL,
        REGION_COL,
        CITY_COL,
        ATTACK_COL,
        TARGET_COL,
        GROUP_COL,
        KILL_COL,
        WOUND_COL
    ]:

        if col is not None:

            display_columns.append(col)


    st.dataframe(
        country_df[
            display_columns
        ].sort_values(
            YEAR_COL,
            ascending=False
        ).head(100),
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# ATTACK ANALYSIS
# ============================================================

elif PAGE == "💥 Attack Analysis":

    st.title("💥 Attack Analysis")

    st.caption(
        "Analysis of attack methods, targets, weapons "
        "and casualties."
    )


    col1, col2 = st.columns(2)


    with col1:

        if ATTACK_COL is not None:

            st.markdown(
                "### 💥 Attack Type Distribution"
            )

            data = (
                df[ATTACK_COL]
                .value_counts()
                .head(12)
                .sort_values()
            )

            st.bar_chart(data)


    with col2:

        if TARGET_COL is not None:

            st.markdown(
                "### 🎯 Target Type Distribution"
            )

            data = (
                df[TARGET_COL]
                .value_counts()
                .head(12)
                .sort_values()
            )

            st.bar_chart(data)


    # --------------------------------------------------------
    # WEAPONS
    # --------------------------------------------------------

    if WEAPON_COL is not None:

        st.markdown(
            "### 🔧 Weapon Type Distribution"
        )

        data = (
            df[WEAPON_COL]
            .value_counts()
            .head(12)
            .sort_values()
        )

        st.bar_chart(data)


    # --------------------------------------------------------
    # METRICS
    # --------------------------------------------------------

    col1, col2, col3 = st.columns(3)


    if SUICIDE_COL is not None:

        suicide = int(
            df[SUICIDE_COL]
            .fillna(0)
            .sum()
        )

    else:

        suicide = 0


    if SUCCESS_COL is not None:

        successful = int(
            df[SUCCESS_COL]
            .fillna(0)
            .sum()
        )

    else:

        successful = 0


    col1.metric(
        "Suicide Incidents",
        f"{suicide:,}"
    )


    col2.metric(
        "Successful Incidents",
        f"{successful:,}"
    )


    col3.metric(
        "Total Deaths",
        f"{TOTAL_DEATHS:,}"
    )


    # --------------------------------------------------------
    # CASUALTIES
    # --------------------------------------------------------

    if YEAR_COL is not None:

        casualty_columns = []

        if KILL_COL is not None:

            casualty_columns.append(KILL_COL)

        if WOUND_COL is not None:

            casualty_columns.append(WOUND_COL)


        if casualty_columns:

            st.markdown(
                "### 📊 Casualties by Year"
            )

            casualty_data = (
                df.groupby(YEAR_COL)[
                    casualty_columns
                ]
                .sum()
                .fillna(0)
            )

            casualty_data.columns = [
                "Deaths" if col == KILL_COL
                else "Wounded"
                for col in casualty_data.columns
            ]

            st.line_chart(
                casualty_data
            )


# ============================================================
# FORECASTING
# ============================================================

elif PAGE == "📈 Forecasting":

    st.title("📈 Historical Trend Forecast")

    st.caption(
        "Simple statistical projection based on historical "
        "yearly incident counts."
    )


    if YEAR_COL is None:

        st.error(
            "Year column was not found."
        )

        st.stop()


    yearly = (
        df.groupby(YEAR_COL)
        .size()
        .rename("Incidents")
        .sort_index()
    )


    if len(yearly) < 3:

        st.warning(
            "Not enough yearly data for forecasting."
        )

    else:

        st.markdown(
            "### 📅 Historical Incidents"
        )

        st.line_chart(
            yearly
        )


        horizon = st.slider(
            "Years to project",
            1,
            10,
            5
        )


        x = yearly.index.to_numpy(
            dtype=float
        )

        y = yearly.to_numpy(
            dtype=float
        )


        # Linear regression

        slope, intercept = np.polyfit(
            x,
            y,
            1
        )


        last_year = int(
            yearly.index.max()
        )


        future_years = np.arange(
            last_year + 1,
            last_year + horizon + 1
        )


        forecast_values = np.maximum(
            0,
            slope * future_years + intercept
        )


        forecast = pd.Series(
            forecast_values,
            index=future_years,
            name="Projected Incidents"
        )


        st.markdown(
            "### 📈 Projected Trend"
        )


        combined = pd.concat(
            [
                yearly.rename("Historical"),
                forecast
            ]
        )


        st.line_chart(
            combined
        )


        forecast_table = pd.DataFrame({

            "Year":
                future_years.astype(int),

            "Projected Incidents":
                np.round(
                    forecast_values
                ).astype(int)

        })


        st.dataframe(
            forecast_table,
            use_container_width=True,
            hide_index=True
        )


        st.info(
            "This is a simple historical trend projection. "
            "It should not be interpreted as a prediction "
            "of a specific real-world attack."
        )


# ============================================================
# INTELLIGENCE REPORT
# ============================================================

elif PAGE == "🧠 Intelligence Report":

    st.title("🧠 Historical Intelligence Report")

    st.caption(
        "Automatically generated insights from "
        "the uploaded Global Terrorism dataset."
    )


    # --------------------------------------------------------
    # TOP COUNTRY
    # --------------------------------------------------------

    if COUNTRY_COL is not None:

        country_counts = (
            df[COUNTRY_COL]
            .value_counts()
        )

        top_country = (
            country_counts.index[0]
            if len(country_counts)
            else "N/A"
        )

        top_country_count = (
            int(country_counts.iloc[0])
            if len(country_counts)
            else 0
        )

    else:

        top_country = "N/A"
        top_country_count = 0


    # --------------------------------------------------------
    # TOP ATTACK
    # --------------------------------------------------------

    if ATTACK_COL is not None:

        attack_counts = (
            df[ATTACK_COL]
            .value_counts()
        )

        top_attack = (
            attack_counts.index[0]
            if len(attack_counts)
            else "N/A"
        )

    else:

        top_attack = "N/A"


    # --------------------------------------------------------
    # TOP REGION
    # --------------------------------------------------------

    if REGION_COL is not None:

        region_counts = (
            df[REGION_COL]
            .value_counts()
        )

        top_region = (
            region_counts.index[0]
            if len(region_counts)
            else "N/A"
        )

    else:

        top_region = "N/A"


    # --------------------------------------------------------
    # PEAK YEAR
    # --------------------------------------------------------

    if YEAR_COL is not None:

        yearly = (
            df.groupby(YEAR_COL)
            .size()
        )

        if len(yearly):

            peak_year = int(
                yearly.idxmax()
            )

            peak_count = int(
                yearly.max()
            )

        else:

            peak_year = 0
            peak_count = 0

    else:

        peak_year = 0
        peak_count = 0


    # --------------------------------------------------------
    # METRICS
    # --------------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)


    col1.metric(
        "Total Incidents",
        f"{TOTAL_INCIDENTS:,}"
    )


    col2.metric(
        "Peak Year",
        str(peak_year)
    )


    col3.metric(
        "Top Country",
        top_country
    )


    col4.metric(
        "Top Region",
        top_region
    )


    st.markdown(
        "### 🔎 Key Findings"
    )


    st.write(
        f"• The dataset contains "
        f"**{TOTAL_INCIDENTS:,} historical incidents** "
        f"across **{TOTAL_COUNTRIES:,} countries**."
    )


    st.write(
        f"• **{top_country}** has the highest number "
        f"of recorded incidents with "
        f"**{top_country_count:,} incidents**."
    )


    st.write(
        f"• The most frequently recorded attack "
        f"type is **{top_attack}**."
    )


    st.write(
        f"• The highest incident year is "
        f"**{peak_year}**, with "
        f"**{peak_count:,} incidents**."
    )


    st.write(
        f"• The dataset contains "
        f"**{TOTAL_DEATHS:,} recorded deaths** and "
        f"**{TOTAL_WOUNDED:,} recorded wounded**."
    )


    st.warning(
        "This report is a historical data summary. "
        "It is not an operational threat assessment."
    )


    # --------------------------------------------------------
    # COUNTRY SEVERITY
    # --------------------------------------------------------

    if COUNTRY_COL is not None:

        st.markdown(
            "### 📊 Historical Casualties by Country"
        )


        aggregation = {
            "Incidents": (
                COUNTRY_COL,
                "count"
            )
        }


        if KILL_COL is not None:

            aggregation["Deaths"] = (
                KILL_COL,
                "sum"
            )


        if WOUND_COL is not None:

            aggregation["Wounded"] = (
                WOUND_COL,
                "sum"
            )


        severity = (
            df.groupby(COUNTRY_COL)
            .agg(**aggregation)
        )


        if "Deaths" in severity.columns:

            severity["Casualties"] = (
                severity["Deaths"]
                +
                severity.get(
                    "Wounded",
                    0
                )
            )

        else:

            severity["Casualties"] = 0


        severity = severity.sort_values(
            "Casualties",
            ascending=False
        ).head(15)


        st.dataframe(
            severity.reset_index(),
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# DATA EXPLORER
# ============================================================

elif PAGE == "📊 Data Explorer":

    st.title("📊 Data Explorer")

    st.caption(
        "Explore and filter records directly "
        "from your Excel dataset."
    )


    filtered_df = df.copy()


    col1, col2, col3 = st.columns(3)


    # --------------------------------------------------------
    # YEAR FILTER
    # --------------------------------------------------------

    if YEAR_COL is not None:

        years = sorted(
            df[YEAR_COL]
            .dropna()
            .unique()
            .tolist()
        )


        with col1:

            year_range = st.slider(
                "Year Range",
                int(min(years)),
                int(max(years)),
                (
                    int(min(years)),
                    int(max(years))
                )
            )


        filtered_df = filtered_df[
            filtered_df[YEAR_COL].between(
                year_range[0],
                year_range[1]
            )
        ]


    # --------------------------------------------------------
    # COUNTRY FILTER
    # --------------------------------------------------------

    if COUNTRY_COL is not None:

        with col2:

            country_options = [
                "All"
            ] + sorted(
                df[COUNTRY_COL]
                .dropna()
                .unique()
                .tolist()
            )


            selected_country = st.selectbox(
                "Country",
                country_options
            )


        if selected_country != "All":

            filtered_df = filtered_df[
                filtered_df[COUNTRY_COL]
                ==
                selected_country
            ]


    # --------------------------------------------------------
    # REGION FILTER
    # --------------------------------------------------------

    if REGION_COL is not None:

        with col3:

            region_options = [
                "All"
            ] + sorted(
                df[REGION_COL]
                .dropna()
                .unique()
                .tolist()
            )


            selected_region = st.selectbox(
                "Region",
                region_options
            )


        if selected_region != "All":

            filtered_df = filtered_df[
                filtered_df[REGION_COL]
                ==
                selected_region
            ]


    st.markdown("---")


    st.metric(
        "Filtered Records",
        f"{len(filtered_df):,}"
    )


    # --------------------------------------------------------
    # COLUMN SELECTION
    # --------------------------------------------------------

    default_columns = []

    for col in [
        YEAR_COL,
        COUNTRY_COL,
        REGION_COL,
        CITY_COL,
        ATTACK_COL,
        TARGET_COL,
        GROUP_COL,
        KILL_COL,
        WOUND_COL,
        LAT_COL,
        LON_COL
    ]:

        if col is not None:

            default_columns.append(col)


    selected_columns = st.multiselect(
        "Select Columns",
        df.columns.tolist(),
        default=default_columns
    )


    if len(selected_columns) == 0:

        st.warning(
            "Please select at least one column."
        )

    else:

        st.dataframe(
            filtered_df[
                selected_columns
            ].head(1000),
            use_container_width=True,
            hide_index=True
        )


        # Download filtered CSV

        csv_data = (
            filtered_df[
                selected_columns
            ]
            .to_csv(
                index=False
            )
            .encode("utf-8")
        )


        st.download_button(
            label="⬇️ Download Filtered CSV",
            data=csv_data,
            file_name="filtered_globalterrorism_data.csv",
            mime="text/csv"
        )


# ============================================================
# SETTINGS
# ============================================================

elif PAGE == "⚙️ Settings":

    st.title("⚙️ Settings")


    st.markdown(
        "### 📁 Dataset Information"
    )


    st.write(
        f"**Excel File:** `{DATA_PATH}`"
    )


    st.write(
        f"**Rows:** {len(df):,}"
    )


    st.write(
        f"**Columns:** {len(df.columns):,}"
    )


    # --------------------------------------------------------
    # DETECTED COLUMNS
    # --------------------------------------------------------

    st.markdown(
        "### 🔍 Detected Dataset Columns"
    )


    detected = {

        "Year": YEAR_COL,

        "Country": COUNTRY_COL,

        "Region": REGION_COL,

        "Latitude": LAT_COL,

        "Longitude": LON_COL,

        "Attack Type": ATTACK_COL,

        "Target Type": TARGET_COL,

        "Group": GROUP_COL,

        "Weapon": WEAPON_COL,

        "Deaths": KILL_COL,

        "Wounded": WOUND_COL,

        "Success": SUCCESS_COL,

        "Suicide": SUICIDE_COL
    }


    detected_df = pd.DataFrame(
        list(detected.items()),
        columns=[
            "Field",
            "Detected Column"
        ]
    )


    st.dataframe(
        detected_df,
        use_container_width=True,
        hide_index=True
    )


    # --------------------------------------------------------
    # ALL COLUMNS
    # --------------------------------------------------------

    st.markdown(
        "### 📋 All Excel Columns"
    )


    st.write(
        df.columns.tolist()
    )


    # --------------------------------------------------------
    # DATA QUALITY
    # --------------------------------------------------------

    st.markdown(
        "### 📊 Data Quality"
    )


    quality = pd.DataFrame({

        "Column":
            df.columns,

        "Missing Values":
            [
                int(
                    df[col]
                    .isna()
                    .sum()
                )
                for col in df.columns
            ],

        "Missing %":
            [
                round(
                    df[col]
                    .isna()
                    .mean()
                    * 100,
                    2
                )
                for col in df.columns
            ]
    })


    quality = quality.sort_values(
        "Missing %",
        ascending=False
    )


    st.dataframe(
        quality,
        use_container_width=True,
        hide_index=True
    )


    # --------------------------------------------------------
    # RELOAD
    # --------------------------------------------------------

    if st.button(
        "🔄 Reload Dataset"
    ):

        st.cache_data.clear()

        st.rerun()


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")

st.caption(
    "AI-Based Military Intelligence Dashboard | "
    "Internship Project | Historical Data Analysis | "
    "Powered by Global Terrorism Database"
)
