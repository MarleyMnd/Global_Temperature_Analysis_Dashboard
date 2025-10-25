import streamlit as st


def render_intro():
	st.markdown('# 🌍 Global Temperature Analysis')
	st.markdown('## Exploring 270 Years of Climate Data (1743-2013)')

	st.markdown("---")

	# Opening statement
	st.markdown("""
	### Why Temperature Data Matters
	
	Climate change is one of the most pressing challenges of our time, affecting every corner of the planet 
	and every aspect of human life. But to understand where we're going, we must first understand where we've been.
	
	This dashboard doesn't just show numbers, it tells the story of our planet's changing climate through 
	over 270 years of meticulously recorded temperature data from major cities worldwide.
	""")

	st.markdown("---")

	col1, col2, col3 = st.columns(3)
	with col1:
		st.markdown("""
		#### **Scientific Evidence**
		
		Temperature records provide the foundation for climate science. They help us:
		- Validate climate models
		- Identify warming patterns
		- Distinguish natural variation from human influence
		- Make evidence-based predictions
		""")
	with col2:
		st.markdown("""
		#### **Global Impact**
		
		Rising temperatures affect:
		- Food security and agriculture
		- Water availability
		- Extreme weather frequency
		- Sea level rise
		- Biodiversity and ecosystems
		""")

	with col3:
		st.markdown("""
		#### **Informed Action**
		
		Understanding temperature trends enables:
		- Better policy decisions
		- Targeted adaptation strategies
		- Resource allocation
		- International cooperation
		- Individual awareness
		""")

	st.markdown("---")

	# The story section
	st.markdown("""
	### The Story Behind the Numbers

	Since the mid-18th century, scientists have been recording temperature data with increasing precision. 
	These records form one of the longest continuous datasets in climate science, offering us a window into 
	how Earth's climate has evolved over nearly three centuries.

	**What makes this data powerful:**
	- **Long-term perspective**: 270+ years of data reveal patterns invisible in short-term observations
	- **Geographic width**: Major cities across continents provide a truly global picture
	- **Historical context**: We can see how temperatures have changed through the Industrial Revolution, world wars, and modern globalization
	- **Actionable insights**: Regional variations help us understand which areas are most vulnerable
	""")

	st.markdown("---")

	# What my dashboard offers
	st.markdown("""
	### What This Dashboard Reveals

	Through interactive visualizations and statistical analysis, you'll explore:
	""")

	feature_col1, feature_col2 = st.columns(2)

	with feature_col1:
		st.markdown("""
		**📈 Temporal Analysis**
		- Long-term warming trends and acceleration
		- Temperature anomalies compared to historical baselines
		- Decadal patterns showing how change has accelerated
		- Seasonal variations and their evolution over time
		""")

	with feature_col2:
		st.markdown("""
		**🌍 Spatial Analysis**
		- Regional variations in temperature change
		- Temperature patterns across the globe
		""")

	st.info("""
	**A Note on Perspective**
	
	While this dashboard focuses on temperature data (a key climate indicator) it's important to remember 
	that climate change involves complex interconnected systems. Temperature is just one piece of the puzzle, 
	but it's a crucial one that helps us understand the broader story of our changing planet.
	""")

	st.markdown("---")

	# Call to action
	st.markdown("""
	### How to Use This Dashboard

	**Navigate** using the dropdown menu in the sidebar to explore different sections:
	- **KPIs & Data Overview**: Understand the dataset quality enhancing process and key metrics
	- **Visualizations**: Dive deep into interactive charts, regional comparisons and a projection
	- **Conclusions**: Discover key insights and climate implications

	**My suggestion**: Start with the KPIs & Data Overview to understand the data, then explore the 
	Visualizations section with different time ranges and regions to discover patterns that interest you.
	""")

	st.markdown("---")

	# ========== FOOTER ==========
	st.markdown(
		"""
	
	<div style='text-align: center; color: #666; padding: 2rem;'>
		<p><strong>Dashboard Created by:</strong> Marley MENARD | marley.menard@efrei.fr</p>
		<p>#EFREIDataStories2025 | Built with Streamlit</p>
		<p><em>Data Source: Kaggle - Global Temperature Records (1743-2013)</em></p>
	</div>
	""",
		unsafe_allow_html=True,
	)