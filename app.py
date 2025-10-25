import streamlit as st
from utils.io import load_data, get_license_text
from utils.prep import (clean_temperature_data, create_aggregated_tables, calculate_temperature_anomaly, get_data_quality_report)
from sections.intro import render_intro
from sections.overview import render_overview
from sections.deep_dives import render_deep_dives
from sections.conclusions import render_conclusions

st.set_page_config(
    page_title="Global Temperature Analysis from 1743 to 2013",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Data loading with caching
@st.cache_data(show_spinner=False)
def get_data():
    """Load and process all data"""
    with st.spinner("Loading climate data..."):
        # Load raw data
        df_raw = load_data('data/GlobalLandTemperatures_GlobalLandTemperaturesByMajorCity.csv')
        
        if df_raw is None:
            return None, None, None, None
        
        # Clean data
        df_clean = clean_temperature_data(df_raw)
        
        # Calculate anomalies
        df_clean = calculate_temperature_anomaly(df_clean)
        
        # Create aggregated tables
        tables = create_aggregated_tables(df_clean)
        
        # Quality report
        quality_report = get_data_quality_report(df_raw, df_clean)
        
        return df_raw, df_clean, tables, quality_report
    
data_raw, data_clean, tables, quality_report = get_data()

if data_raw is None:
    st.error("⚠️ Unable to load data. Please ensure the dataset is in the 'data/' folder.")
    st.info("Expected file: data/GlobalLandTemperatures_GlobalLandTemperaturesByMajorCity.csv")
    st.stop()

# Compute min/max year early for use in sidebar and visualizations
min_year = int(data_clean['year'].min()) if 'year' in data_clean.columns else None
max_year = int(data_clean['year'].max()) if 'year' in data_clean.columns else None

# ========== SIDEBAR ==========
with st.sidebar:
    st.markdown("# Navigation")
    
    # Page selection menu
    page = st.selectbox(
        "Choose a section:",
        ["1. Introduction 🌍", "2. Main KPIs & Data Overview 📊", "3. Visualizations 📈", "4. Conclusions 💡"],
        help="Navigate between different sections of the dashboard"
    )
    
    st.markdown("---")
    
    # Show filters only for Visualizations page
    if page == "3. Visualizations 📈":
        st.markdown("# Parameters")
        st.markdown("#### Year range")
        
        # Year range filter
        if 'year' in data_clean.columns:
            year_range = st.slider(
                "Select Year Range",
                min_value=min_year,
                max_value=max_year,
                value=(min_year, max_year),
                help="Filter data by year range (from 1743 to 2013)"
            )
        else:
            year_range = None
        
        st.markdown("#### Region")

        # Region filter
        region_cols = [col for col in data_clean.columns if any(x in col.lower() for x in ['country', 'region', 'location'])]
        if region_cols:
            region_col = region_cols[0]
            all_regions = ['All'] + sorted(data_clean[region_col].dropna().unique().tolist())
            selected_regions = st.multiselect(
                "Select Regions",
                options=all_regions,
                default=['All'],
                help="Filter by specific regions"
            )
        else:
            selected_regions = ['All']
            region_col = None
        
        st.markdown("---")
    else:
        # Set default values when not on Visualizations page
        year_range = (min_year, max_year) if min_year and max_year else None
        selected_regions = ['All']
        region_cols = [col for col in data_clean.columns if any(x in col.lower() for x in ['country', 'region', 'location'])]
        region_col = region_cols[0] if region_cols else None

    # About section
    with st.expander("About This Dashboard"):
        st.markdown("""
        This interactive dashboard explores global temperature records from 1743 to 2013.
        
        **Features:**
        - Data quality insights
        - Time series analysis
        - Temperature anomalies
        - Decadal trends
        - Regional comparisons
        - Projection: worst-case and best-case scenarios
        """)
    
    # License
    with st.expander("Data License"):
        st.markdown(get_license_text())

# Apply filters (used only for Visualizations page)
df_filtered = data_clean.copy()
if year_range and 'year' in df_filtered.columns:
    df_filtered = df_filtered[(df_filtered['year'] >= year_range[0]) & (df_filtered['year'] <= year_range[1])]

if 'All' not in selected_regions and region_col:
    df_filtered = df_filtered[df_filtered[region_col].isin(selected_regions)]

# ========== MAIN CONTENT ==========
# Render the selected page
if page == "1. Introduction 🌍":
    render_intro()

elif page == "2. Main KPIs & Data Overview 📊":
    render_overview(data_raw=data_raw, data_clean=data_clean, tables=tables, quality_report=quality_report)

elif page == "3. Visualizations 📈":
    render_deep_dives(
        df_filtered=df_filtered,
        data_clean=data_clean,
        tables=tables,
        region_col=region_col,
        selected_regions=selected_regions,
        year_range=year_range,
        min_year=min_year,
        max_year=max_year
    )

elif page == "4. Conclusions 💡":
    render_conclusions()