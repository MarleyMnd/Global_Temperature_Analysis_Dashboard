import plotly.graph_objects as go
import plotly.express as px
import numpy as np

COLORS = {
    'primary': '#FF4B4B',
    'secondary': '#0068C9',
    'warning': '#FFA500',
    'success': '#00C853',
    'cool': '#83C9FF',
    'warm': '#FF6B6B',         
    'neutral': '#808080'
}

def temperature_timeseries(df, title="No title was provided as argument"):
    if df is None or df.empty:
        return None
    
    if 'year' not in df.columns or 'avg_temp' not in df.columns:
        return None
    
    fig = go.Figure()
    
    # Main temperature line
    fig.add_trace(go.Scatter(
        x=df['year'],
        y=df['avg_temp'],
        mode='lines+markers',
        name='Average Temperature',
        line=dict(color=COLORS['primary'], width=2),
        marker=dict(size=4),
        hovertemplate='<b>Year:</b> %{x}<br><b>Temperature:</b> %{y:.2f}°C<extra></extra>'
    ))
    
    # Add uncertainty band if std available
    if 'std_temp' in df.columns and df['std_temp'].notna().any():
        upper_bound = df['avg_temp'] + df['std_temp']
        lower_bound = df['avg_temp'] - df['std_temp']
        
        fig.add_trace(go.Scatter(
            x=df['year'],
            y=upper_bound,
            mode='lines',
            line=dict(width=0),
            showlegend=False,
            hoverinfo='skip',
            name='Upper Bound'
        ))
        fig.add_trace(go.Scatter(
            x=df['year'],
            y=lower_bound,
            mode='lines',
            line=dict(width=0),
            fillcolor='rgba(255, 75, 75, 0.2)',
            fill='tonexty',
            name='±1 Std Dev',
            hoverinfo='skip'
        ))
    
    # Add trend line (linear regression)
    if len(df) > 1:
        z = np.polyfit(df['year'], df['avg_temp'], 1)
        p = np.poly1d(z)
        
        fig.add_trace(go.Scatter(
            x=df['year'],
            y=p(df['year']),
            mode='lines',
            name='Trend Line',
            line=dict(color='rgba(0, 0, 0, 0.5)', width=2, dash='dash'),
            hovertemplate='<b>Trend:</b> %{y:.2f}°C<extra></extra>'
        ))
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=20)),
        xaxis_title="Year",
        yaxis_title="Temperature (°C)",
        hovermode='x unified',
        template='plotly_white',
        height=450,
        margin=dict(l=50, r=50, t=80, b=50),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig

def temperature_anomaly_chart(df, baseline_period="1800-1900"):
    if df is None or df.empty:
        return None
    
    if 'temp_anomaly' not in df.columns or 'year' not in df.columns:
        return None
    
    # Remove any NaN values
    df_clean = df.dropna(subset=['temp_anomaly', 'year'])
    
    if df_clean.empty:
        return None
    
    # Color based on positive/negative anomaly
    colors = [COLORS['warm'] if x >= 0 else COLORS['cool'] for x in df_clean['temp_anomaly']]
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=df_clean['year'],
        y=df_clean['temp_anomaly'],
        marker_color=colors,
        name='Temperature Anomaly',
        hovertemplate='<b>Year:</b> %{x}<br><b>Anomaly:</b> %{y:.3f}°C<extra></extra>'
    ))
    
    # Add reference line at zero
    fig.add_hline(
        y=0, 
        line_dash="dash", 
        line_color="gray",
        line_width=2,
        annotation_text=f"Baseline ({baseline_period})",
        annotation_position="right"
    )
    
    fig.update_layout(
        title=dict(text=f"Temperature Anomaly Relative to {baseline_period} Baseline", font=dict(size=20)),
        xaxis_title="Year",
        yaxis_title="Temperature Anomaly (°C)",
        template='plotly_white',
        height=450,
        showlegend=False,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig

def decade_comparison_chart(df):
    if df is None or df.empty:
        return None
   
    if 'decade' not in df.columns or 'avg_temp' not in df.columns:
        return None
   
    # Remove NaN values
    df_clean = df.dropna(subset=['decade', 'avg_temp'])
   
    if df_clean.empty:
        return None
   
    # Sort by decade
    df_clean = df_clean.sort_values('decade')
   
    # Calculate color intensity based on temperature (hotter = more red)
    temp_min = df_clean['avg_temp'].min()
    temp_max = df_clean['avg_temp'].max()
    temp_range = temp_max - temp_min
   
    if temp_range == 0:
        colors = [COLORS['primary']] * len(df_clean)
    else:
        colors = []
        for t in df_clean['avg_temp']:
            # Normalize between 0 and 1
            intensity = (t - temp_min) / temp_range
            # Create gradient from cool (blue-ish) to warm (red)
            r = 255
            g = int(75 + (180 * (1 - intensity)))  # Less green = warmer
            b = int(75 + (180 * (1 - intensity)))  # Less blue = warmer
            colors.append(f'rgba({r}, {g}, {b}, 0.8)')
   
    fig = go.Figure()
   
    fig.add_trace(go.Bar(
        x=[f"{int(d)}s" for d in df_clean['decade']],
        y=df_clean['avg_temp'],
        marker_color=colors,
        text=[f"{t:.2f}°C" for t in df_clean['avg_temp']],
        textposition='outside',
        hovertemplate='<b>Decade:</b> %{x}<br><b>Avg Temp:</b> %{y:.2f}°C<extra></extra>'
    ))
   
    # Calculate y-axis range
    y_min = temp_min - 2
    y_max = temp_max + 1
    
    fig.update_layout(
        title="Average Temperature by Decade",
        xaxis_title="Decade",
        yaxis_title="Average Temperature (°C)",
        yaxis=dict(
            range=[y_min, y_max],
            fixedrange=False
        ),
        template='plotly_white',
        height=450,
        showlegend=False,
        margin=dict(l=50, r=50, t=80, b=50)
    )
   
    return fig

def monthly_pattern_chart(df):
    if df is None or df.empty:
        return None
    
    if 'month' not in df.columns or 'avg_temp' not in df.columns:
        return None
    
    # Remove NaN values
    df_clean = df.dropna(subset=['month', 'avg_temp'])
    
    if df_clean.empty:
        return None
    
    # Sort by month
    df_clean = df_clean.sort_values('month')
    
    # Month names for display
    month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    # Create x-axis labels
    x_labels = []
    for m in df_clean['month']:
        month_idx = int(m) - 1
        if 0 <= month_idx < 12:
            x_labels.append(month_names[month_idx])
        else:
            x_labels.append(str(int(m)))
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=x_labels,
        y=df_clean['avg_temp'],
        mode='lines+markers',
        line=dict(color=COLORS['secondary'], width=3),
        marker=dict(size=10, color=COLORS['secondary']),
        fill='tozeroy',
        fillcolor='rgba(0, 104, 201, 0.1)',
        hovertemplate='<b>Month:</b> %{x}<br><b>Avg Temp:</b> %{y:.2f}°C<extra></extra>'
    ))
    
    fig.update_layout(
        title="Average Temperature by Month (All Years Combined)",
        xaxis_title="Month",
        yaxis_title="Temperature (°C)",
        template='plotly_white',
        height=400,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig

def regional_heatmap(df, top_n=20):
    if df is None or df.empty:
        return None
    
    if 'region' not in df.columns or 'year' not in df.columns or 'avg_temp' not in df.columns:
        return None
    
    # Remove NaN values
    df_clean = df.dropna(subset=['region', 'year', 'avg_temp'])
    
    if df_clean.empty:
        return None
    
    # Get top N regions by data availability (most records)
    region_counts = df_clean.groupby('region').size()
    top_regions = region_counts.nlargest(top_n).index
    df_filtered = df_clean[df_clean['region'].isin(top_regions)]
    
    if len(df_filtered) == 0:
        return None
    
    # Pivot for heatmap (regions as rows, years as columns)
    pivot_df = df_filtered.pivot_table(
        index='region', 
        columns='year', 
        values='avg_temp',
        aggfunc='mean'
    )
    
    # Sample years if too many columns (for better performance and readability)
    if len(pivot_df.columns) > 100:
        step = max(1, len(pivot_df.columns) // 100)
        year_sample = sorted(pivot_df.columns)[::step]
        pivot_df = pivot_df[year_sample]
    
    # Create heatmap
    fig = go.Figure(data=go.Heatmap(
        z=pivot_df.values,
        x=pivot_df.columns,
        y=pivot_df.index,
        colorscale='RdYlBu_r',  # Red for hot, Blue for cold
        hovertemplate='<b>Region:</b> %{y}<br><b>Year:</b> %{x}<br><b>Temp:</b> %{z:.2f}°C<extra></extra>',
        colorbar=dict(title="Temperature (°C)")
    ))
    
    fig.update_layout(
        title=f"Temperature Variation Across Top {top_n} Regions Over Time",
        xaxis_title="Year",
        yaxis_title="Region",
        height=max(400, top_n * 25),
        template='plotly_white',
        margin=dict(l=200, r=50, t=80, b=50)
    )
    
    return fig

def create_gauge_chart(value, title, min_val, max_val, threshold):
    color = COLORS['success'] if value < threshold else COLORS['warning']
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text': title, 'font': {'size': 20}},
        number={'suffix': "°C", 'font': {'size': 40}},
        gauge={
            'axis': {'range': [min_val, max_val], 'tickwidth': 1},
            'bar': {'color': color, 'thickness': 0.75},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': threshold
            }
        }
    ))
    
    fig.update_layout(
        height=300, 
        margin=dict(l=20, r=20, t=50, b=20),
        paper_bgcolor="white"
    )
    
    return fig


def decadal_choropleth_map(df, region_col='region', year_col='year', temp_col='avg_temp'):
    if df is None or df.empty:
        return None

    # Create 'decade' column if not present
    if 'decade' not in df.columns:
        df['decade'] = (df[year_col] // 10) * 10

    # Aggregate by region and decade
    df_decade = df.groupby([region_col, 'decade'])[temp_col].mean().reset_index()
    # Only keep ascending, non-repeating decades
    df_decade = df_decade.sort_values('decade')
    unique_decades = sorted(df_decade['decade'].unique())
    df_decade = df_decade[df_decade['decade'].isin(unique_decades)]

    fig = px.choropleth(
        df_decade,
        locations=region_col,
        locationmode="country names",
        color=temp_col,
        hover_name=region_col,
        animation_frame="decade",
        color_continuous_scale="RdYlBu_r",
        range_color=(df_decade[temp_col].min(), df_decade[temp_col].max()),
        labels={temp_col: 'Avg Temp (°C)'},
        title="Average Temperature by Country (Decadal Evolution)"
    )
    fig.update_layout(margin={"r":0,"t":40,"l":0,"b":0})
    return fig


def seasonal_comparison_chart(df, early_start, early_end, recent_start, recent_end, temp_col='AverageTemperature'):
    month_names = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']

    # Filter for early and recent periods
    early_period = df[(df['year'] >= early_start) & (df['year'] <= early_end)]
    recent_period = df[(df['year'] >= recent_start) & (df['year'] <= recent_end)]

    # Aggregate monthly averages for each period
    early_monthly = early_period.groupby('month')[temp_col].mean().reset_index()
    recent_monthly = recent_period.groupby('month')[temp_col].mean().reset_index()

    early_monthly['month_name'] = early_monthly['month'].apply(lambda m: month_names[int(m)-1] if 1 <= int(m) <= 12 else str(m))
    recent_monthly['month_name'] = recent_monthly['month'].apply(lambda m: month_names[int(m)-1] if 1 <= int(m) <= 12 else str(m))

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=early_monthly['month'],
        y=early_monthly[temp_col],
        mode='lines+markers',
        name=f'{early_start}-{early_end}',
        line=dict(color='#0068C9', width=3),
        marker=dict(size=6),
        fill='tozeroy',
        fillcolor='rgba(0, 104, 201, 0.1)',
        customdata=early_monthly['month_name'],
        hovertemplate='<b>%{customdata}</b><br>Average temp: %{y:.2f}°C<extra></extra>'
    ))
    fig.add_trace(go.Scatter(
        x=recent_monthly['month'],
        y=recent_monthly[temp_col],
        mode='lines+markers',
        name=f'{recent_start}-{recent_end}',
        line=dict(color='#FF4B4B', width=3),
        marker=dict(size=6),
        fill='tozeroy',
        fillcolor='rgba(255, 75, 75, 0.1)',
        customdata=early_monthly['month_name'],
        hovertemplate='<b>%{customdata}</b><br>Average temp: %{y:.2f}°C<extra></extra>'
    ))

    fig.update_layout(
        xaxis=dict(title='Month', tickmode='array', tickvals=list(range(1,13))),
        yaxis_title='Average Temperature (°C)',
        title=f'Seasonal Temperature Patterns: Early ({early_start}-{early_end}) vs Recent ({recent_start}-{recent_end})',
        template='plotly_white',
        legend=dict(title='Period')
    )

    return fig


def temperature_prediction_chart(df, projection_year=2100):
    if df is None or df.empty:
        return None
    
    if 'year' not in df.columns or 'avg_temp' not in df.columns:
        return None
    
    # Remove NaN values
    df_clean = df.dropna(subset=['year', 'avg_temp'])
    
    if df_clean.empty or len(df_clean) < 10:
        return None
    
    # Use data from 1950 onwards to capture accelerating trend
    df_recent = df_clean[df_clean['year'] >= 1950].copy()
    
    if len(df_recent) < 10:
        df_recent = df_clean[df_clean['year'] >= 1900].copy()
    
    # Fit exponential model: T = a * exp(b * year) + c
    # We'll use a quadratic polynomial which gives acceleration
    years_recent = df_recent['year'].values
    temps_recent = df_recent['avg_temp'].values
    
    # Quadratic fit (degree 2) but constrained to keep increasing
    z = np.polyfit(years_recent, temps_recent, 2)
    p = np.poly1d(z)
    
    # If the quadratic coefficient is negative (would curve down), use exponential instead
    if z[0] < 0:
        # Fit exponential: shift years to avoid overflow
        year_shift = years_recent.min()
        years_shifted = years_recent - year_shift
        
        # Log transform for exponential fit
        # Use linear fit on log scale
        z_exp = np.polyfit(years_shifted, np.log(temps_recent - temps_recent.min() + 1), 1)
        
        def exponential_model(year):
            return (np.exp(z_exp[0] * (year - year_shift) + z_exp[1]) - 1 + temps_recent.min())
        
        prediction_func = exponential_model
    else:
        # Use quadratic if it's increasing
        prediction_func = p
    
    # Get all historical data for display
    df_all = df_clean[df_clean['year'] >= 1850].copy()
    years_all = df_all['year'].values
    temps_all = df_all['avg_temp'].values
    
    # Create projection years
    max_historical_year = int(df_clean['year'].max())
    projection_years = np.arange(max_historical_year + 1, projection_year + 1)
    
    # Calculate predictions
    future_predictions = np.array([prediction_func(y) for y in projection_years])
    
    # Calculate trend line for recent period
    trend_years = np.arange(years_recent.min(), max_historical_year + 1)
    trend_predictions = np.array([prediction_func(y) for y in trend_years])
    
    # Calculate asymmetric uncertainty bounds
    recent_fitted = np.array([prediction_func(y) for y in years_recent])
    residuals = temps_recent - recent_fitted
    std_residual = np.std(residuals)
    
    # Years ahead from last data point
    years_ahead = (projection_years - max_historical_year)
    
    # LOWER BOUND: Best case scenario (aggressive climate action)
    # Assumes warming slows down significantly - nearly constant or slight increase
    # Start from current prediction, grow very slowly
    lower_uncertainty = std_residual * (1 + np.power(years_ahead / 100, 0.3))
    # Add a component that keeps it relatively flat (optimistic scenario)
    lower_bound = future_predictions - lower_uncertainty * 0.5
    # Make it tend toward constant warming (cap the increase)
    lower_bound = np.minimum(lower_bound, future_predictions[0] + (years_ahead / 87) * 0.5)
    
    # UPPER BOUND: Worst case scenario (runaway warming, tipping points)
    # Assumes accelerating warming due to feedback loops
    # Grows much faster - exponential-like
    upper_uncertainty = std_residual * (1 + np.power(years_ahead / 25, 1.2))
    # Add accelerating component for worst-case feedback loops
    upper_bound = future_predictions + upper_uncertainty * 2.5 + (years_ahead / 40) ** 1.5
    
    fig = go.Figure()
    
    # Historical data (all available)
    fig.add_trace(go.Scatter(
        x=years_all,
        y=temps_all,
        mode='lines',
        name='Historical Data',
        line=dict(color=COLORS['primary'], width=2),
        hovertemplate='<b>Year:</b> %{x}<br><b>Temperature:</b> %{y:.2f}°C<extra></extra>'
    ))
    
    # Show trend line on recent data
    fig.add_trace(go.Scatter(
        x=trend_years,
        y=trend_predictions,
        mode='lines',
        name='Accelerating Trend (1950-2013)',
        line=dict(color='rgba(255, 165, 0, 0.6)', width=2, dash='dot'),
        hovertemplate='<b>Year:</b> %{x}<br><b>Trend:</b> %{y:.2f}°C<extra></extra>'
    ))
    
    # Future projection (middle scenario) - with best/worst in hover
    fig.add_trace(go.Scatter(
        x=projection_years,
        y=future_predictions,
        mode='lines',
        name='Projected Temperature',
        line=dict(color=COLORS['warning'], width=3, dash='dash'),
        customdata=np.column_stack((lower_bound, upper_bound)),
        hovertemplate='<b>Year:</b> %{x}<br>' +
                      '<b>Worst case (runaway warming):</b> %{customdata[1]:.2f}°C<extra></extra><br>' +
                      '<b>Current trend:</b> %{y:.2f}°C<br>' +
                      '<b>Best case (strong climate action):</b> %{customdata[0]:.2f}°C'
    ))
    
    # Uncertainty band - upper bound (invisible, just for fill)
    fig.add_trace(go.Scatter(
        x=projection_years,
        y=upper_bound,
        mode='lines',
        line=dict(width=0),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Uncertainty band - lower bound (invisible, creates the filled area)
    fig.add_trace(go.Scatter(
        x=projection_years,
        y=lower_bound,
        mode='lines',
        line=dict(width=0),
        fillcolor='rgba(255, 165, 0, 0.25)',
        fill='tonexty',
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Add vertical line at present
    fig.add_vline(
        x=max_historical_year,
        line_dash="dot",
        line_color="gray",
        line_width=2,
        annotation_text=f"Last Data: {max_historical_year}",
        annotation_position="top"
    )
    
    # Calculate temperature ranges for 2100
    current_temp = temps_all[-1]
    projected_2100 = prediction_func(2100)
    lower_2100 = lower_bound[-1]
    upper_2100 = upper_bound[-1]
    
    increase_2100_mid = projected_2100 - current_temp
    increase_2100_best = lower_2100 - current_temp
    increase_2100_worst = upper_2100 - current_temp
    
    # Calculate acceleration: compare warming in last 30 years vs next 30 years
    temp_1980 = prediction_func(1980) if 1980 >= years_recent.min() else None
    
    if temp_1980:
        subtitle = f"By 2100: Best case +{increase_2100_best:.1f}°C | Current trend +{increase_2100_mid:.1f}°C | Worst case +{increase_2100_worst:.1f}°C (from 2013)"
    else:
        subtitle = f"By 2100: +{increase_2100_best:.1f}°C (best) to +{increase_2100_worst:.1f}°C (worst) from 2013"
    
    fig.update_layout(
        title=dict(
            text=f"Global average temperature projection to {projection_year} (accelerating model)<br><sub>{subtitle}</sub>",
            font=dict(size=20)
        ),
        xaxis_title="Year",
        yaxis_title="Temperature (°C)",
        hovermode='x',
        template='plotly_white',
        height=500,
        margin=dict(l=50, r=50, t=100, b=50),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig