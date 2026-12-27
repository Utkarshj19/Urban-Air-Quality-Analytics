import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from analysis import clean_data, add_features, aqi_category, run_statistics

st.set_page_config(page_title="Airwise | Urban Air Analytics", page_icon="🌿", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:#f7f5ef;color:#26352d;}
h1,h2,h3 {font-family:'Manrope',sans-serif;color:#26352d;}
.block-container {padding-top:2rem;max-width:1400px;}
[data-testid="stSidebar"] {background:#ecefe5;border-right:1px solid #e3e1d6;}
[data-testid="stMetric"] {background:#fff;border:1px solid #e8e4d9;padding:18px 18px 14px;border-radius:15px;box-shadow:0 2px 8px rgba(38,53,45,.035);}
div[data-testid="stMetricValue"] {color:#365b45;font-family:'Manrope',sans-serif;}
.stButton>button, [data-testid="stDownloadButton"] button {background:#365b45;color:white;border-radius:10px;border:0;font-weight:600;}
.stButton>button:hover, [data-testid="stDownloadButton"] button:hover {background:#294936;color:white;border:0;}
[data-baseweb="tag"] {background:#6b8f71 !important;border:0 !important;border-radius:7px !important;}
[data-baseweb="tag"] span {color:#fff !important;}
[data-testid="stAlert"] {background:#f1eee2;border:1px solid #e4ddc9;border-left:4px solid #bd8b55;border-radius:12px;color:#514b3d;}
[data-testid="stAlert"] p {color:#514b3d;}
[data-baseweb="select"] > div {border-radius:10px;}
.stTabs [data-baseweb="tab-list"] {gap:18px;border-bottom:1px solid #e5e0d5;}
.stTabs [data-baseweb="tab"] {padding:12px 2px;color:#5d665d;}
.stTabs [aria-selected="true"] {color:#365b45 !important;}
.small-note {color:#77796f;font-size:12px;letter-spacing:.08em;font-weight:700;}
div[data-testid="stPlotlyChart"] {border-radius:12px;}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_demo():
    return pd.read_csv(Path("data/demo_air_quality.csv"))

st.sidebar.markdown("## 🌿 Airwise")
st.sidebar.caption("Urban Air Quality & Pollution Analytics")
uploaded = st.sidebar.file_uploader("Use your CPCB dataset (CSV)", type=["csv"])
if uploaded:
    raw = pd.read_csv(uploaded)
    source_label = "Uploaded dataset"
else:
    raw = load_demo()
    source_label = "Built-in demo dataset · synthetic"

st.sidebar.divider()
st.sidebar.markdown("### Explore")
city_options = sorted(raw["City"].dropna().unique()) if "City" in raw else []
selected_cities = st.sidebar.multiselect("Cities", city_options, default=city_options[:min(6,len(city_options))])
date_col = "Date" if "Date" in raw else None
if date_col:
    dates = pd.to_datetime(raw[date_col], errors="coerce").dropna()
    if len(dates):
        start, end = st.sidebar.date_input("Date range", value=(dates.min().date(), dates.max().date()))
    else:
        start, end = None, None
else:
    start, end = None, None

df, cleaning_log = clean_data(raw)
df = add_features(df)
if selected_cities:
    df = df[df["City"].isin(selected_cities)]
if start and end:
    df = df[df["Date"].between(pd.Timestamp(start), pd.Timestamp(end))]
if df.empty:
    st.warning("No records match these filters. Select another city or date range.")
    st.stop()

st.markdown("<div class='small-note'></div>", unsafe_allow_html=True)
st.title("Urban Air Quality")
st.write("A clear view of how pollution changes across Indian cities, seasons and time.")
st.caption(f"Data source: {source_label}  ·  {len(df):,} records in current view")
if "synthetic" in source_label:
    st.warning("Demo data is being used. These records are synthetic and are only for demonstrating the dashboard. Upload the CPCB city_day.csv file to analyse real observations.")

aqi_avg = df["AQI"].mean() if "AQI" in df else np.nan
pm_avg = df["PM2.5"].mean() if "PM2.5" in df else np.nan
worst_city = df.groupby("City")["AQI"].mean().idxmax() if "AQI" in df else "—"
severe_share = (df["AQI"] > 300).mean()*100 if "AQI" in df else 0
c1,c2,c3,c4 = st.columns(4)
c1.metric("Average AQI", f"{aqi_avg:.1f}" if pd.notna(aqi_avg) else "—")
c2.metric("Average PM2.5", f"{pm_avg:.1f}" if pd.notna(pm_avg) else "—", "µg/m³")
c3.metric("Highest average AQI", worst_city)
c4.metric("Severe readings", f"{severe_share:.1f}%")

tab1,tab2,tab3,tab4,tab5 = st.tabs(["Overview","City comparison","Pollutants & weather","Statistics","Data quality"])
with tab1:
    left,right = st.columns([1.55,1])
    with left:
        st.subheader("AQI trend over time")
        trend = df.groupby("Date",as_index=False)["AQI"].mean()
        fig=px.line(trend,x="Date",y="AQI",color_discrete_sequence=["#bd6b4b"])
        fig.update_layout(height=340,margin=dict(l=10,r=10,t=15,b=10),plot_bgcolor="white",paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig,use_container_width=True)
    with right:
        st.subheader("AQI category mix")
        cat=df["AQI"].apply(aqi_category).value_counts().rename_axis("Category").reset_index(name="Readings")
        fig=px.pie(cat,names="Category",values="Readings",hole=.58,color_discrete_sequence=["#6b8f71","#b9b77a","#d9a65d","#c77c5b","#a64f45","#70413b"])
        fig.update_layout(height=340,margin=dict(l=5,r=5,t=15,b=5),paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig,use_container_width=True)
    st.subheader("Seasonal pattern")
    seasonal=df.groupby("Season",as_index=False)["AQI"].mean()
    fig=px.bar(seasonal,x="Season",y="AQI",text_auto=".1f",color="Season",color_discrete_sequence=["#6b8f71","#d9a65d","#bd6b4b","#9aa58a"])
    fig.update_layout(showlegend=False,height=300,plot_bgcolor="white",paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig,use_container_width=True)
with tab2:
    st.subheader("Which cities have higher AQI?")
    city=df.groupby("City",as_index=False).agg(Mean_AQI=("AQI","mean"),Mean_PM25=("PM2.5","mean"),Records=("AQI","count")).sort_values("Mean_AQI",ascending=False)
    fig=px.bar(city,x="Mean_AQI",y="City",orientation="h",color="Mean_AQI",color_continuous_scale=["#d8d8b2","#bd6b4b"])
    fig.update_layout(yaxis={"categoryorder":"total ascending"},height=600,plot_bgcolor="white",paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig,use_container_width=True)
    st.dataframe(city.round(2),use_container_width=True,hide_index=True)
with tab3:
    st.subheader("Pollutants and weather")
    pollutants=[c for c in ["PM2.5","PM10","NO2","SO2","CO","O3"] if c in df]
    a,b=st.columns(2)
    with a:
        pollutant=st.selectbox("Choose pollutant",pollutants)
        fig=px.scatter(df.sample(min(2500,len(df)),random_state=1),x=pollutant,y="AQI",opacity=.45,trendline="ols",color_discrete_sequence=["#6b8f71"])
        fig.update_layout(height=370,plot_bgcolor="white",paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig,use_container_width=True)
    with b:
        weather=[c for c in ["Temperature","Humidity","Wind Speed","Rainfall"] if c in df]
        weather_col=st.selectbox("Weather factor",weather)
        fig=px.scatter(df.sample(min(2500,len(df)),random_state=2),x=weather_col,y="AQI",opacity=.45,trendline="ols",color_discrete_sequence=["#bd6b4b"])
        fig.update_layout(height=370,plot_bgcolor="white",paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig,use_container_width=True)
    corr_cols=[c for c in pollutants+weather+["AQI"] if c in df]
    st.subheader("Correlation heatmap")
    corr=df[corr_cols].corr(numeric_only=True)
    fig=px.imshow(corr,text_auto=".2f",color_continuous_scale="RdYlGn_r",aspect="auto")
    fig.update_layout(height=480,paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig,use_container_width=True)
with tab4:
    st.subheader("Statistical checks")
    stats=run_statistics(df)
    st.write("These tests help check whether visible differences are likely to be meaningful. Interpret p-values alongside sample size and data quality.")
    st.dataframe(pd.DataFrame(stats),use_container_width=True,hide_index=True)
    st.subheader("Simple linear regression")
    from sklearn.linear_model import LinearRegression
    xcol=st.selectbox("Predictor", [c for c in ["PM2.5","PM10","NO2","SO2","CO","O3","Temperature","Humidity","Wind Speed","Rainfall"] if c in df])
    model_df=df[[xcol,"AQI"]].dropna()
    if len(model_df)>2:
        model=LinearRegression().fit(model_df[[xcol]],model_df["AQI"])
        st.metric("R²",f"{model.score(model_df[[xcol]],model_df['AQI']):.3f}")
        st.write(f"Fitted relationship: AQI = {model.intercept_:.2f} + ({model.coef_[0]:.2f} × {xcol})")
with tab5:
    st.subheader("Cleaning summary")
    st.write("The application standardises column names, parses dates, removes duplicate rows and checks numeric values.")
    st.dataframe(pd.DataFrame(cleaning_log),use_container_width=True,hide_index=True)
    st.subheader("Preview of cleaned data")
    st.dataframe(df.head(100),use_container_width=True)
    st.download_button("Download filtered cleaned CSV",df.to_csv(index=False).encode("utf-8"),"cleaned_air_quality.csv","text/csv")

st.divider()
st.caption("Airwise · MCA Data Analytics Project · Python, Pandas, NumPy, Plotly, SciPy and Statsmodels")
