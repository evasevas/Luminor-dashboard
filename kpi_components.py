"""
KPI Components for Business Intelligence Dashboard
Reusable chart and card components with Altair
"""
import pandas as pd
import altair as alt
from typing import Optional


def combined_bar_line(
    df_metric: pd.DataFrame,      # DataFrame with 'period' and 'value' columns
    value_col: str,               # label for tooltips (e.g., "Deposits from Customers")
    unit_value: str = "€bn",      # unit for bars axis
    growth_basis: str = "QoQ",    # "MoM" or "QoQ"
    target_value: Optional[float] = None,
):
    """
    Render Altair chart with:
      - Bars (left y-axis): net values (value)
      - Line (right y-axis): % growth vs previous period (MoM or QoQ)
      - Optional dashed rule at target_value on bars axis
      - Tooltips: Month, value, growth_pct
    
    Args:
        df_metric: DataFrame with columns ['period', 'value']
        value_col: Metric name for tooltips
        unit_value: Unit for the value axis (€bn, €m, %)
        growth_basis: "MoM" or "QoQ" for growth calculation
        target_value: Optional target line on value axis
    
    Returns:
        alt.Chart: Layered Altair chart with bars and line
    """
    # Make a copy and ensure we have the right columns
    df = df_metric.copy()
    
    if df.empty or 'value' not in df.columns:
        # Return empty chart if no data
        return alt.Chart(pd.DataFrame()).mark_bar().encode().properties(height=180)
    
    # Sort by period
    df = df.sort_values('period').reset_index(drop=True)
    
    # Compute growth based on basis
    if growth_basis == "MoM":
        df['growth_pct'] = (df['value'] / df['value'].shift(1) - 1) * 100
    else:  # QoQ
        df['growth_pct'] = (df['value'] / df['value'].shift(3) - 1) * 100
    
    # Determine y-axis domain for bars
    value_min = df['value'].min()
    value_max = df['value'].max()
    
    if target_value:
        value_min = min(value_min, target_value * 0.95)
        value_max = max(value_max, target_value * 1.05)
    
    # Add some padding
    value_range = value_max - value_min
    value_min = max(0, value_min - value_range * 0.1)
    value_max = value_max + value_range * 0.1
    
    # Bars chart (left y-axis)
    bars = alt.Chart(df).mark_bar(
        color='#5C2D91',
        opacity=0.7,
        width={'band': 0.6}
    ).encode(
        x=alt.X('period:T', 
                axis=alt.Axis(
                    title=None, 
                    format='%b %y', 
                    labelAngle=-45, 
                    labelFontSize=9,
                    labelPadding=5
                ),
                title=None),
        y=alt.Y('value:Q', 
                axis=alt.Axis(
                    title=f'{unit_value}',
                    titleColor='#5C2D91', 
                    labelColor='#5C2D91',
                    titleFontSize=10,
                    labelFontSize=9,
                    titlePadding=5
                ),
                scale=alt.Scale(domain=[value_min, value_max]),
                title=f'{unit_value}'),
        tooltip=[
            alt.Tooltip('period:T', title='Period', format='%Y-%m'),
            alt.Tooltip('value:Q', title=value_col, format='.2f'),
            alt.Tooltip('growth_pct:Q', title=f'{growth_basis} Growth (%)', format='.1f')
        ]
    )
    
    # Target line (if provided)
    target_layer = None
    if target_value:
        target_df = pd.DataFrame({'target': [target_value]})
        target_layer = alt.Chart(target_df).mark_rule(
            strokeDash=[5, 5],
            color='#007A4D',
            strokeWidth=2
        ).encode(
            y=alt.Y('target:Q', 
                    scale=alt.Scale(domain=[value_min, value_max]))
        )
    
    # Line chart (right y-axis) - growth %
    # Filter out NaN values for the line
    df_growth = df[df['growth_pct'].notna()].copy()
    
    if not df_growth.empty:
        # Determine growth axis domain
        growth_min = df_growth['growth_pct'].min()
        growth_max = df_growth['growth_pct'].max()
        growth_range = growth_max - growth_min if growth_max != growth_min else 10
        growth_min = growth_min - abs(growth_range) * 0.2
        growth_max = growth_max + abs(growth_range) * 0.2
        
        line = alt.Chart(df_growth).mark_line(
            color='#FF6B9D',
            strokeWidth=2.5,
            point=alt.OverlayMarkDef(
                filled=True,
                fill='#FF6B9D',
                size=60,
                stroke='white',
                strokeWidth=1.5
            )
        ).encode(
            x=alt.X('period:T', title=None),
            y=alt.Y('growth_pct:Q',
                    axis=alt.Axis(
                        title=f'{growth_basis} %',
                        titleColor='#FF6B9D',
                        labelColor='#FF6B9D',
                        orient='right',
                        titleFontSize=10,
                        labelFontSize=9,
                        titlePadding=8,
                        labelPadding=8,
                        offset=10
                    ),
                    scale=alt.Scale(domain=[growth_min, growth_max]),
                    title=f'{growth_basis} %'),
            tooltip=[
                alt.Tooltip('period:T', title='Period', format='%Y-%m'),
                alt.Tooltip('value:Q', title=value_col, format='.2f'),
                alt.Tooltip('growth_pct:Q', title=f'{growth_basis} Growth (%)', format='.1f')
            ]
        )
        
        # Add zero line for growth axis
        zero_df = pd.DataFrame({'zero': [0]})
        zero_line = alt.Chart(zero_df).mark_rule(
            strokeDash=[2, 2],
            color='#999',
            strokeWidth=1
        ).encode(
            y=alt.Y('zero:Q', scale=alt.Scale(domain=[growth_min, growth_max]))
        )
        
        # Combine layers
        if target_layer:
            chart = alt.layer(bars, target_layer, zero_line, line)
        else:
            chart = alt.layer(bars, zero_line, line)
    else:
        # No growth data, just show bars
        if target_layer:
            chart = alt.layer(bars, target_layer)
        else:
            chart = bars
    
    # Configure chart
    chart = chart.resolve_scale(
        y='independent'
    ).properties(
        height=180,
        width='container',
        padding={'left': 10, 'right': 35, 'top': 10, 'bottom': 5}
    ).configure_view(
        strokeWidth=0,
        fill='transparent'
    ).configure(
        background='transparent',
        padding={'left': 10, 'right': 20, 'top': 10, 'bottom': 10}
    ).configure_axis(
        grid=True,
        gridColor='#E5E1EB',
        gridOpacity=0.3,
        labelLimit=80,
        titleLimit=120
    )
    
    return chart

