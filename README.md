# 🌍 Global Temperature Analysis Dashboard

An interactive Streamlit dashboard exploring 270 years of global temperature data (1743-2013) with comprehensive climate analysis, visualizations, and projections.

## 📋 Project Overview

This dashboard provides deep insights into historical temperature trends, regional climate variations, seasonal patterns, and future projections. It combines data science with climate science to tell the story of our planet's changing climate through interactive visualizations.

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- pip package manager

### Installation

1. **Clone or download the project files**

2. **Create a virtual environment (recommended)**
```bash
python -m venv climate_env
source climate_env/bin/activate  # On Windows: climate_env\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Required Data File
Download the dataset and place it in the project structure:
```text
data/
└── GlobalLandTemperatures_GlobalLandTemperaturesByMajorCity.csv
```

Dataset Source: Kaggle - [Global Temperature Records](https://www.kaggle.com/datasets/maso0dahmed/global-temperature-records-1850-2022)

## **📁 Project Structure**
```text
climate-dashboard/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── sections/             # Dashboard section modules
│   ├── intro.py          # Introduction page
│   ├── overview.py       # Data overview & KPIs
│   ├── deep_dives.py     # Visualizations & analysis
│   └── conclusions.py    # Insights & conclusions
├── utils/                # Utility modules
│   ├── io.py            # Data loading functions
│   ├── prep.py          # Data cleaning & processing
│   └── viz.py           # Visualization functions
└── data/                 # Dataset directory
    └── GlobalLandTemperatures_GlobalLandTemperaturesByMajorCity.csv
```

## **🎯 Running the Dashboard**

```bash
streamlit run app.py
```
The dashboard will open in your default browser at `http://localhost:8501`

### **📊 Dashboard Features**
1. Introduction 🌍
- Project overview and context
- Importance of temperature data
- Navigation guide

2. Main KPIs & Data Overview 📊
- Key climate indicators
- Data quality assessment
- Cleaning methodology
- Missing data analysis

3. Visualizations 📈
- Time Series Analysis: Annual trends, temperature anomalies, decadal comparisons
- Seasonal Patterns: Monthly variations, historical vs recent comparisons
- Regional Analysis: Geographic heatmaps, top warming regions, choropleth maps
- Future Projections: Temperature predictions to 2100 with multiple scenarios

4. Conclusions 💡
- Key findings and climate implications
- Geographic patterns of warming
- Three future scenarios (best case, current trend, worst case)
- Real-world impacts and actionable insights

### **🔧 Technical Features**
- Interactive Filtering: Year range sliders and region selectors
- Responsive Visualizations: Plotly charts with hover interactions
- Data Caching: Efficient loading and processing of large datasets
- Modular Architecture: Separated concerns for maintainability
- Quality Assessment: Comprehensive data cleaning and validation

### **📈 Key Insights**

The dashboard reveals:
- Clear warming acceleration post-1980
- Geographic inequality in climate impacts
- Seasonal pattern shifts over centuries
- Projected temperature increases under different scenarios
- Regional variations (polar amplification, continental vs coastal differences)
