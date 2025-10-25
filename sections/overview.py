import streamlit as st
import pandas as pd
import missingno as msno
import matplotlib.pyplot as plt
from utils.io import get_data_info


def render_overview(data_raw, data_clean, tables, quality_report):
	st.subheader("📊 Key Climate Indicators")

	if 'annual_avg' in tables and not tables['annual_avg'].empty:
		col1, col2, col3, col4 = st.columns(4)
        
		with col1:
			latest_year = int(tables['annual_avg']['year'].max())
			earliest_year = int(tables['annual_avg']['year'].min())
			latest_temp = tables['annual_avg'].loc[tables['annual_avg']['year'] == latest_year, 'avg_temp'].values[0]
			st.metric(
				label="Year span of the data",
				value=f"{earliest_year} - {latest_year}",
				delta=f"{latest_temp:.2f}°C average temp over 270 years",
				delta_color = "off"
			)
        
		with col2:
			earliest_temp = tables['annual_avg'].loc[tables['annual_avg']['year'] == tables['annual_avg']['year'].min(), 'avg_temp'].values[0]
			temp_increase = latest_temp - earliest_temp
			st.metric(
				label="Total Temperature Change",
				value=f"+{temp_increase:.2f}°C",
				delta=f"Since {int(tables['annual_avg']['year'].min())}"
			)
        
		with col3:
			total_records = len(data_raw)
			st.metric(
				label="Total Records",
				value=f"{total_records:,}",
				delta=f"{len(data_clean):,} clean records over 270 years",
				delta_color = "off"
			)
        
		with col4:
			if 'std_temp' in tables['annual_avg'].columns:
				avg_variability = tables['annual_avg']['std_temp'].mean()
				st.metric(
					label="Avg Variability",
					value=f"±{avg_variability:.2f}°C",
					delta="Standard deviation",
					delta_color = "off"
				)

	st.markdown("---")

	# ========== DATA QUALITY SECTION ==========
	st.subheader("🔍 Data Quality & Methodology")

	st.markdown("""
				7 columns: `dt`, `AverageTemperature`, `AverageTemperatureUncertainty`, `City`, `Country`, `Latitude`, `Longitude`
                
				`dt`: Date of the temperature record (monthly),

				`AverageTemperature`: Recorded average temperature in Celsius,
                
				`AverageTemperatureUncertainty`: Uncertainty of the temperature measurement,
                
				`City`: City name,
                
				`Country`: Country name,
                
				`Latitude` and `Longitude`: Geographical coordinates of the city.
				""")


	st.markdown("#### Data Limitations")
	st.markdown("""
	**Known Issues:**
	- Early records (pre-1850) might be less reliable and sparser
	- Science didn't have standardized methods in early years neither evolved at the same pace everywhere in the world
	- Some regions still have sparse coverage because of their remoteness or size (Russia or Canada for example)
	- Urban heat island effects may influence some modern measurements""")

	msno_col1, msno_col2 = st.columns(2)
	with msno_col1:
		st.markdown("##### Missing Data Matrix (Raw Dataset)")
		fig, ax = plt.subplots(figsize=(8, 3))
		msno.matrix(data_raw, ax=ax, sparkline=False)
		ax.tick_params(axis='x', labelsize=5)
		ax.tick_params(axis='y', labelsize=5)
		st.pyplot(fig)
	with msno_col2:
		st.markdown("##### Missing Data Matrix (Clean Dataset)")
		fig, ax = plt.subplots(figsize=(8, 3))
		msno.matrix(data_clean, ax=ax, sparkline=False)
		ax.tick_params(axis='x', labelsize=5)
		ax.tick_params(axis='y', labelsize=5)
		st.pyplot(fig)


	# Missing data visualization
	if quality_report and quality_report.get('missing_by_column'):
		missing_data = pd.DataFrame(
			list(quality_report['missing_by_column'].items()),
			columns=['Column', 'Missing Count']
		)
		missing_data = missing_data[missing_data['Missing Count'] > 0].sort_values('Missing Count', ascending=False)
        
		if not missing_data.empty:
			st.bar_chart(missing_data.set_index('Column'))
		else:
			quality_col1, quality_col2 = st.columns([2, 1])

			with quality_col1:
				st.markdown("#### Raw Dataset Overview")
				raw_info = get_data_info(data_raw)
				if raw_info:
					info_df = pd.DataFrame([
						{"Property": "Number of rows", "Value": f"{raw_info['total_rows']:,}"},
						{"Property": "Date range", "Value": f"From {raw_info['date_range'][0]} to {raw_info['date_range'][1]}" if raw_info['date_range'] else "N/A"},
						{"Property": "Number of missing values", "Value": f"{raw_info['missing_values']:,}"},
						{"Property": "Number of duplicates", "Value": f"{raw_info['duplicates']:,}"},
						{"Property": "Memory Usage (MB)", "Value": f"{raw_info['memory_usage']:.2f}"},
					])
					st.dataframe(info_df, hide_index=True)
				else:
					st.info("No raw data info available.")

			with quality_col2:
				st.markdown("#### Clean Dataset Overview")
				
				if quality_report:
					quality_df = pd.DataFrame([
						{"Metric": "Number of rows", "Value": f"{quality_report['cleaned_rows']:,}"},
						{"Metric": "Number of deleted rows", "Value": f"{quality_report['rows_removed']:,}"},
						{"Metric": "Number of missing values", "Value": "0"}
					])
					
					st.dataframe(quality_df, hide_index=True)
					
					st.success("✅ No missing data anymore after cleaning!")

			st.warning("""
					Important note: I had 11002 missing `AverageTemperature` and `AverageTemperatureUncertainty` couples which is equivalent to 22004 missing values, that is why I only dropped 11002 rows to obtain 0 missing values.
				""")

	st.markdown("""
				#### Methodology & Data Cleaning Steps
				**Type conversions:**
				- I converted `dt` to datetime
				- I also converted temperature columns to numeric, coercing errors to NaN

				**Outliers handling:**
				- I decided to get rid of outliers (less than -90°C and more than 60°C) because they are likely due to measurement errors or equipment malfunctions
                
				**Handling missing values:**
				- I excluded missing dates from time series analysis
				- I also excluded missing temperature values from averages and aggregations
				- I aggregated regional data by year for trend analysis
                
				**Creation of new columns:**
				- I extracted `year`, `month`, and `day` from `dt` to get better insights and details from the raw data
				- I created a `decade` column for decadal trend analysis
				- I created a `temp_anomaly` column to show deviations from a historical baseline (1850-1900 by default)
				- I created `baseline_period` column to store the baseline period used for anomaly calculations
				- I created `baseline_avg` to represent the average temperature during the baseline period
                
				**Aggregated tables:**
				- `annual_avg`: Yearly global average temperatures including metrics like the mean and standard deviation
				- `decade_avg`: Average temperatures by decade to visualize long-term trends
				- `monthly_pattern`: Average temperatures for each month across all years to show seasonal patterns
				- `by_region`: Yearly average temperatures by region to compare geographic variations
				""")

	# ========== FOOTER ==========
	st.markdown(
		"""
	---
	
	<div style='text-align: center; color: #666; padding: 2rem;'>
		<p><strong>Dashboard Created by:</strong> Marley MENARD | marley.menard@efrei.fr</p>
		<p>#EFREIDataStories2025 | Built with Streamlit</p>
		<p><em>Data Source: Kaggle - Global Temperature Records (1743-2013)</em></p>
	</div>
	""",
		unsafe_allow_html=True,
	)