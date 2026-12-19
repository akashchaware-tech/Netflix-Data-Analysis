import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Netflix Business Insights",
    page_icon="🎬",
    layout="wide"
)

st.title("Netflix Business Insights Dashboard")
st.write("Data Analytics | Business Intelligence | Machine Learning")

# ---------------- FILE PATHS ----------------
BASE_DIR = Path(__file__).resolve().parent

DATA_PATHS = [
    BASE_DIR.parent / "Task_1_Data_Cleaning" / "output" / "cleaned_netflix_data.csv",
    BASE_DIR.parent / "Task_2_EDA" / "cleaned_netflix_data.csv"
]

MODEL_PATH = BASE_DIR / "models" / "movie_duration_model.pkl"
FEATURE_PATH = BASE_DIR / "models" / "model_features.pkl"

# ---------------- LOAD DATA ----------------
data_path = next((p for p in DATA_PATHS if p.exists()), None)

if data_path is None:
    st.error("Cleaned Netflix dataset not found. Please check the dataset path.")
    st.stop()

df = pd.read_csv(data_path)
df.replace("Not Available", np.nan, inplace=True)

# ---------------- SIDEBAR FILTER ----------------
st.sidebar.header("Dashboard Filters")

content_types = st.sidebar.multiselect(
    "Select Content Type",
    options=df["type"].dropna().unique(),
    default=list(df["type"].dropna().unique())
)

filtered_df = df[df["type"].isin(content_types)]

# ---------------- KPI SECTION ----------------
st.subheader("Netflix Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Titles", f"{len(filtered_df):,}")
col2.metric("Movies", f"{(filtered_df['type'] == 'Movie').sum():,}")
col3.metric("TV Shows", f"{(filtered_df['type'] == 'TV Show').sum():,}")
col4.metric("Countries", f"{filtered_df['country'].nunique():,}")

st.divider()

# ---------------- ANALYTICS TABS ----------------
tab1, tab2, tab3 = st.tabs([
    "Content Trends",
    "Country & Genres",
    "Content Ratings"
])

with tab1:
    st.subheader("Content Added Over the Years")

    if "release_year" in filtered_df.columns:
        yearly_data = filtered_df["release_year"].value_counts().sort_index()
        st.line_chart(yearly_data)

    st.subheader("Movie vs TV Show Distribution")

    type_data = filtered_df["type"].value_counts()
    st.bar_chart(type_data)

with tab2:
    st.subheader("Top 10 Countries")

    if "country" in filtered_df.columns:
        countries = (
            filtered_df["country"]
            .dropna()
            .str.split(", ")
            .explode()
            .value_counts()
            .head(10)
        )
        st.bar_chart(countries)

    st.subheader("Top 10 Genres")

    if "listed_in" in filtered_df.columns:
        genres = (
            filtered_df["listed_in"]
            .dropna()
            .str.split(", ")
            .explode()
            .value_counts()
            .head(10)
        )
        st.bar_chart(genres)

with tab3:
    st.subheader("Content Ratings Distribution")

    if "rating" in filtered_df.columns:
        ratings = filtered_df["rating"].value_counts()
        st.bar_chart(ratings)

# ---------------- MOVIE DURATION PREDICTION ----------------
st.divider()
st.header("Movie Duration Prediction")

st.write("Predict movie duration using the trained Machine Learning model.")

if MODEL_PATH.exists() and FEATURE_PATH.exists():

    try:
        model = joblib.load(MODEL_PATH)
        model_features = joblib.load(FEATURE_PATH)

        if isinstance(model_features, pd.DataFrame):
            feature_columns = list(model_features.columns)
        else:
            feature_columns = list(model_features)

        movie_year = st.number_input(
            "Release Year",
            min_value=1920,
            max_value=2030,
            value=2020
        )

        ratings = sorted(df["rating"].dropna().unique())
        countries = sorted(
            df["country"].dropna().astype(str).unique()
        )

        selected_rating = st.selectbox("Movie Rating", ratings)
        selected_country = st.selectbox("Country", countries)

        if st.button("Predict Movie Duration"):

            input_data = pd.DataFrame([{
                "release_year": movie_year,
                "rating": selected_rating,
                "country": selected_country
            }])

            input_data = pd.get_dummies(input_data)

            input_data = input_data.reindex(
                columns=feature_columns,
                fill_value=0
            )

            prediction = model.predict(input_data)[0]

            st.success(
                f"Predicted Movie Duration: {prediction:.0f} minutes"
            )

    except Exception as e:
        st.error(f"Prediction Error: {e}")

else:
    st.warning("Movie duration model files not found.")

# ---------------- DATASET PREVIEW ----------------
st.divider()
st.header("Netflix Dataset Preview")

st.dataframe(filtered_df.head(20), use_container_width=True)

# ---------------- BUSINESS INSIGHTS ----------------
st.divider()
st.header("Business Insights & Recommendations")

if "type" in df.columns:
    movie_count = (df["type"] == "Movie").sum()
    show_count = (df["type"] == "TV Show").sum()

    st.write("**1. Content Strategy**")
    if movie_count > show_count:
        st.write("Movies form the larger share of the Netflix catalogue.")
    else:
        st.write("TV Shows form the larger share of the Netflix catalogue.")

if "release_year" in df.columns:
    latest_year = df["release_year"].dropna().max()
    st.write("**2. Content Trends**")
    st.write(f"The latest release year in the dataset is {int(latest_year)}.")

if "country" in df.columns:
    top_country = (
        df["country"].dropna().str.split(", ").explode().value_counts()
    )

    if not top_country.empty:
        st.write("**3. Geographic Strategy**")
        st.write(
            f"{top_country.index[0]} has the highest number of titles "
            "in the dataset."
        )

st.write("**4. Recommendation**")
st.write(
    "Netflix can use content trends, audience preferences, "
    "and regional performance to plan future content investments."
)

st.divider()
st.caption("Netflix Business Insights Dashboard | Data Science Project")