import streamlit as st
import plotly.express as px
from utils.prep import calculate_temperature_anomaly, get_temperature_column
from utils.viz import (temperature_timeseries, temperature_anomaly_chart, decade_comparison_chart, monthly_pattern_chart, regional_heatmap, decadal_choropleth_map, seasonal_comparison_chart, temperature_prediction_chart)


def render_deep_dives(df_filtered, data_clean, tables, region_col, selected_regions, year_range, min_year, max_year):
	"""Render time series, seasonal patterns and regional analysis sections."""
	# ========== TIME SERIES SECTION ==========
	st.subheader("📈 Temperature Trends Over Time")

	tab1, tab2, tab3 = st.tabs(["Annual Trends", "Temperature Anomalies", "Decadal Comparison"])

	with tab1:
		if 'annual_avg' in tables and not tables['annual_avg'].empty:
			# Filter annual_avg table by selected year range
			annual_avg_filtered = tables['annual_avg'][
				(tables['annual_avg']['year'] >= year_range[0]) & (tables['annual_avg']['year'] <= year_range[1])
			] if year_range else tables['annual_avg']
			st.plotly_chart(
				temperature_timeseries(annual_avg_filtered, "Global Average Temperature (Annual)"),
				config={"responsive": True}
			)
			st.markdown("""This graph doesn't react to region selection as it shows the global average. Feel free to zoom in using the year range slider in the sidebar.""")
			st.caption("""
				##### 💡 **Analysis:**

				- **1796:** The start of industrial air pollution may have caused a small warming effect.  
				- **1808:** A huge volcanic eruption led to a short cooling of the Earth for a few years until 1812. Its location is uncertain but it's been proven that it happened by ice cores analysis in the 1990s.  
				- **1861:** A drop of about 2°C was observed globally, likely due to the eruption of Dubbia in Eritrea. Countries in the nothern hemisphere countries documented a severely cold winter that year. Source: https://www.historylink.org/file/164

				However, we have to keep in mind that for the events of 1796 and 1808, the huge temperature jumps sometimes shown for these years are probably exaggerated: scientists only estimated past temperatures later using tree rings, ice cores, and soil layers, so the exact numbers are uncertain.
				""")

		else:
			st.warning("Annual average data not available")

	with tab2:
		st.markdown("⚙️ Baseline Settings for Anomaly Calculation")
		set1, set2 = st.columns(2)
		with set1:
			baseline_start = st.number_input(
				"Baseline Start Year",
				value=1800,
				min_value=min_year if min_year is not None else 0,
				max_value=max_year if max_year is not None else 9999,
				key="baseline_start_tab"
			)
		with set2:
			baseline_end = st.number_input(
				"Baseline End Year",
				value=1900,
				min_value=min_year if min_year is not None else 0,
				max_value=max_year if max_year is not None else 9999,
				key="baseline_end_tab"
			)

		# Recalculate anomaly with user-selected baseline
		if df_filtered.empty:
			st.warning("No data available for the selected region and year range. Choose a region to study or a different period of time in the sidebar menu.")
		elif 'year' in df_filtered.columns:
			df_anomaly = calculate_temperature_anomaly(df_filtered, baseline_start, baseline_end)
            
			# Create annual anomaly table
			temp_col = get_temperature_column(df_anomaly)
            
			if temp_col and 'temp_anomaly' in df_anomaly.columns:
				annual_anomaly = df_anomaly.groupby('year').agg({
					'temp_anomaly': 'mean'
				}).reset_index()
				annual_anomaly.columns = ['year', 'temp_anomaly']
                
				fig_anomaly = temperature_anomaly_chart(annual_anomaly, f"{baseline_start}-{baseline_end}")
				if fig_anomaly:
					st.plotly_chart(fig_anomaly, config={"responsive": True})
                    
					st.caption("""
						##### 💡 **Analysis (based on a the 1800-1900 baseline)(region parameter set to "All"):**

						- **1796:** We can confirm that the beginning of the industrial era may have caused a small warming effect.  
						- **1808:** We can also confirm that a huge volcanic eruption led to a short cooling of the Earth for a few years until 1812.  
						- **1861:** We can also observe one again the impact of teh Dubbia eruption in Eritrea in 1861.
						- **1870:** We can observe a inflection point where temperatures start to rise more sharply. It is due to the acceleration of industraalization and the increase of greenhouse gas emissions but also because this period marked the end of the Little Ice Age. It ended mostly because of soot emissions from industrial acitivities. Source: https://www.psi.ch/en/news/media-releases/why-the-little-ice-age-ended-in-the-middle-of-the-19th-century
						
						Overall, the temperature anomaly graph clearly shows the long-term warming trend.
						""")
		else:
			st.warning("Temperature anomaly data not available")

	with tab3:
		# Recreate decadal aggregation from filtered data
		if not df_filtered.empty and 'year' in df_filtered.columns:
			df_filtered = df_filtered.copy()
			df_filtered['decade'] = (df_filtered['year'] // 10) * 10
			decade_avg_filtered = df_filtered.groupby('decade').agg(
				avg_temp=('AverageTemperature', 'mean'),
				std_temp=('AverageTemperature', 'std')
			).reset_index()

			st.plotly_chart(
				decade_comparison_chart(decade_avg_filtered),
				config={"responsive": True}
			)
			st.caption("""
						##### 💡 **Analysis (region parameter set to "All"):**

						We can see that in the 1970's the temperature drastically increased compared to previous decades due to the beginning of industrialization. In the 1870's, we can observe a second step linked with the acceleration of industrialization. From the 1870s to the 1970s, the temperature increase is more linear. BUT, we clearly see that from 1980 to 2010, the temperature increase is exponential and way more rapid than before, showing the real impact of recent human activities on climate change.
						""")
		else:
			st.warning("Decade comparison data not available. Choose a region to study.")

	st.markdown("---")

	# ========== SEASONAL PATTERNS ==========
	st.subheader("🌡️ Seasonal Temperature Patterns")

	col_left_all_time, col_right_all_time = st.columns([2, 1])

	with col_left_all_time:
		if 'monthly_pattern' in tables and not tables['monthly_pattern'].empty:
			st.plotly_chart(
				monthly_pattern_chart(tables['monthly_pattern']),
				config={"responsive": True}
			)
		else:
			st.info("Monthly pattern data not available in this dataset")

	with col_right_all_time:
		st.caption("""        
		This chart shows the average temperature for each month across all years in the dataset.
		
		##### 💡 **Analysis:**
		- Clear seasonal cycle
		- Summer/winter temperature ranges
		
		""")
		st.caption("""
			  #### But why do we have seasons? 
			  
			  We have seasons because Earth's axis is tilted relative to its orbit around the Sun. This tilt causes different parts of Earth to receive varying amounts of sunlight throughout the year, leading to seasonal changes in temperature and weather patterns.
			 
			  These variations in temperature are really important for ecosystems, agriculture, and human activities.
		""")

	seasonal_df = data_clean.copy()
	if 'All' not in selected_regions and region_col:
		seasonal_df = seasonal_df[seasonal_df[region_col].isin(selected_regions)]

	st.markdown("#### 🌡️ Seasonal Patterns: Early vs Recent Years")
	fig_season_compare = seasonal_comparison_chart(
		seasonal_df,
		early_start=1750, early_end=1800,
		recent_start=1980, recent_end=2013
	)
	st.plotly_chart(fig_season_compare, config={"responsive": True})

	st.caption("""
		##### 💡 **Analysis:**
		- The seasonal temperature range has increased in recent decades compared to the late 18th century.
		- Nowadays, summers are warmer and winters are less cold now, indicating an overall warming trend.
			
		This shift in seasonal patterns significantly impacts ecosystems, and human activities like agriculture as shown by the U.S. Environmental Protection Agency (https://www.epa.gov/climateimpacts/climate-change-impacts-agriculture-and-food-supply).
		""")


	st.markdown("---")

	# ========== REGIONAL ANALYSIS ==========
	if region_col and 'by_region' in tables and not tables['by_region'].empty:
		st.subheader("🗺️ Regional Temperature Variations")
        
		st.markdown("""
		Different regions experience climate change differently. Some areas warm faster than the global average, 
		while others show more complex patterns.
		""")
        
		# Top warming regions
		latest_year_data = tables['by_region'][tables['by_region']['year'] == tables['by_region']['year'].max()]
		earliest_year_data = tables['by_region'][tables['by_region']['year'] == tables['by_region']['year'].min()]
        
		merged = latest_year_data.merge(earliest_year_data, on='region', suffixes=('_latest', '_earliest'))
		merged['temp_change'] = merged['avg_temp_latest'] - merged['avg_temp_earliest']
		merged = merged.sort_values('temp_change', ascending=True)
        
		warming_col1, warming_col2 = st.columns([5, 4])
        
		with warming_col1:
			# Regional heatmap
			st.markdown("##### Temperature Heatmap by Region Over Time")
			fig_heatmap = regional_heatmap(tables['by_region'], top_n=15)
			if fig_heatmap:
				st.plotly_chart(fig_heatmap, config={"responsive": True})
        
		with warming_col2:
			st.markdown("##### Top 10 Warming Regions")
			top_warming = merged.head(10)[['region', 'temp_change']]
            
			# Create horizontal bar chart using Plotly Express
			fig_top = px.bar(
				top_warming,
				y='region',
				x='temp_change',
				orientation='h',
				text=top_warming['temp_change'].apply(lambda x: f"+{x:.2f}°C"),
				color_discrete_sequence=["#A33A09"]
			)
            
			fig_top.update_traces(
				textposition='inside',
				hovertemplate='<b>%{y}</b><br>Change: %{x:.2f}°C<extra></extra>'
			)
            
			fig_top.update_layout(
				height=400,
				xaxis_title="Temperature Change (°C)",
				yaxis_title="",
				template='plotly_white',
				margin=dict(l=150, r=20, t=20, b=50),
				showlegend=False
			)
            
			st.plotly_chart(fig_top, config={"responsive": True})
		
		st.caption("""
			##### **💡 Analysis:**

			**Geographic Patterns of Warming:**

			- **Continental regions warm fastest:** The top warming regions are the United States (+9.61°C), Ukraine (+9.44°C), and Canada (+9.14°C) and are all continental or high-latitude areas. This shows that land surfaces and higher latitudes experience amplified warming compared to coastal regions.

			- **Oceans moderate warming:** The United Kingdom (+2.37°C) shows significantly less warming, illustrating how maritime proximity buffers temperature increases due to water's high heat capacity.

			**Temporal Evolution:**

			- **Acceleration over time:** The heatmap's horizontal gradient clearly shows global warming. For every country, temperatures have been rising for decades.

			- **Regional variability:** Tropical regions (India, Bangladesh, Burma) appear consistently hot throughout history, while temperate regions show dramatic color transitionsfrom blue to orange, indicating their climates are changing more rapidly relative to their historical norms.

			**Climate Science Implications:**

			- **Polar amplification confirmed:** Canada, Russia, and Ukraine's high warming rates support the principle that Arctic and sub-Arctic regions warm 2-3 times faster than the global average. Source: https://gmd.copernicus.org/articles/12/1139/2019/,
			- **Land warms faster than ocean:** The contrast between continental (Ukraine) and coastal (UK) warming rates confirms this fundamental climate principle,
			- **Northern Hemisphere effect:** Top warming regions are predominantly Northern Hemisphere mid-to-high latitudes, consistent with climate models.

			**Critical Insights:**

			- **Climate change is geographically unequal.** While all regions are warming, continental and high-latitude areas face more dramatic shifts. This has profound implications for ecosystems, agriculture, and human adaptation strategies (a 9°C change fundamentally transforms a region's climate zone).

			- **Hot regions matter too.** Although tropical regions show less relative warming, they're already near critical thresholds for human habitability and agriculture. A smaller absolute change can still be catastrophic.
			""")


		st.markdown("### 🌍 Decadal Regional Temperature Evolution Map")
		fig_decade_map = decadal_choropleth_map(tables['by_region'])
		if fig_decade_map:
			st.plotly_chart(fig_decade_map, config={"responsive": True})
			st.caption("""
			  	##### 💡 **Analysis:**

			  	We can clearly see that with time, the number of countries starting to record temperature is increasing showing an interest for this precious data.
			  	
			  	Also, as explained previously, we can observe that the temperature is increasing all around the world but especially in the northern hemisphere and continental regions.
			  	- Blues are getting lighter with time
			  	- Oranges and reds are spreading more and more and tend are getting darker with time
			""")
		
	st.markdown("---")

	# ========== FUTURE PROJECTION ==========
	st.subheader("🔮 Temperature Projection to 2100")
	
	st.warning("""
		⚠️ **Important Disclaimer**: This projection is based on historical trends using polynomial regression. 
		It does NOT account for:
		- Climate policies and mitigation efforts
		- Technological changes
		- Natural climate cycles
		- Tipping points in the climate system
		
		This is a simplified statistical projection, not a climate model. Actual future temperatures will depend 
		on human actions and complex Earth system dynamics.
	""")
	
	if 'annual_avg' in tables and not tables['annual_avg'].empty:
		fig_projection = temperature_prediction_chart(tables['annual_avg'], projection_year=2100)
		if fig_projection:
			st.plotly_chart(fig_projection, config={"responsive": True})
			
			st.caption("""
				##### 💡 **Analysis:**
				
				**How I made this projection:** This forecast uses quadratic regression on temperature data from 1950-2013 to capture the accelerating warming trend. 
				Then, I extrapolated the model to 2100, with asymmetric uncertainty bounds representing different climate scenarios (current, worst and best).
				
				**Three possible futures by 2100:**
				
				- **Best case (+0.3°C from 2013)**: Aggressive global climate action starting now including for example rapid transition to renewable energies, massive reforestation, carbon capture deployment, and strict emissions controls. This scenario shows warming nearly stabilizing, representing what's achievable if we act now.
				
				- **Current trend (+6.0°C from 2013)**: We can observe the exponential increase. This assumes current policies remain unchanged and warming continues to accelerate at the pace observed since 1950.
				
				- **Worst case (+11.6°C from 2013)**: Runaway warming with climate feedback loops: diminished ocean carbon absorption, decreased ice albedo, death of the Amazon rainforest, and methane release from melting permafrost in the Arctic. If tipping points are crossed and we do nothing, this disastrous situation happens.
				
				**Real-world implications of continued warming:**
				
				- **Ecosystems at risk**: Species extinction accelerates as habitats shift faster than organisms can migrate or adapt
				- **Food security crisis**: Major agricultural regions become unsuitable for current crops; crop failures increase
				- **Rising seas**: Coastal cities face existential threats from thermal expansion and polar ice melt
				- **Extreme weather amplification**: Heatwaves, droughts, hurricanes, and floods become more frequent and severe
				- **Climate refugees**: Hundreds of millions displaced from uninhabitable regions
				- **Economic disruption**: Infrastructure damage, supply chain failures, and resource conflicts escalate
				
				**Why the widening uncertainty matters:**
				The expanding projection range reflects genuine scientific uncertainty about Earth's climate sensitivity and tipping points. Small differences in our actions today lead to dramatically different outcomes by 2100. This is why the next decade of climate policy is critical.
			""")
	
	else:
		st.warning("Projection data not available")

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