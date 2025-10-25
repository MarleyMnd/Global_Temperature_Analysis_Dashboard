"""
Data loading and caching utilities for Climate Dashboard
"""
import streamlit as st
import pandas as pd

@st.cache_data(show_spinner=False)
def load_data(filepath='data/GlobalLandTemperatures_GlobalLandTemperaturesByMajorCity.csv'):
    # I used caching here to avoid reloading on every interaction (the dataset is large)
    try:
        df = pd.read_csv(filepath, encoding='utf-8')
        # Check error? Empty df?
        if df.empty:
            st.error("Dataset is empty!")
            return None
        return df
    
    # Error no file
    except FileNotFoundError:
        st.error(f"Data file not found at {filepath}")
        st.info("Please ensure the dataset is in the 'data/' folder")
        return None
    # Other errors (if any)
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None
    

def get_data_info(df):
    # To get basic data about the raw dataset
    if df is None:
        return {}
    
    info = {
        'total_rows': len(df),
        'total_columns': len(df.columns),
        'columns': list(df.columns),
        'date_range': None,
        'missing_values': df.isnull().sum().sum(),
        'duplicates': df.duplicated().sum(),
        # Memory usage in megabytes for GreenIT :)
        'memory_usage': df.memory_usage(deep=True).sum() / 1024**2
    }
    
    # Find data columns with date info
    if 'dt' in df.columns:
        try:
            df_copy = df.copy()
            df_copy['dt'] = pd.to_datetime(df_copy['dt'], errors='coerce')
            info['date_range'] = (
                df_copy['dt'].min().strftime('%Y-%m-%d') if pd.notna(df_copy['dt'].min()) else 'Unknown',
                df_copy['dt'].max().strftime('%Y-%m-%d') if pd.notna(df_copy['dt'].max()) else 'Unknown'
            )
        except:
            pass
    
    return info

def get_license_text():
    return """
    **Dataset:** Global Temperature Records (1743-2013)
    
    **Source:** Kaggle - https://www.kaggle.com/datasets/maso0dahmed/global-temperature-records-1850-2022
    
    The original data was compiled from multiple climate monitoring stations and meteorological agencies worldwide.
    """