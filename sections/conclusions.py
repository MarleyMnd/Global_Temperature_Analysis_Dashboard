import streamlit as st


def render_conclusions():
	st.title("💡 Key Insights & Climate Implications")

	st.caption("All studies I used to analyze vizualizations and phenomenons are referenced in the 'To Go Further' section at the end.")

	st.markdown("---")

	# ========== MAIN FINDINGS ==========
	st.header("🎯 What the Data Tells Us")

	st.markdown("""
	After analyzing 270 years of temperature records from major cities worldwide, several clear patterns emerge:
	""")

	finding_col1, finding_col2 = st.columns(2)

	with finding_col1:
		st.markdown("""
		### Historical Context (1743-1900)
		
		**Early Industrial Era (1796-1870s)**
		- The beginning of industrial air pollution around 1796 may have caused initial warming effects even though we saw that the data could have been exaggerated,
		- Volcanic eruptions (1808, 1861) caused temporary global cooling, demonstrating natural climate variability,
		- Around 1870, we observe a clear inflection point where temperatures begin rising more sharply: this period marks both the acceleration of industrialization AND the end of the Little Ice Age.
		
		**The Role of Early Temperature Records**
		- Early measurements (pre-1850) have larger uncertainties due to limited measurement stations and methods,
		- Scientists reconstructed these temperatures using tree rings, ice cores, and soil layers,
		- Despite uncertainties, the overall warming trend is unmistakable.
		""")

	with finding_col2:
		st.markdown("""
		### Modern Warming (1900-2013)
		
		**Accelerating Change**
		- From the 1870s to 1970s, the temperature increased relatively linearly,
		- After 1980, warming became exponential: much faster than any previous period,
		- Every decade since 1980 has been warmer than the previous one,
		- The 2000s and 2010s show the most dramatic increases in recorded history.
		
		**The Recent Acceleration**
		- Post-1980 warming clearly shows the impact of modern human activities,
		- Greenhouse gas emissions, deforestation, and industrial expansion intensified,
		- The temperature anomaly graphs confirm this isn't natural variation: it's a fundamental shift.
		""")

	st.markdown("---")

	# ========== GEOGRAPHIC PATTERNS ==========
	st.header("🌍 Geographic Inequality of Climate Change")

	st.markdown("""
	Climate change does not affect all regions equally. My analysis reveals striking geographic patterns:
	""")

	geo_col1, geo_col2, geo_col3 = st.columns(3)

	with geo_col1:
		st.markdown("""
		**High-Latitude Amplification**
		
		Arctic and sub-Arctic regions warm 2-3 times faster than the global average:
		- Canada: +9.14°C,
		- Ukraine: +9.44°C,
		- United States: +9.61°C.
		
		This "polar amplification" is driven by ice-albedo feedback loops.
		""")

	with geo_col2:
		st.markdown("""
		**Continental vs. Coastal**
		
		Land surfaces warm much faster than oceans:
		- Continental regions show dramatic temperature shifts,
		- Coastal areas (like UK: +2.37°C) experience moderated warming,
		- Water's high heat capacity acts as a thermal buffer.
		
		This explains why inland cities face more extreme temperature changes.
		""")

	with geo_col3:
		st.markdown("""
		**Tropical Concerns**
		
		While tropical regions show smaller absolute warming:
		- They're already near critical temperature thresholds,
		- Small changes have outsized impacts on agriculture and habitability,
		- Ecosystems adapted to stable conditions are highly vulnerable.
		
		A 2°C increase in the tropics can be as devastating as 5°C elsewhere (for example: corals).
		""")

	st.markdown("---")

	# ========== SEASONAL PATTERNS ==========
	st.header("🌡️ Seasonal Shifts and Their Consequences")

	st.markdown("""
	Comparing early records (1750-1800) with recent decades (1980-2013) reveals fundamental changes in seasonal patterns:
	
	- **Summers are getting hotter**: Peak temperatures in July-August have increased,
	- **Winters are getting milder**: January-February temperatures show less severe cold.
	
	**Why this matters:**
	- Ecosystems depend on predictable seasonal cycles for migration, breeding, and hibernation,
	- Agriculture relies on specific temperature windows for planting and harvesting,
	- Extended growing seasons sound positive but often bring drought stress and pest invasions,
	- Winter warming reduces snowpack, threatening water supplies for millions.
	
	The U.S. Environmental Protection Agency documents how these shifts are already disrupting food production worldwide.
	""")

	st.markdown("---")

	# ========== FUTURE PROJECTIONS ==========
	st.header("🔮 Three Possible Futures by 2100")

	st.markdown("""
	Using quadratic regression on 1950-2013 data (capturing accelerating trends), I projected three scenarios with asymmetric uncertainty bounds:
	""")

	scenario_col1, scenario_col2, scenario_col3 = st.columns(3)

	with scenario_col1:
		st.success("""
		**Best Case: +0.3°C from 2013 to 2100**
		
		Requires immediate, aggressive action:
		- Rapid transition to renewable energies,
		- Massive global reforestation,
		- Carbon capture deployment at scale,
		- Strict international emissions controls.
		
		This scenario proves catastrophe is NOT inevitable if we act decisively now.
		""")

	with scenario_col2:
		st.warning("""
		**Current Trend: +6.0°C from 2013 to 2100**
		
		Assumes we don't change anything in our practices:
		- Present policies continue unchanged,
		- Warming accelerates at observed rates,
		- No major climate interventions,
		- Gradual renewable adoption only.
		
		This represents our trajectory if we maintain our current engagement for the cause without particular effort.
		""")

	with scenario_col3:
		st.error("""
		**Worst Case: +11.6°C from 2013 to 2100**
		
		Runaway warming with feedback loops:
		- Arctic permafrost releases methane,
		- Reduced ice albedo (less reflection -> more absorption),
		- Amazon rainforest dies,
		- Ocean carbon absorption weakens.
		
		Crossing tipping points makes warming self-reinforcing and unstoppable.
		""")

	st.markdown("---")

	# ========== REAL-WORLD IMPACTS ==========
	st.header("⚠️ What These Temperature Changes Actually Mean")

	impact_col1, impact_col2 = st.columns(2)

	with impact_col1:
		st.markdown("""
		**Immediate Human Impacts**
		
		- **Food Security Crisis**: Major agricultural regions become unsuitable for current crops, global food supply chains collapse, crop failures become routine,
		- **Mass Displacement**: Hundreds of millions become climate refugees as coastal cities flood and entire regions become uninhabitable,
		- **Water Scarcity**: Glacier-fed rivers dry up, droughts intensify, groundwater depletes faster than it replenishes,
		- **Health Emergencies**: Heat-related deaths surge, disease vectors (mosquitoes, ticks) expand to new regions, air quality deteriorates.
		""")

	with impact_col2:
		st.markdown("""
		**Ecological and Economic Collapse**
		
		- **Mass Extinction**: Species cannot migrate or adapt fast enough, entire ecosystems collapse, biodiversity loss accelerates exponentially,
		- **Extreme Weather**: Hurricanes, wildfires, floods, and droughts intensify in frequency and severity, infrastructures cannot withstand the weather conditions anymore,
		- **Economic Disruption**: the insurance systems fail because there are more and more disasters, supply chains break down, resource conflicts escalate, trillions in infrastructure damage,
		- **Sea Level Rise**: Coastal megacities (New York, Shanghai, Mumbai and many more) face existential threats from thermal expansion and polar ice melt.
		""")

	st.markdown("---")

	# ========== THE UNCERTAINTY ==========
	st.header("📊 Why the Projection Range Widens Over Time")

	st.markdown("""
	The expanding uncertainty in our 2100 projections reflects genuine scientific challenges:
	
	**Climate System Complexity**
	- Earth's climate involves countless interacting variables: oceans, ice sheets, forests, atmospheric chemistry, solar radiation,
	- Small changes in one area can trigger cascading effects elsewhere,
	- We don't fully understand all feedback mechanisms and tipping points.
	
	**Human Decision Uncertainty**
	- Will governments implement aggressive climate policies or keep up their momentum?
	- How quickly will renewable energy technologies advance and scale?
	- Can international cooperation overcome political and economic barriers?
	
	**Tipping Point Risks**
	- Some climate changes are reversible, others are not,
	- Once certain thresholds are crossed (permafrost meltings, ice sheet collapse), warming becomes self-reinforcing,
	- We don't know exactly where these tipping points lie until it's too late.
	
	This is why the next decade is critical. Small differences in our actions today lead to dramatically different outcomes by 2100.
	Every tenth of a degree matters. Every policy decision matters. Every year we delay makes the challenge harder.
	""")

	st.markdown("---")

	# ========== KEY TAKEAWAYS ==========
	st.header("✅ Essential Takeaways")

	st.markdown("""
	1. **The warming is real, accelerating, and primarily human-caused**  
		Post-1980 temperature increases cannot be explained by natural variability alone.
	
	2. **Geographic inequality means some regions face existential threats**  
		Arctic communities, small island nations, and tropical agricultural zones are on the front lines.
	
	3. **Seasonal disruption is already affecting ecosystems and agriculture**  
		The predictable climate patterns that civilization depends on are fundamentally changing.
	
	4. **The future is not predetermined - we still have agency**  
		The difference between +0.3°C and +11.6°C by 2100 depends entirely on choices we make in the next decade.
	
	5. **Every fraction of a degree matters**  
		The difference between 1.5°C and 2°C of warming means millions more climate refugees, countless extinct species, and trillions in economic damage.
	""")

	st.markdown("---")

	# ========== THE CHOICE ==========
	st.header("🌱 The Choice is Ours")

	st.markdown("""
	This dashboard does not predict what WILL happen. It shows what COULD happen depending on humanity's choices.
	
	The best-case scenario proves that catastrophe is not inevitable. Aggressive climate action, technological innovation, 
	and global cooperation can still bend the curve toward a livable future.
	
	**For Everyone:** Understanding these temperature trends helps us make informed decisions about climate action. 
	Individual choices matter: what we buy, how we travel, how we vote, and how we hold corporations and governments accountable.
	
	#### The challenge is immense, but NOT impossible. The window for action is closing, but it hasn't closed yet.
	""")

	st.markdown("---")

	# ========== TO GO FURTHER ==========
	st.header("📚 To Go Further")

	to_go_further_col1, to_go_further_col2 = st.columns(2)

	with to_go_further_col1:
		st.markdown("""
		**Explore this dashboard:**
		- Adjust the year range slider to focus on specific time periods,
		- Change the baseline period (in the Temperature Anomalies tab) to see how reference periods affect interpretation,
		- Select specific regions to compare geographic warming patterns.
				
		**Studies I used to build my analysis:**
		- [The 1861 Severe Winter](https://www.historylink.org/file/164) - Volcanic eruptions and global cooling,
		- [Why the Little Ice Age Ended](https://www.psi.ch/en/news/media-releases/why-the-little-ice-age-ended-in-the-middle-of-the-19th-century) - Industrial soot's role in climate change,
		- [Polar Amplification Research](https://gmd.copernicus.org/articles/12/1139/2019/) - Why Arctic regions warm faster,
		- [EPA Climate Impacts on Agriculture](https://www.epa.gov/climateimpacts/climate-change-impacts-agriculture-and-food-supply) - Food security implications.
		
		**More scientific eesources:**
		- [IPCC Climate Reports](https://www.ipcc.ch/) - The definitive source for climate science consensus
		- [NASA Climate Data](https://climate.nasa.gov/) - Real-time climate monitoring and visualization tools
		- [NOAA Climate Monitoring](https://www.ncei.noaa.gov/) - Historical climate data and analysis
		
		**Take action:**
		- Support renewable energy initiatives,
		- Contact your representatives about climate policy,
		- Reduce your personal carbon footprint where possible,
		- Read, learn and share studies to build climate awareness,
		- Prioritize leaders who put climate action in the foreground.
		""")
	
	with to_go_further_col2:
		st.info("""
		**About This Analysis**
		
		**Methodology:**
		- Statistical aggregations,
		- Anomaly calculations vs. 1800-1900 baseline,
		- Trend analysis using regression models,
		- Regional comparisons across 270 years.
		
		**Limitations:**
		- Early records (pre-1850) have higher uncertainty,
		- Urban heat island effects may influence some measurements,
		- Projections are statistical models, not climate simulations,
		- We make no causation claims - this is descriptive analysis.
		
		**Transparency:**
		All data cleaning steps are documented in the code. You can adjust filters, change baselines, and explore different regions.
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
