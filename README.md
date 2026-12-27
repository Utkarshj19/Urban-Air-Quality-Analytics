::: {align="center"}
# 🌿 Airwise

### Urban Air Quality & Pollution Analytics System

**An interactive data analytics dashboard for exploring air pollution
patterns across Indian cities.**

Built with Python · Streamlit · Pandas · Plotly · SciPy · Scikit-learn

`<br>`{=html}

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Academic%20Project-6B8F71?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
:::

------------------------------------------------------------------------

## 📖 Overview

Airwise is a Python-based urban air quality analytics application that
turns raw environmental data into an interactive analytical experience.
It helps explore how the Air Quality Index (AQI), particulate matter,
other pollutants, and weather variables vary across cities and seasons.

The application combines a reusable data-processing pipeline with a
five-tab Streamlit dashboard. Users can explore the included
demonstration dataset or upload a compatible CPCB `city_day.csv` file
for analysis.

### What Airwise can do

-   Explore AQI trends over time and compare selected Indian cities.
-   Examine pollutant and weather relationships using interactive
    charts.
-   Review seasonal patterns and AQI category distributions.
-   Run statistical tests and simple linear regression.
-   Inspect data-cleaning actions and potential outliers.
-   Download the filtered, cleaned dataset as a CSV file.

> \[!IMPORTANT\] **Demonstration dataset:** The bundled
> `data/demo_air_quality.csv` contains **9,490 synthetic daily
> observations across 26 Indian cities for 2019**. It is provided to
> demonstrate the application and its analytical workflow; it is not a
> collection of actual CPCB measurements. Upload a real, compatible CPCB
> dataset when you want to analyse observed measurements.

------------------------------------------------------------------------

## ✨ Dashboard Features

  -----------------------------------------------------------------------
  Module                              What it includes
  ----------------------------------- -----------------------------------
  **Overview**                        Average AQI, average PM2.5,
                                      highest-average-AQI city,
                                      severe-reading share, AQI trend,
                                      category distribution and seasonal
                                      comparison

  **City Comparison**                 City-wise average AQI, average
                                      PM2.5, ranking chart and summary
                                      table

  **Pollutants & Weather**            Pollutant/AQI scatter plots,
                                      weather/AQI scatter plots,
                                      regression trendlines and
                                      correlation heatmap

  **Statistics**                      Weekday/weekend Welch's t-test,
                                      seasonal One-Way ANOVA, Pearson
                                      correlations and selectable simple
                                      linear regression

  **Data Quality**                    Cleaning audit log, cleaned-data
                                      preview and CSV download
  -----------------------------------------------------------------------

### Data processing capabilities

-   Normalizes supported column names and aliases.
-   Parses dates and converts supported measurements to numeric values.
-   Removes rows with invalid dates or missing city values.
-   Removes duplicate records.
-   Fills missing numeric values using the column median.
-   Flags potential outliers using the Interquartile Range (IQR) rule.
-   Derives year, month, weekday, season and AQI category features.

Potential outliers are **reported, not automatically removed**. This
keeps unusual observations available for inspection instead of assuming
every extreme value is invalid.

------------------------------------------------------------------------

## 🧪 Statistical Methods

  -----------------------------------------------------------------------
  Method                              How it is used
  ----------------------------------- -----------------------------------
  **Welch's independent two-sample    Compares weekday and weekend AQI
  t-test**                            values

  **One-Way ANOVA**                   Tests AQI differences across
                                      seasons

  **Pearson correlation**             Measures linear association between
                                      AQI and pollutant/weather variables

  **Simple linear regression**        Fits AQI against a selected
                                      predictor and reports the model's
                                      R²
  -----------------------------------------------------------------------

The dashboard presents test statistics and p-values alongside the
results. Statistical significance should be interpreted in context,
including sample size, data quality and the fact that correlation does
not establish causation.

------------------------------------------------------------------------

## 🧰 Technology Stack

  Technology                           Role in the project
  ------------------------------------ -------------------------------------------------
  **Python 3.10+**                     Application and analysis logic
  **Streamlit**                        Interactive web dashboard
  **Pandas**                           CSV ingestion, cleaning, grouping and export
  **NumPy**                            Numerical operations and missing-value handling
  **Plotly Express & Graph Objects**   Interactive charts and heatmaps
  **SciPy**                            Statistical hypothesis testing
  **Scikit-learn**                     Simple linear regression
  **Statsmodels**                      OLS trendlines used in Plotly visualizations

------------------------------------------------------------------------

## 🏗️ Application Architecture

Airwise separates the analytical logic from the dashboard interface.

``` text
                 ┌──────────────────────────┐
                 │       Data Input         │
                 │                          │
                 │  Demo CSV / Uploaded CSV │
                 └────────────┬─────────────┘
                              │
                              ▼
                 ┌──────────────────────────┐
                 │       app.py             │
                 │  Dataset loading, UI,    │
                 │  filters and dashboard   │
                 └────────────┬─────────────┘
                              │
                              ▼
                 ┌──────────────────────────┐
                 │       analysis.py        │
                 │                          │
                 │  clean_data()            │
                 │  add_features()          │
                 │  aqi_category()           │
                 │  run_statistics()        │
                 └────────────┬─────────────┘
                              │
                              ▼
                 ┌──────────────────────────┐
                 │     Analytical Views     │
                 │                          │
                 │  AQI trends & city view  │
                 │  Pollutant relationships │
                 │  Statistical analysis    │
                 │  Data quality audit      │
                 └────────────┬─────────────┘
                              │
                              ▼
                 ┌──────────────────────────┐
                 │       CSV Export         │
                 │  Filtered, cleaned data  │
                 └──────────────────────────┘
```

### Project structure

``` text
Urban-Air-Quality-Analytics/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── demo_air_quality.csv
│
├── app.py
├── analysis.py
├── requirements.txt
├── run_windows.bat
├── README.md
├── LICENSE
└── .gitignore
```

  -----------------------------------------------------------------------
  File / folder                       Description
  ----------------------------------- -----------------------------------
  `app.py`                            Streamlit application, dataset
                                      upload, filters, KPI cards, five
                                      dashboard tabs, visualizations and
                                      CSV export

  `analysis.py`                       Reusable data-cleaning,
                                      feature-engineering, AQI
                                      categorization and statistical
                                      functions

  `data/demo_air_quality.csv`         Synthetic demonstration dataset
                                      bundled with the project

  `.streamlit/config.toml`            Streamlit theme and server
                                      configuration

  `requirements.txt`                  Python package dependencies

  `run_windows.bat`                   Windows script to install
                                      dependencies and launch the
                                      dashboard

  `.gitignore`                        Files and folders excluded from Git
                                      tracking
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 📊 Demonstration Dataset

The bundled dataset contains:

  Attribute       Details
  --------------- ------------------------------------
  Records         9,490 daily observations
  Cities          26 Indian cities
  Date coverage   1 January 2019 -- 31 December 2019
  Variables       13 fields
  Data type       Synthetic demonstration data

### Dataset variables

  Category             Fields
  -------------------- -----------------------------------------------------
  Location and time    `City`, `Date`
  Particulate matter   `PM2.5`, `PM10`
  Gaseous pollutants   `NO2`, `SO2`, `CO`, `O3`
  Air quality          `AQI`
  Weather              `Temperature`, `Humidity`, `Wind Speed`, `Rainfall`

### AQI categories

The application maps AQI values into six categories:

    AQI range Category
  ----------- --------------
        0--50 Good
      51--100 Satisfactory
     101--200 Moderate
     201--300 Poor
     301--400 Very Poor
    Above 400 Severe

### Use a CPCB-compatible dataset

Use the CSV uploader in the dashboard sidebar to select your own
dataset. At minimum, the input must contain `City` and `Date` columns.
The application recognizes supported pollutant and weather columns and
selected aliases.

------------------------------------------------------------------------

## 🔍 Findings from the Demonstration Dataset

The project analysis report records the following results for the
bundled synthetic dataset:

  Metric                                Reported result
  -------------------------------- --------------------
  Overall mean AQI                               127.77
  Overall mean PM2.5                       105.57 µg/m³
  Highest average AQI city           Lucknow --- 160.93
  Lowest average AQI city               Noida --- 84.03
  PM2.5--AQI Pearson correlation                  0.902
  PM10--AQI Pearson correlation                   0.882

The report also records seasonal variation in AQI, with the highest
seasonal mean in winter.

> These are results from the synthetic demonstration data only. They
> should not be presented as actual city pollution measurements or used
> as evidence of current air quality.

------------------------------------------------------------------------

## 🚀 Getting Started

### Prerequisites

-   Python **3.10 or later**
-   `pip`
-   Git (optional, for cloning the repository)

### 1. Clone the repository

``` bash
git clone https://github.com/Utkarshj19/Urban-Air-Quality-Analytics.git
```

### 2. Open the project directory

``` bash
cd Urban-Air-Quality-Analytics
```

### 3. Create a virtual environment

``` bash
python -m venv .venv
```

Activate it on Windows:

``` bash
.venv\Scripts\activate
```

Activate it on macOS/Linux:

``` bash
source .venv/bin/activate
```

### 4. Install dependencies

``` bash
pip install -r requirements.txt
```

### 5. Launch the dashboard

``` bash
streamlit run app.py
```

Open the local address printed in the terminal. By default, Streamlit
uses:

``` text
http://localhost:8501
```

### Windows quick launch

You can also run:

``` text
run_windows.bat
```

The batch file installs the packages listed in `requirements.txt` and
starts the Streamlit application.

------------------------------------------------------------------------

## 🧑‍💻 Development & Implementation

**Developer: Utkarsh Jaiswal**

I designed and implemented the Airwise system, covering its data
preparation, analytical processing, dashboard development and
application setup.

Key areas of implementation:

-   Prepared the synthetic demonstration dataset and added support for
    user-uploaded CPCB-compatible CSV files.
-   Implemented column alias normalization, date parsing, numeric
    conversion and data validation.
-   Developed duplicate handling, median-based missing-value imputation
    and IQR-based outlier flagging.
-   Engineered temporal and seasonal features and implemented AQI
    categorization.
-   Implemented statistical testing, Pearson correlation analysis and
    simple linear regression.
-   Built the five-tab Streamlit dashboard and its interactive Plotly
    visualizations.
-   Added city/date filters, data-quality audit logs and cleaned CSV
    export.
-   Configured project dependencies, the Streamlit theme and the Windows
    launcher.

------------------------------------------------------------------------

## ✅ Testing

The project report documents successful checks for the following
application workflows:

-   Loading the default demonstration dataset.
-   Normalizing supported CPCB-style column aliases.
-   Handling missing values and duplicate records.
-   Flagging IQR-based outliers without deleting them.
-   Updating dashboard results using city and date filters.
-   Handling filters that return no matching records.
-   Running statistical tests and displaying results.
-   Fitting the simple linear regression model.
-   Downloading the filtered, cleaned CSV.

------------------------------------------------------------------------

## 🔮 Future Improvements

-   Integrate live or regularly updated CPCB data sources.
-   Add multi-variable regression models.
-   Explore ARIMA/SARIMA time-series forecasting.
-   Add geographic visualizations for city-level comparisons.
-   Introduce real-time AQI monitoring and alerts.
-   Expand the historical dataset for broader analysis.

------------------------------------------------------------------------

## 📚 References

-   Central Pollution Control Board (CPCB), Government of India ---
    National Air Quality Index.
-   [Pandas Documentation](https://pandas.pydata.org/docs/)
-   [NumPy Documentation](https://numpy.org/doc/)
-   [Streamlit Documentation](https://docs.streamlit.io/)
-   [Plotly Python Documentation](https://plotly.com/python/)
-   [SciPy Documentation](https://docs.scipy.org/)
-   [Scikit-learn Documentation](https://scikit-learn.org/stable/)
-   [Statsmodels Documentation](https://www.statsmodels.org/stable/)

------------------------------------------------------------------------

## 📄 License

This project is licensed under the **MIT License**. See the
[`LICENSE`](LICENSE) file for details.

------------------------------------------------------------------------

::: {align="center"}
**Airwise --- Turning air quality data into understandable insights.**

Developed by **Utkarsh Jaiswal**\
Jaypee Institute of Information Technology, Noida
:::
