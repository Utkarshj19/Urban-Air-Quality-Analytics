import pandas as pd
import numpy as np
from scipy import stats

ALIASES = {
    "city":"City","date":"Date","pm2.5":"PM2.5","pm10":"PM10","no2":"NO2",
    "so2":"SO2","co":"CO","o3":"O3","aqi":"AQI","temperature":"Temperature",
    "temp":"Temperature","humidity":"Humidity","wind speed":"Wind Speed",
    "windspeed":"Wind Speed","rainfall":"Rainfall","rain":"Rainfall"
}
NUMERIC = ["PM2.5","PM10","NO2","SO2","CO","O3","AQI","Temperature","Humidity","Wind Speed","Rainfall"]

def clean_data(source):
    df=source.copy()
    before=len(df)
    df.columns=[str(c).strip() for c in df.columns]
    rename={}
    for c in df.columns:
        key=c.lower().replace("_"," ").strip()
        key=key.replace("pm 2.5","pm2.5").replace("pm 10","pm10")
        if key in ALIASES: rename[c]=ALIASES[key]
    df=df.rename(columns=rename)
    log=[]
    if "Date" not in df or "City" not in df:
        raise ValueError("CSV must contain City and Date columns. CPCB city_day.csv is supported.")
    df["Date"]=pd.to_datetime(df["Date"],errors="coerce")
    for c in NUMERIC:
        if c in df:
            df[c]=pd.to_numeric(df[c],errors="coerce")
    bad_dates=int(df["Date"].isna().sum())
    df=df.dropna(subset=["Date","City"])
    log.append({"Check":"Invalid dates / missing city","Rows affected":bad_dates,"Action":"Removed rows"})
    duplicates=int(df.duplicated().sum())
    df=df.drop_duplicates()
    log.append({"Check":"Duplicate rows","Rows affected":duplicates,"Action":"Removed duplicates"})
    for c in NUMERIC:
        if c in df:
            missing=int(df[c].isna().sum())
            if missing:
                # Median imputation is transparent and preserves the row for exploratory analysis.
                df[c]=df[c].fillna(df[c].median())
            log.append({"Check":f"Missing {c}","Rows affected":missing,"Action":"Filled with column median" if missing else "No action"})
            if c in df and len(df)>4:
                q1,q3=df[c].quantile([.25,.75]); iqr=q3-q1
                out=((df[c]<q1-1.5*iqr)|(df[c]>q3+1.5*iqr)).sum()
                log.append({"Check":f"Potential outliers in {c}","Rows affected":int(out),"Action":"Flagged using IQR; not deleted"})
    log.insert(0,{"Check":"Input rows","Rows affected":before,"Action":f"{len(df)} rows retained"})
    return df,log

def aqi_category(value):
    if pd.isna(value): return "Unknown"
    if value<=50: return "Good"
    if value<=100: return "Satisfactory"
    if value<=200: return "Moderate"
    if value<=300: return "Poor"
    if value<=400: return "Very Poor"
    return "Severe"

def add_features(df):
    df=df.copy()
    df["Year"]=df["Date"].dt.year
    df["Month"]=df["Date"].dt.month_name()
    df["Weekday"]=df["Date"].dt.day_name()
    df["Season"]=df["Date"].dt.month.map({12:"Winter",1:"Winter",2:"Winter",3:"Summer",4:"Summer",5:"Summer",6:"Monsoon",7:"Monsoon",8:"Monsoon",9:"Monsoon",10:"Post-monsoon",11:"Post-monsoon"})
    if "AQI" in df: df["AQI Category"]=df["AQI"].apply(aqi_category)
    return df

def run_statistics(df):
    results=[]
    if "Weekday" in df and "AQI" in df:
        weekday=df.loc[~df["Weekday"].isin(["Saturday","Sunday"]),"AQI"].dropna()
        weekend=df.loc[df["Weekday"].isin(["Saturday","Sunday"]),"AQI"].dropna()
        if len(weekday)>1 and len(weekend)>1:
            t,p=stats.ttest_ind(weekday,weekend,equal_var=False)
            results.append({"Question":"Weekday vs weekend AQI","Test":"Welch's t-test","Statistic":round(float(t),3),"p-value":round(float(p),5)})
    if "Season" in df and "AQI" in df:
        groups=[g["AQI"].dropna().values for _,g in df.groupby("Season") if len(g)>1]
        if len(groups)>1:
            f,p=stats.f_oneway(*groups)
            results.append({"Question":"AQI difference across seasons","Test":"One-way ANOVA","Statistic":round(float(f),3),"p-value":round(float(p),5)})
    for c in ["PM2.5","PM10","NO2","SO2","CO","O3","Temperature","Humidity","Wind Speed","Rainfall"]:
        if c in df and df[c].nunique()>1 and "AQI" in df:
            r,p=stats.pearsonr(df[c],df["AQI"])
            results.append({"Question":f"{c} relationship with AQI","Test":"Pearson correlation","Statistic":round(float(r),3),"p-value":round(float(p),5)})
    return results
