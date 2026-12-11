
# ==========================================
# TASK 6 - NETFLIX BUSINESS INSIGHTS DASHBOARD
# ==========================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Configure dashboard page
st.set_page_config(
    page_title="Netflix Business Insights Dashboard",
    page_icon="🎬",
    layout="wide"
)

# ==========================================
# CUSTOM NETFLIX DASHBOARD THEME
# ==========================================

st.markdown("""
<style>

    /* Main application background */
    .stApp {
        background-color: #141414;
        color: #FFFFFF;
    }

    /* Main title */
    h1 {
        color: #E50914 !important;
        font-weight: 800 !important;
    }

    /* Section headings */
    h2, h3 {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }

    /* Normal text */
    p, li, label {
        color: #D9D9D9;
    }

    /* KPI metric cards */
    [data-testid="stMetric"] {
        background-color: #222222;
        border: 1px solid #383838;
        padding: 18px;
        border-radius: 10px;
    }

    [data-testid="stMetricLabel"] {
        color: #B3B3B3 !important;
    }

    [data-testid="stMetricValue"] {
        color: #E50914 !important;
        font-weight: 700;
    }

    /* Tabs */
    button[data-baseweb="tab"] {
        color: #B3B3B3;
        font-weight: 600;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        color: #E50914 !important;
        border-bottom-color: #E50914 !important;
    }

    /* Dividers */
    hr {
        border-color: #383838;
    }

    /* Success messages */
    [data-testid="stAlert"] {
        border-radius: 8px;
    }

</style>
""", unsafe_allow_html=True)


# ==========================================
# REUSABLE NETFLIX CHART THEME
# ==========================================

def apply_chart_theme(fig):

    fig.update_layout(
        paper_bgcolor="#141414",
        plot_bgcolor="#222222",
        font=dict(
            color="#FFFFFF",
            family="Arial"
        ),
        title_font=dict(
            color="#E50914",
            size=18
        ),
        xaxis=dict(
            gridcolor="#383838",
            zerolinecolor="#555555"
        ),
        yaxis=dict(
            gridcolor="#383838",
            zerolinecolor="#555555"
        ),
        legend=dict(
            font=dict(color="#FFFFFF")
        ),
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=30
        )
    )

    return fig



# Dashboard title
st.title("🎬 Netflix Business Insights Dashboard")

st.markdown(
    """
    An interactive data science dashboard providing
    Netflix content analytics, business insights,
    trend forecasting, and machine learning results.
    """
)

st.divider()

# ==========================================
# BUSINESS KPI CARDS
# ==========================================

# Load cleaned Netflix dataset
df = pd.read_csv("Netflix_Cleaned.csv")


# Convert date_added into datetime format
df['date_added'] = pd.to_datetime(
    df['date_added'],
    errors='coerce'
)

# Extract year of Netflix content addition
df['added_year'] = df['date_added'].dt.year


# Calculate KPIs
total_content = len(df)

total_movies = (df['type'] == 'Movie').sum()

total_tv_shows = (df['type'] == 'TV Show').sum()

total_countries = (
    df['country']
    .dropna()
    .str.split(', ')
    .explode()
    .nunique()
)

average_movie_duration = df.loc[
    df['type'] == 'Movie',
    'duration_minutes'
].mean()

# Display KPI cards
st.subheader("📊 Business Performance Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Titles", f"{total_content:,}")

col2.metric("Movies", f"{total_movies:,}")

col3.metric("TV Shows", f"{total_tv_shows:,}")

col4.metric("Countries", total_countries)

col5.metric(
    "Avg Movie Duration",
    f"{average_movie_duration:.1f} min"
)


# ==========================================
# DASHBOARD NAVIGATION TABS
# ==========================================

st.divider()

tab_overview, tab_geography, tab_trends, tab_ml, tab_insights = st.tabs([
    "📊 Overview",
    "🌍 Geography",
    "📈 Trends & Forecast",
    "🤖 ML Models",
    "💡 Business Insights"
])


with tab_overview:
    # ==========================================
    # CONTENT TYPE DISTRIBUTION
    # ==========================================

    st.divider()

    st.subheader("🎬 Content Type Distribution")

    # Calculate content type counts
    content_counts = df['type'].value_counts().reset_index()

    content_counts.columns = ['Content Type', 'Count']

    # Create interactive donut chart


    fig = px.pie(
        content_counts,
        names='Content Type',
        values='Count',
        hole=0.5,
        title='Movies vs TV Shows',
        color='Content Type'
    )

    # Display percentage and count
    fig.update_traces(
        textinfo='label+percent',
        hovertemplate=(
            '<b>%{label}</b><br>'
            'Titles: %{value:,}<br>'
            'Percentage: %{percent}'
            '<extra></extra>'
        )
    )



    # Display chart
    fig = apply_chart_theme(fig)

    st.plotly_chart(fig, use_container_width=True)



# ==========================================
# GEOGRAPHICAL CONTENT DISTRIBUTION
# ==========================================

with tab_geography:

    st.subheader("🌍 Geographical Content Distribution")

    # Country analysis
    country_counts = (
        df['country']
        .dropna()
        .str.split(', ')
        .explode()
        .value_counts()
        .head(10)
        .reset_index()
    )

    country_counts.columns = ['Country', 'Number of Titles']

    # Country bar chart
    fig_country = px.bar(
        country_counts.sort_values('Number of Titles'),
        x='Number of Titles',
        y='Country',
        orientation='h',
        title='Top 10 Countries by Netflix Content',
        text='Number of Titles',
        color='Number of Titles',
        color_continuous_scale=['#F5A3A6', '#E50914']
    )

    fig_country.update_traces(
        textposition='outside'
    )

    fig_country.update_layout(
        xaxis_title="Number of Titles",
        yaxis_title="Country",
        height=500,
        coloraxis_showscale=False
    )

    fig_country = apply_chart_theme(fig_country)

    st.plotly_chart(fig_country, use_container_width=True)


# ==========================================
# GEOGRAPHICAL AND GENRE ANALYSIS
# ==========================================

with tab_geography:

    st.subheader("🌍 Geographical & Genre Analysis")

    col1, col2 = st.columns(2)

    # ======================================
    # TOP 10 COUNTRIES
    # ======================================

    with col1:

        country_counts = (
            df['country']
            .dropna()
            .str.split(', ')
            .explode()
            .value_counts()
            .head(10)
            .reset_index()
        )

        country_counts.columns = ['Country', 'Number of Titles']

        fig_country = px.bar(
            country_counts.sort_values('Number of Titles'),
            x='Number of Titles',
            y='Country',
            orientation='h',
            title='Top 10 Countries',
            text='Number of Titles',
            color='Number of Titles',
            color_continuous_scale=['#F5A3A6', '#E50914']
        )

        fig_country.update_traces(textposition='outside')

        fig_country.update_layout(
            height=500,
            coloraxis_showscale=False
        )

        st.plotly_chart(fig_country, use_container_width=True)

    # ======================================
    # TOP 10 GENRES
    # ======================================

    with col2:

        genre_counts = (
            df['listed_in']
            .dropna()
            .str.split(', ')
            .explode()
            .value_counts()
            .head(10)
            .reset_index()
        )

        genre_counts.columns = ['Genre', 'Number of Titles']

        fig_genre = px.bar(
            genre_counts.sort_values('Number of Titles'),
            x='Number of Titles',
            y='Genre',
            orientation='h',
            title='Top 10 Netflix Genres',
            text='Number of Titles',
            color='Number of Titles',
            color_continuous_scale=['#F5A3A6', '#E50914']
        )

        fig_genre.update_traces(textposition='outside')

        fig_genre.update_layout(
            height=500,
            coloraxis_showscale=False
        )

        fig_genre = apply_chart_theme(fig_genre)

        st.plotly_chart(fig_genre, use_container_width=True)


# ==========================================
# TRENDS AND FORECAST ANALYSIS
# ==========================================

with tab_trends:

    st.subheader("📈 Netflix Content Trends & Forecast")

    # Load forecast results from Task 4
    forecast_df = pd.read_csv("netflix_future_forecast.csv")

    col1, col2 = st.columns(2)

    # ======================================
    # HISTORICAL CONTENT ADDITIONS
    # ======================================

    with col1:

        yearly_additions = (
            df.groupby('added_year')
            .size()
            .reset_index(name='Number of Titles')
        )

        fig_trend = px.line(
            yearly_additions,
            x='added_year',
            y='Number of Titles',
            markers=True,
            title='Yearly Netflix Content Additions'
        )

        fig_trend.update_traces(
            line=dict(color='#E50914', width=3),
            marker=dict(color='#E50914', size=7)
        )

        fig_trend.update_layout(height=450)

        fig_trend = apply_chart_theme(fig_trend)

        st.plotly_chart(fig_trend, use_container_width=True)

    # ======================================
    # FUTURE CONTENT FORECAST
    # ======================================

    with col2:

        fig_forecast = px.line(
            forecast_df,
            x='Year',
            y='Predicted_Titles',
            markers=True,
            title='Netflix Content Forecast (2022–2026)'
        )

        fig_forecast.update_traces(
            line=dict(color='#E50914', width=3),
            marker=dict(color='#E50914', size=8)
        )

        fig_forecast.update_layout(height=450)

        fig_forecast = apply_chart_theme(fig_forecast)

        st.plotly_chart(fig_forecast, use_container_width=True)

    st.caption(
        "Forecast values are model-generated estimates, "
        "not confirmed Netflix content additions."
    )


# ==========================================
# MACHINE LEARNING MODEL ANALYSIS
# ==========================================

with tab_ml:

    st.subheader("🤖 Machine Learning Model Performance")

    # Load model comparison results
    model_df = pd.read_csv("netflix_netflix_netflix_classification_model_comparison.csv")

    # Sort models by accuracy
    model_df = model_df.sort_values(
        'Accuracy (%)',
        ascending=True
    )

    # Highlight best-performing model
    best_model = model_df.loc[
        model_df['Accuracy (%)'].idxmax()
    ]

    st.metric(
        "Best Performing Model",
        best_model['Model'],
        f"{best_model['Accuracy (%)']:.2f}% Accuracy"
    )

    # Create model comparison chart
    fig_ml = px.bar(
        model_df,
        x='Accuracy (%)',
        y='Model',
        orientation='h',
        text='Accuracy (%)',
        title='Classification Model Accuracy Comparison',
        color='Accuracy (%)',
        color_continuous_scale=['#F5A3A6', '#E50914']
    )

    fig_ml.update_traces(
        texttemplate='%{x:.2f}%',
        textposition='outside'
    )

    fig_ml.update_layout(
        height=400,
        xaxis_title='Accuracy (%)',
        yaxis_title='Machine Learning Model',
        xaxis_range=[90, 102],
        coloraxis_showscale=False
    )

    fig_ml = apply_chart_theme(fig_ml)

    st.plotly_chart(fig_ml, use_container_width=True)

    st.caption(
        "The models classify Netflix titles as Movies or TV Shows. "
        "Accuracy represents performance on the evaluation dataset."
    )

# ==========================================
# BUSINESS INSIGHTS & RECOMMENDATIONS
# ==========================================

with tab_insights:

    st.subheader("💡 Business Insights & Recommendations")

    st.markdown("""
    ### 1. Content Distribution
    - Movies represent approximately 69.7% of the Netflix catalogue.
    - TV Shows account for approximately 30.3%.
    - Netflix has a larger movie catalogue than TV Show catalogue.

    **Recommendation:** Continue evaluating the balance between
    movie and TV Show acquisitions based on regional content needs.

    ---

    ### 2. Geographic Distribution
    - The United States contributes the largest number of titles.
    - India and the United Kingdom are also major content markets.
    - The catalogue includes content from 85 countries.

    **Recommendation:** Explore opportunities to diversify
    regional content and strengthen representation across markets.

    ---

    ### 3. Genre Analysis
    - International Movies and Dramas are among the most
      represented genres.
    - Comedies and International TV Shows also have substantial
      catalogue representation.

    **Recommendation:** Evaluate genre diversity and identify
    underrepresented categories for potential content expansion.

    ---

    ### 4. Content Addition Trends
    - Content additions peaked in 2019.
    - The forecast model predicts a flat trend of approximately
      592 titles annually for 2022–2026.

    **Recommendation:** Use forecasting as an initial planning
    reference and improve predictions with more recent data.

    ---

    ### 5. Machine Learning Performance
    - Logistic Regression achieved the highest accuracy
      at approximately 98.24%.
    - Decision Tree and Random Forest also achieved high
      classification accuracy.

    **Recommendation:** Logistic Regression can serve as the
    initial classification model, subject to further validation.
    """)

    st.divider()

    st.subheader("⚠️ Project Limitations")

    st.markdown("""
    - The dataset contains catalogue metadata, not actual
      viewership, revenue, or customer engagement data.
    - The classification model predicts content type
      (Movie or TV Show), not audience preferences.
    - Forecast predictions are estimates and should not
      be treated as confirmed future additions.
    - Business recommendations are exploratory and require
      additional business data for validation.
    """)

    st.success("Business insights and recommendations generated successfully!")

st.divider()

# Display introductory information
st.subheader("Project Overview")

st.write(
    "This dashboard analyzes Netflix's content catalogue "
    "using exploratory data analysis, predictive modelling, "
    "and interactive visualizations."
)
