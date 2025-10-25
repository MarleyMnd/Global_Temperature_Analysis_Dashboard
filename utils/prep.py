import pandas as pd
import numpy as np

def clean_temperature_data(df_raw):
    df = df_raw.copy()
    
    # break donw the date into year, month, decade for easier analysis later
    df['date'] = pd.to_datetime(df['dt'], errors='coerce')
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['decade'] = (df['year'] // 10) * 10
    
    # Clean temperature columns
    df['AverageTemperature'] = pd.to_numeric(df['AverageTemperature'], errors='coerce')
    df['AverageTemperatureUncertainty'] = pd.to_numeric(df['AverageTemperatureUncertainty'], errors='coerce')
    
    # Remove physically impossible temperatures
    df.loc[(df['AverageTemperature'] < -90) | (df['AverageTemperature'] > 60), 'AverageTemperature'] = np.nan
    # I chose -90 and 60 because the temperatures are in Celsius and these are extreme but possible values on Earth.
    
    # Drop rows where there is no date or temperature (I could replace by the mean but I think I already have a lot of data anyway)
    df = df.dropna(subset=['date', 'AverageTemperature'])
    
    # Clean country and city names
    if 'Country' in df.columns:
        df['Country'] = df['Country'].str.strip()
    if 'City' in df.columns:
        df['City'] = df['City'].str.strip()
    
    return df

def create_aggregated_tables(df):
    tables = {}
    
    # Annual global average
    tables['annual_avg'] = df.groupby('year').agg({
        'AverageTemperature': ['mean', 'std', 'count']
    }).reset_index()
    tables['annual_avg'].columns = ['year', 'avg_temp', 'std_temp', 'count']
    
    # Decadal trends
    tables['decade_avg'] = df.groupby('decade')['AverageTemperature'].mean().reset_index()
    tables['decade_avg'].columns = ['decade', 'avg_temp']
    
    # Monthly patterns (all years combined)
    tables['monthly_pattern'] = df.groupby('month')['AverageTemperature'].mean().reset_index()
    tables['monthly_pattern'].columns = ['month', 'avg_temp']
    
    # By country (if available)
    if 'Country' in df.columns:
        tables['by_region'] = df.groupby(['Country', 'year'])['AverageTemperature'].mean().reset_index()
        tables['by_region'].columns = ['region', 'year', 'avg_temp']
    
    # By city (top cities only to avoid massive dataset)
    if 'City' in df.columns and 'Country' in df.columns:
        # Get top 50 cities by data availability
        top_cities = df.groupby(['City', 'Country']).size().nlargest(50).index
        df_top_cities = df[df.set_index(['City', 'Country']).index.isin(top_cities)].copy()
        
        df_top_cities['location'] = df_top_cities['City'] + ', ' + df_top_cities['Country']
        tables['by_city'] = df_top_cities.groupby(['location', 'year'])['AverageTemperature'].mean().reset_index()
        tables['by_city'].columns = ['location', 'year', 'avg_temp']
    
    return tables

def get_temperature_column(df):
    if 'AverageTemperature' in df.columns:
        return 'AverageTemperature'
    
    # if there is no column average temperature column we will go for any column with 'temp' in its name
    temp_cols = [col for col in df.columns if 'temp' in col.lower()]
    if temp_cols:
        return temp_cols[0]
    
    return None

def calculate_temperature_anomaly(df, baseline_start=1800, baseline_end=1900):
    if 'AverageTemperature' not in df.columns or 'year' not in df.columns:
        return df
    
    # Calculate baseline average
    baseline_data = df[(df['year'] >= baseline_start) & (df['year'] <= baseline_end)]
    
    if len(baseline_data) == 0:
        # If baseline period has no data, use entire dataset mean
        baseline_avg = df['AverageTemperature'].mean()
    else:
        baseline_avg = baseline_data['AverageTemperature'].mean()
    
    # Calculate anomaly
    df['temp_anomaly'] = df['AverageTemperature'] - baseline_avg
    df['baseline_period'] = f"{baseline_start}-{baseline_end}"
    df['baseline_avg'] = baseline_avg
    
    return df

def get_data_quality_report(df_raw, df_clean):
    report = {
        'original_rows': len(df_raw),
        'cleaned_rows': len(df_clean),
        'rows_removed': len(df_raw) - len(df_clean),
        'missing_by_column': df_clean.isnull().sum().to_dict(),
        'duplicates': df_clean.duplicated().sum(),
        'date_range': None
    }
    
    if 'year' in df_clean.columns:
        report['date_range'] = (int(df_clean['year'].min()), int(df_clean['year'].max()))
    
    if 'Country' in df_clean.columns:
        report['unique_countries'] = df_clean['Country'].nunique()
    
    if 'City' in df_clean.columns:
        report['unique_cities'] = df_clean['City'].nunique()
    
    if 'AverageTemperatureUncertainty' in df_clean.columns:
        report['avg_uncertainty'] = df_clean['AverageTemperatureUncertainty'].mean()
    
    return report