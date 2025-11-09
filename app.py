"""
Luminor Business Outcomes & Inputs Dashboard
Streamlit reporting UI for CEO and Division Lead views
"""

import streamlit as st
import pandas as pd
import json
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
import altair as alt
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Luminor Business Performance",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Metric units mapping
METRIC_UNITS = {
    "Loans to Customers (€bn)": "€bn",
    "Deposits from Customers (€bn)": "€bn",
    "Fee Income (€m)": "€m",
    "Net Fee and Commission Income (€m)": "€m",
    # Fallback to % for others
}

# Custom CSS with Luminor brand identity
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    :root {
        --lum-primary: #5C2D91;
        --lum-accent: #8E65A9;
        --lum-border: #E5E1EB;
        --lum-radius: 12px;
        --lum-success: #007A4D;
        --lum-warning: #C73B3B;
    }
    
    html {
        scroll-behavior: smooth;
    }
    
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background-color: #F8F7FA;
        max-width: 1600px;
        font-family: 'Luminor Sans', 'Inter', 'Poppins', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    /* Style Streamlit containers as cards */
    div[data-testid="stVerticalBlock"] > div[data-testid="stVerticalBlock"] {
        background: white;
        border-radius: var(--lum-radius);
        padding: 20px;
        box-shadow: 0px 2px 6px rgba(0,0,0,0.05);
        border: 1px solid var(--lum-border);
        border-top: 4px solid var(--lum-primary);
        margin-bottom: 16px;
    }
    div[data-testid="column"] > div[data-testid="stVerticalBlock"] {
        background: white;
        border-radius: var(--lum-radius);
        padding: 20px;
        box-shadow: 0px 2px 6px rgba(0,0,0,0.05);
        border: 1px solid var(--lum-border);
        border-top: 4px solid var(--lum-primary);
    }
    .kpi-header {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        margin-bottom: 12px;
        min-height: 40px;
    }
    .kpi-title {
        font-size: 13px;
        color: var(--lum-primary);
        font-weight: 700;
        line-height: 1.3;
        flex: 1;
        padding-right: 12px;
        font-family: 'Luminor Sans', 'Inter', 'Poppins', sans-serif;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .kpi-target-badge {
        display: inline-flex;
        align-items: center;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        white-space: nowrap;
        background-color: var(--lum-border);
        color: var(--lum-primary);
        border: 1px solid var(--lum-accent);
    }
    .badge-green {
        background-color: #E6F4EF;
        color: var(--lum-success);
        border: 1px solid var(--lum-success);
    }
    .badge-amber {
        background-color: #FFF4E6;
        color: var(--lum-accent);
        border: 1px solid var(--lum-accent);
    }
    .badge-red {
        background-color: #FDEEF0;
        color: var(--lum-warning);
        border: 1px solid var(--lum-warning);
    }
    .kpi-value-section {
        margin-bottom: 10px;
    }
    .kpi-value {
        font-size: 48px;
        font-weight: 700;
        color: var(--lum-primary);
        line-height: 1;
        letter-spacing: -1px;
        font-family: 'Luminor Sans', 'Inter', 'Poppins', sans-serif;
    }
    .kpi-unit {
        font-size: 20px;
        font-weight: 500;
        color: var(--lum-accent);
        margin-left: 6px;
    }
    .kpi-delta-chips {
        display: flex;
        gap: 8px;
        margin-top: 10px;
        flex-wrap: wrap;
        align-items: center;
    }
    .delta-chip {
        display: inline-flex;
        align-items: center;
        gap: 4px;
        padding: 6px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
        background-color: var(--lum-border);
        color: var(--lum-primary);
    }
    .delta-positive {
        background-color: #E6F4EF;
        color: var(--lum-success);
        border: 1px solid var(--lum-success);
    }
    .delta-negative {
        background-color: #FDEEF0;
        color: var(--lum-warning);
        border: 1px solid var(--lum-warning);
    }
    .delta-above-target {
        background-color: #E6F4EF;
        color: var(--lum-success);
        border: 2px solid var(--lum-success);
    }
    .delta-below-target {
        background-color: #FDEEF0;
        color: var(--lum-warning);
        border: 2px solid var(--lum-warning);
    }
    .delta-subtext {
        font-size: 10px;
        color: var(--lum-accent);
        font-weight: 500;
        margin-top: 4px;
    }
    .kpi-sparkline {
        margin: 12px 0;
        height: 80px;
    }
    .kpi-footer {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding-top: 12px;
        border-top: 1px solid var(--lum-border);
        font-size: 11px;
        color: var(--lum-accent);
    }
    .market-tag {
        background-color: var(--lum-border);
        color: var(--lum-primary);
        padding: 4px 10px;
        border-radius: 16px;
        font-weight: 600;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    .board-title {
        font-size: 26px;
        font-weight: 600;
        color: var(--lum-primary);
        margin-bottom: 20px;
        padding-bottom: 12px;
        border-bottom: 4px solid var(--lum-primary);
        font-family: 'Luminor Sans', 'Inter', 'Poppins', sans-serif;
        letter-spacing: -0.5px;
    }
    .category-headline {
        font-size: 18px;
        font-weight: 700;
        color: var(--lum-primary);
        margin: 20px 0 16px 0;
        padding-bottom: 8px;
        padding-left: 10px;
        border-left: 4px solid var(--lum-accent);
        font-family: 'Luminor Sans', 'Inter', 'Poppins', sans-serif;
        letter-spacing: -0.3px;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    .category-icon {
        font-size: 20px;
        filter: grayscale(20%) hue-rotate(260deg);
    }
    .category-nav {
        display: flex;
        gap: 10px;
        flex-wrap: wrap;
        padding: 16px;
        background: linear-gradient(135deg, rgba(92, 45, 145, 0.03) 0%, rgba(142, 101, 169, 0.03) 100%);
        border-radius: var(--lum-radius);
        margin: 16px 0 20px 0;
        border: 1px solid var(--lum-border);
    }
    .category-nav-chip {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 10px 18px;
        background: white;
        border: 2px solid var(--lum-border);
        border-radius: 24px;
        font-size: 13px;
        font-weight: 600;
        color: var(--lum-primary);
        cursor: pointer;
        transition: all 0.2s ease;
        text-decoration: none;
        font-family: 'Luminor Sans', 'Inter', 'Poppins', sans-serif;
    }
    .category-nav-chip:hover {
        background: var(--lum-primary);
        color: white;
        border-color: var(--lum-primary);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(92, 45, 145, 0.2);
    }
    .lum-header {
        margin-bottom: 1.5rem;
        padding-bottom: .75rem;
        border-bottom: 2px solid var(--lum-primary);
    }
    .lum-head-title h1 {
        color: var(--lum-primary);
        font-weight: 700;
        font-size: 2.2rem;
        margin-bottom: .1rem;
    }
    .lum-head-title p {
        color: #6C6C6C;
        font-size: 1rem;
        margin: 0;
    }
    .lum-sub {
        color: #6C6C6C;
        font-size: 1rem;
        margin: 0;
        font-family: 'Luminor Sans', 'Inter', 'Poppins', sans-serif;
    }
    .lum-quick {
        background: white;
        border: 1px solid var(--lum-border);
        border-radius: var(--lum-radius);
        padding: .8rem 1rem;
        display: flex;
        align-items: center;
        gap: .6rem;
        margin-top: 1rem;
    }
    .lum-quick span { 
        font-weight: 600; 
        color: var(--lum-accent); 
        margin-right: .5rem;
    }
    .lum-pill {
        text-decoration: none;
        color: var(--lum-primary);
        border: 2px solid var(--lum-accent);
        padding: .3rem .9rem;
        border-radius: 999px;
        font-weight: 600;
        background: #F9F7FC;
        transition: all .2s ease;
    }
    .lum-pill:hover {
        background: var(--lum-accent);
        color: white;
    }
    /* Style refresh button */
    div[data-testid="stButton"] button {
        background: white;
        color: var(--lum-primary);
        border: 2px solid var(--lum-border);
        border-radius: var(--lum-radius);
        font-weight: 600;
        padding: 8px 16px;
        transition: all 0.2s ease;
    }
    div[data-testid="stButton"] button:hover {
        background: var(--lum-primary);
        color: white;
        border-color: var(--lum-primary);
    }
    .no-data {
        font-size: 36px;
        font-weight: 700;
        color: #E5E1EB;
        text-align: center;
        padding: 40px 0;
    }
    h1 {
        color: var(--lum-primary) !important;
        font-size: 36px !important;
        font-weight: 600 !important;
        font-family: 'Luminor Sans', 'Inter', 'Poppins', sans-serif !important;
        letter-spacing: -0.8px !important;
    }
    /* Responsive design */
    @media (max-width: 1024px) {
        .kpi-value {
            font-size: 40px;
        }
        .kpi-title {
            font-size: 12px;
        }
        .board-title {
            font-size: 24px;
        }
        .category-headline {
            font-size: 16px;
        }
    }
    @media (max-width: 768px) {
        .kpi-value {
            font-size: 32px;
        }
        .kpi-unit {
            font-size: 16px;
        }
        .kpi-title {
            font-size: 11px;
        }
        .delta-chip {
            font-size: 11px;
            padding: 5px 10px;
        }
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data(ttl=60)  # Cache for 60 seconds to allow for quick updates
def load_data() -> pd.DataFrame:
    """Load data from CSV file"""
    # Try CSV file first
    csv_path = Path(__file__).parent / "data" / "luminor_simplified_metrics_mocked_2024_2025.csv"
    
    if not csv_path.exists():
        # Try in parent directory
        csv_path = Path(__file__).parent.parent / "Downloads" / "luminor_simplified_metrics_mocked_2024_2025.csv"
    
    if not csv_path.exists():
        st.error(f"Data file not found: {csv_path}")
        return pd.DataFrame()
    
    # Load CSV
    df = pd.read_csv(csv_path)
    
    # Transform to long format (keep monthly, no aggregation)
    # Melt the monthly columns
    month_cols = [col for col in df.columns if col.startswith('2024-') or col.startswith('2025-')]
    
    df_long = df.melt(
        id_vars=['Category', 'Type', 'Metric', 'Division', 'Market', 'Unit', 'Target_2025'],
        value_vars=month_cols,
        var_name='period',
        value_name='value'
    )
    
    # Rename columns to match expected format
    df_long = df_long.rename(columns={
        'Division': 'segment',
        'Market': 'market',
        'Metric': 'metric',
        'Type': 'type',
        'Unit': 'unit',
        'Target_2025': 'target',
        'Category': 'Category'
    })
    
    # Map market names
    market_map = {
        'Estonia': 'EE',
        'Latvia': 'LV',
        'Lithuania': 'LT',
        'Group total': 'Baltic'
    }
    df_long['market'] = df_long['market'].map(market_map)
    
    # Fill missing values with forward fill (carry last known value forward)
    # Group by metric, segment, market and forward fill
    df_long = df_long.sort_values(['metric', 'segment', 'market', 'period'])
    df_long['value'] = df_long.groupby(['metric', 'segment', 'market'])['value'].ffill()
    
    # Also try backward fill for any remaining NaN at the start
    df_long['value'] = df_long.groupby(['metric', 'segment', 'market'])['value'].bfill()
    
    # Remove duplicates - keep last occurrence for each metric/segment/market/period combination
    df_long = df_long.drop_duplicates(
        subset=['metric', 'segment', 'market', 'period', 'Category', 'type', 'unit'],
        keep='last'
    )
    
    return df_long


def create_sparkline(values: List[float], periods: List[str], target: Optional[float] = None, 
                     lower_is_better: bool = False, unit: str = "", metric_name: str = "", 
                     height: int = 80, show_label: bool = True) -> alt.Chart:
    """Create a professional sparkline using Altair with target band"""
    
    # Create dataframe
    df = pd.DataFrame({
        'period': periods,
        'value': values,
        'index': range(len(values))
    })
    
    # Add formatted value with unit for tooltip
    if unit == '%':
        df['value_formatted'] = df['value'].apply(lambda x: f"{x:.1f}%")
    elif unit == '€bn':
        df['value_formatted'] = df['value'].apply(lambda x: f"€{x:.1f} bn")
    elif unit == '€m':
        df['value_formatted'] = df['value'].apply(lambda x: f"€{x:.1f} m")
    else:
        df['value_formatted'] = df['value'].apply(lambda x: f"{x:.1f}")
    
    # Determine y-axis domain
    min_val = min(values)
    max_val = max(values)
    
    if target:
        min_val = min(min_val, target * 0.9)
        max_val = max(max_val, target * 1.1)
    
    padding = (max_val - min_val) * 0.15
    y_min = max(0, min_val - padding)
    y_max = max_val + padding
    
    # Base line chart with gradient area
    line = alt.Chart(df).mark_line(
        color='#8E65A9',
        strokeWidth=3,
        point=alt.OverlayMarkDef(
            filled=True,
            fill='#8E65A9',
            size=40,
            stroke='white',
            strokeWidth=1.5
        ),
        interpolate='monotone'  # Smooth curve
    ).encode(
        x=alt.X('period:N', 
                axis=alt.Axis(
                    title=None,
                    labelColor='#8E65A9',
                    labelFontSize=9,
                    labelAngle=-45,
                    labelPadding=8,
                    tickColor='#E5E1EB',
                    tickSize=3,
                    labelOverlap='parity',
                    labelExpr="datum.value.slice(5) == '01' || datum.value.slice(5) == '04' || datum.value.slice(5) == '07' || datum.value.slice(5) == '10' ? datum.value : ''"
                )),
        y=alt.Y('value:Q', 
                axis=alt.Axis(
                    title=None,
                    labelColor='#8E65A9',
                    labelFontSize=10,
                    labelPadding=5,
                    tickColor='#E5E1EB',
                    tickSize=3,
                    gridColor='#E5E1EB',
                    gridOpacity=0.3,
                    format='.1f',
                    **({'labelExpr': "format(datum.value, '.1f') + '%'"} if unit == '%' else {})
                ),
                scale=alt.Scale(domain=[y_min, y_max])),
        tooltip=[
            alt.Tooltip('period:N', title='Period'),
            alt.Tooltip('value_formatted:N', title='Value')
        ]
    )
    
    # Add gradient area under the line (actual only)
    area = alt.Chart(df).mark_area(
        color=alt.Gradient(
            gradient='linear',
            stops=[
                alt.GradientStop(color='#8E65A9', offset=0),
                alt.GradientStop(color='rgba(142, 101, 169, 0.1)', offset=1)
            ],
            x1=0, x2=0, y1=0, y2=1
        ),
        interpolate='monotone',
        opacity=0.3
    ).encode(
        x=alt.X('period:N', axis=None),
        y=alt.Y('value:Q', axis=None)
    )
    
    # Emphasize last point with glow effect (using multiple overlapping circles)
    last_point_glow = alt.Chart(df.tail(1)).mark_point(
        color='#5C2D91',
        size=200,
        filled=True,
        opacity=0.2
    ).encode(
        x=alt.X('period:N', axis=None),
        y=alt.Y('value:Q', axis=None)
    )
    
    last_point = alt.Chart(df.tail(1)).mark_point(
        color='#5C2D91',
        size=100,
        filled=True,
        stroke='white',
        strokeWidth=2
    ).encode(
        x=alt.X('period:N', axis=None),
        y=alt.Y('value:Q', axis=None)
    )
    
    # Add text label for last point if requested
    text_label = None
    if show_label:
        text_label = alt.Chart(df.tail(1)).mark_text(
            align='center',
            baseline='bottom',
            dy=-12,
            color='#5C2D91',
            fontSize=10,
            fontWeight=700
        ).encode(
            x=alt.X('period:N', axis=None),
            y=alt.Y('value:Q', axis=None),
            text=alt.Text('value:Q', format='.1f')
        )
    
    # Target rule line if target exists (no band for now to avoid errors)
    target_rule = None
    if target:
        target_df = pd.DataFrame({'target': [target]})
        target_rule = alt.Chart(target_df).mark_rule(
            color='#007A4D',
            strokeDash=[5, 5],
            strokeWidth=2,
            opacity=0.6
        ).encode(
            y=alt.Y('target:Q', axis=None)
        )
    
    # Layer all elements
    layers = []
    if target_rule:
        layers.append(target_rule)
    layers.append(area)  # Add gradient area first
    layers.append(line)
    layers.append(last_point_glow)  # Glow effect behind
    layers.append(last_point)
    if text_label:
        layers.append(text_label)
    
    chart = alt.layer(*layers).properties(
        width='container',
        height=height,
        padding={'left': 5, 'right': 5, 'top': 10, 'bottom': 50}
    ).resolve_axis(
        x='shared',
        y='shared'
    ).configure_view(
        strokeWidth=0,
        fill='transparent'
    ).configure(
        background='transparent'
    ).configure_axis(
        labelFontSize=9,
        titleFontSize=11
    )
    
    return chart


def format_number(value: float, unit: str) -> Tuple[str, str]:
    """Format number with proper separators and return value and unit separately"""
    if unit == "%":
        return f"{value:.1f}", "%"
    elif unit == "€bn":
        return f"€{value:.1f}", "bn"
    elif unit == "€m":
        if value >= 100:
            return f"€{value:.0f}", "m"
        return f"€{value:.1f}", "m"
    return str(value), ""


def calculate_delta(current: float, previous: float, is_percentage: bool = False) -> Tuple[float, str, str, str]:
    """Calculate delta and return value, formatted string, arrow icon, and CSS class"""
    if is_percentage:
        # For percentages, show percentage point difference
        delta = current - previous
        delta_str = f"{delta:+.1f}pp"
    else:
        # For absolute values, show percentage change
        if previous != 0:
            pct_change = ((current - previous) / abs(previous)) * 100
            delta_str = f"{pct_change:+.1f}%"
            delta = pct_change
        else:
            delta_str = "N/A"
            delta = 0
    
    # Determine arrow and class
    if delta > 0:
        arrow = "↑"
        css_class = "delta-positive"
    elif delta < 0:
        arrow = "↓"
        css_class = "delta-negative"
    else:
        arrow = "→"
        css_class = "delta-chip"
    
    return delta, delta_str, arrow, css_class


def get_target_badge_html(value: float, target: float, metric_name: str) -> Tuple[str, str]:
    """Generate target badge HTML and class based on metric and target"""
    lower_is_better = "Non-performing" in metric_name or "Expense" in metric_name
    
    if lower_is_better:
        met_target = value <= target
        if value <= target * 0.9:
            badge_class = "badge-green"
            status = "ON TARGET"
        elif value <= target:
            badge_class = "badge-amber"
            status = "WATCH"
        else:
            badge_class = "badge-red"
            status = "OFF TARGET"
    else:
        met_target = value >= target
        if value >= target * 1.1:
            badge_class = "badge-green"
            status = "ON TARGET"
        elif value >= target:
            badge_class = "badge-amber"
            status = "WATCH"
        else:
            badge_class = "badge-red"
            status = "OFF TARGET"
    
    return status, badge_class


def calculate_target_delta(current: float, target: float, is_percentage: bool = False, 
                          lower_is_better: bool = False) -> Tuple[float, str, str, str]:
    """Calculate delta vs target with arrow and CSS class"""
    if is_percentage:
        delta = current - target
        delta_str = f"{abs(delta):.1f}pp"
    else:
        pct = ((current - target) / abs(target)) * 100
        delta = pct
        delta_str = f"{abs(pct):.1f}%"
    
    # Determine if above or below target is good
    if lower_is_better:
        # Lower is better (e.g., NPL, expenses)
        if delta < 0:  # Below target = good
            arrow = "▼"
            css_class = "delta-above-target"
            label = "Below target"
        else:  # Above target = bad
            arrow = "▲"
            css_class = "delta-below-target"
            label = "Above target"
    else:
        # Higher is better (e.g., revenue, deposits)
        if delta > 0:  # Above target = good
            arrow = "▲"
            css_class = "delta-above-target"
            label = "Above target"
        else:  # Below target = bad
            arrow = "▼"
            css_class = "delta-below-target"
            label = "Below target"
    
    formatted = f"{arrow} {delta_str} {label}"
    return delta, formatted, arrow, css_class


def render_kpi_card(
    metric_name: str,
    data: pd.DataFrame,
    segment: str,
    market: str
):
    """Render a professional KPI card using pure Streamlit components"""
    
    # Filter data for this specific metric, segment, and market
    if segment == "All":
        filtered = data[
            (data['metric'] == metric_name) & 
            (data['market'] == market)
        ].copy()
        
        # Aggregate across divisions when "All" is selected
        # Group by period and take the mean of values from different divisions
        if len(filtered) > 0:
            # Keep other columns from first row
            agg_data = []
            for period in filtered['period'].unique():
                period_data = filtered[filtered['period'] == period]
                
                # Aggregate the values (mean for multiple divisions)
                agg_row = {
                    'metric': metric_name,
                    'segment': 'All',
                    'market': market,
                    'period': period,
                    'value': period_data['value'].mean(),  # Average across divisions
                    'unit': period_data['unit'].iloc[0],
                    'target': period_data['target'].iloc[0] if 'target' in period_data.columns and pd.notna(period_data['target'].iloc[0]) else None,
                    'Category': period_data['Category'].iloc[0] if 'Category' in period_data.columns else None,
                    'type': period_data['type'].iloc[0] if 'type' in period_data.columns else None
                }
                agg_data.append(agg_row)
            
            filtered = pd.DataFrame(agg_data)
    else:
        filtered = data[
            (data['metric'] == metric_name) & 
            (data['segment'] == segment) &
            (data['market'] == market)
        ].copy()
    
    # Sort by period
    filtered = filtered.sort_values('period')
    
    # Create a container for the card
    card_container = st.container()
    
    with card_container:
        if filtered.empty:
            st.markdown(f"**{metric_name}**")
            st.markdown("### —")
            st.markdown("---")
            return
        
        # Get latest non-null value and unit
        # Filter out rows with NaN values
        filtered_non_null = filtered[filtered['value'].notna()]
        
        if filtered_non_null.empty:
            st.markdown(f"**{metric_name}**")
            st.markdown("### —")
            st.markdown("---")
            return
        
        latest = filtered_non_null.iloc[-1]
        value = latest['value']
        unit = latest['unit']
        formatted_val, formatted_unit = format_number(value, unit)
        
        # Determine if this is a percentage metric
        is_percentage = unit == "%"
        lower_is_better = "Non-performing" in metric_name or "Expense" in metric_name
        
        # Get target info
        target = latest.get('target') if 'target' in latest and pd.notna(latest.get('target')) else None
        
        # Try to fetch net numbers (€bn or €m) for percentage metrics
        net_value_str = None
        if is_percentage and unit == "%":
            # Extract base metric name (remove unit suffix like "(%)") 
            import re
            base_metric = re.sub(r'\s*\([^)]*\)\s*$', '', metric_name).strip()
            
            # Look for corresponding €bn or €m metric with same base name
            # Try both possible patterns: "Base (€bn)" and "Base Growth (€bn)"
            possible_net_metrics = [
                f"{base_metric} (€bn)",
                f"{base_metric} (€m)",
                base_metric.replace(" Growth", "") + " (€bn)",
                base_metric.replace(" Growth", "") + " (€m)"
            ]
            
            net_data = None
            if segment == "All":
                net_data = data[
                    (data['metric'].isin(possible_net_metrics)) & 
                    (data['market'] == market)
                ].copy()
                
                # Aggregate if multiple divisions
                if not net_data.empty:
                    period = latest['period']
                    period_data = net_data[net_data['period'] == period]
                    if not period_data.empty:
                        net_value = period_data['value'].mean()
                        net_unit = period_data['unit'].iloc[0]
                        net_formatted, net_unit_formatted = format_number(net_value, net_unit)
                        net_value_str = f"{net_formatted}{net_unit_formatted}"
            else:
                net_data = data[
                    (data['metric'].isin(possible_net_metrics)) & 
                    (data['segment'] == segment) &
                    (data['market'] == market)
                ]
                
                if not net_data.empty:
                    net_data = net_data.sort_values('period')
                    net_latest = net_data[net_data['value'].notna()].iloc[-1] if len(net_data[net_data['value'].notna()]) > 0 else None
                    if net_latest is not None:
                        net_value = net_latest['value']
                        net_unit = net_latest['unit']
                        net_formatted, net_unit_formatted = format_number(net_value, net_unit)
                        net_value_str = f"{net_formatted}{net_unit_formatted}"
        
        # Build header with title and target badge
        header_html = f'<div class="kpi-header"><div class="kpi-title">{metric_name}</div>'
        if target:
            formatted_target, _ = format_number(target, unit)
            header_html += f'<div class="kpi-target-badge">Target {formatted_target}{formatted_unit} vs 2024 EY baseline</div>'
        header_html += '</div>'
        st.markdown(header_html, unsafe_allow_html=True)
        
        # Display hero value with net number if available
        if net_value_str:
            # Show net value only, without bracketed percentage
            st.markdown(
                f'<div class="kpi-value-section">'
                f'<span class="kpi-value">{net_value_str}</span>'
                f'</div>', 
                unsafe_allow_html=True
            )
        else:
            # Show percentage only
            st.markdown(f'<div class="kpi-value-section"><span class="kpi-value">{formatted_val}</span><span class="kpi-unit">{formatted_unit}</span></div>', unsafe_allow_html=True)
        
        # Display delta chips with arrows
        delta_chips_display = []
        if len(filtered_non_null) >= 2:
            previous = filtered_non_null.iloc[-2]
            _, delta_str, arrow, delta_class = calculate_delta(value, previous['value'], is_percentage)
            chip_color = "#E6F4EF" if "positive" in delta_class else "#FDEEF0" if "negative" in delta_class else "#E5E1EB"
            chip_text_color = "#007A4D" if "positive" in delta_class else "#C73B3B" if "negative" in delta_class else "#5C2D91"
            chip_border = "#007A4D" if "positive" in delta_class else "#C73B3B" if "negative" in delta_class else "#8E65A9"
            delta_chips_display.append(f'<span style="background: {chip_color}; color: {chip_text_color}; padding: 6px 12px; border-radius: 20px; font-size: 12px; font-weight: 700; margin-right: 8px; border: 1px solid {chip_border}; display: inline-flex; align-items: center; gap: 4px;"><span>{arrow}</span><span>{delta_str} MoM</span></span>')
        
        if target:
            _, target_delta_str, arrow, target_class = calculate_target_delta(value, target, is_percentage, lower_is_better)
            chip_color = "#E6F4EF" if "above-target" in target_class else "#FDEEF0"
            chip_text_color = "#007A4D" if "above-target" in target_class else "#C73B3B"
            chip_border = "#007A4D" if "above-target" in target_class else "#C73B3B"
            delta_chips_display.append(f'<span style="background: {chip_color}; color: {chip_text_color}; padding: 5px 12px; border-radius: 20px; font-size: 12px; font-weight: 600; border: 1px solid {chip_border};">{target_delta_str}</span>')
        
        if delta_chips_display:
            st.markdown(f'<div style="margin-bottom: 16px;">{"".join(delta_chips_display)}</div>', unsafe_allow_html=True)
        
        # Display sparklines - main Group total + individual markets
        if len(filtered_non_null) >= 2:
            # Main sparkline for Group total (Baltic)
            baltic_data = data[
                (data['metric'] == metric_name) &
                (data['market'] == 'Baltic') &
                ((data['segment'] == segment) if segment != "All" else True)
            ].sort_values('period')
            
            # If "All" segments, aggregate across divisions
            if segment == "All" and not baltic_data.empty:
                agg_data = []
                for period in baltic_data['period'].unique():
                    period_data = baltic_data[baltic_data['period'] == period]
                    agg_data.append({
                        'period': period,
                        'value': period_data['value'].mean()  # Average across divisions
                    })
                baltic_data = pd.DataFrame(agg_data).sort_values('period')
            
            if not baltic_data.empty and len(baltic_data) >= 2:
                # Use sparkline for all metrics
                values = baltic_data['value'].tolist()
                periods = baltic_data['period'].tolist()
                sparkline_fig = create_sparkline(
                    values, periods, target, lower_is_better, 
                    formatted_unit if formatted_unit else unit, 
                    metric_name, height=140, show_label=True
                )
                st.altair_chart(sparkline_fig, use_container_width=True, 
                               key=f"{metric_name}_Baltic_{segment}")
                
                # Market breakdown section
                st.markdown('<div style="margin-top: 10px; padding-top: 10px; border-top: 1px solid #E5E1EB;"><div style="font-size: 11px; color: #8E65A9; font-weight: 600; margin-bottom: 8px;">MARKET BREAKDOWN</div></div>', unsafe_allow_html=True)
                
                # Collect market data for bar chart
                market_breakdown = []
                for mkt, mkt_label, color in [('EE', 'Estonia', '#5C2D91'), ('LV', 'Latvia', '#8E65A9'), ('LT', 'Lithuania', '#B095C8')]:
                    market_data = data[
                        (data['metric'] == metric_name) &
                        (data['market'] == mkt) &
                        ((data['segment'] == segment) if segment != "All" else True)
                    ].sort_values('period')
                    
                    if not market_data.empty and len(market_data) >= 1:
                        # Filter out NaN values
                        market_data = market_data[market_data['value'].notna()]
                        
                        if market_data.empty:
                            continue
                        
                        # If "All" segments, aggregate across divisions for latest period
                        if segment == "All":
                            latest_period = market_data['period'].max()
                            latest_period_data = market_data[market_data['period'] == latest_period]
                            if not latest_period_data.empty:
                                latest_val = latest_period_data['value'].mean()  # Average across divisions
                            else:
                                continue
                        else:
                            latest_val = market_data['value'].tolist()[-1]
                        
                        market_breakdown.append({
                            'Market': mkt_label,
                            'Value': latest_val,
                            'Color': color,
                            'code': mkt
                        })
                
                # Create mini bar chart if we have data
                if market_breakdown:
                    breakdown_df = pd.DataFrame(market_breakdown)
                    # Ensure no duplicates (should only have one row per market)
                    breakdown_df = breakdown_df.drop_duplicates(subset=['Market'], keep='last')
                    
                    bar_chart = alt.Chart(breakdown_df).mark_bar().encode(
                        x=alt.X('Value:Q', 
                               axis=alt.Axis(
                                   format='.1f',
                                   labelFontSize=10,
                                   labelColor='#8E65A9',
                                   titleColor='#5C2D91',
                                   grid=False
                               ),
                               title=None),
                        y=alt.Y('Market:N', 
                               axis=alt.Axis(
                                   labelFontSize=11,
                                   labelColor='#5C2D91',
                                   labelFontWeight=600
                               ),
                               sort=['Estonia', 'Latvia', 'Lithuania'],
                               title=None),
                        color=alt.Color('code:N', 
                                      scale=alt.Scale(
                                          domain=['EE', 'LV', 'LT'],
                                          range=['#5C2D91', '#8E65A9', '#B095C8']
                                      ),
                                      legend=None),
                        tooltip=[
                            alt.Tooltip('Market:N', title='Market'),
                            alt.Tooltip('Value:Q', title='Value', format='.1f')
                        ]
                    ).properties(
                        height=100
                    ).configure_view(
                        strokeWidth=0,
                        fill='transparent'
                    ).configure_axis(
                        domainColor='#E5E1EB'
                    ).configure(
                        background='transparent'
                    )
                    
                    st.altair_chart(bar_chart, use_container_width=True, 
                                   key=f"{metric_name}_breakdown_{segment}")
            else:
                # Fallback to current market if no Baltic data
                values = filtered['value'].tolist()
                periods = filtered['period'].tolist()
                sparkline_fig = create_sparkline(
                    values, periods, target, lower_is_better,
                    formatted_unit if formatted_unit else unit,
                    metric_name, height=140
                )
                st.altair_chart(sparkline_fig, use_container_width=True,
                               key=f"{metric_name}_{market}_{segment}")
        
        # Display footer
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        footer_col1, footer_col2 = st.columns([1, 2])
        with footer_col1:
            st.markdown(f'<span style="background: #e7f3ff; color: #0066CC; padding: 3px 8px; border-radius: 4px; font-weight: 600; font-size: 11px;">Group total</span>', unsafe_allow_html=True)
        with footer_col2:
            st.markdown(f'<span style="font-size: 11px; color: #6c757d;">Updated {timestamp}</span>', unsafe_allow_html=True)


def render_category_navigation(data: pd.DataFrame, segment: str) -> None:
    """Render quick navigation shortcuts to category sections"""
    
    # Category icon mapping
    category_icons = {
        'Balance Sheet Health': '💰',
        'Capital & Liquidity': '🏦',
        'Profitability': '📈',
        'Asset Quality': '🛡️',
        'Revenue Growth': '💵',
        'Cost Efficiency': '⚙️',
        'Customer Growth': '👥',
        'Digital Adoption': '💻',
        'Risk Metrics': '⚠️',
        'Efficiency & Cost Discipline': '📊',
        'Growth & Customer Focus': '🚀'
    }
    
    # Get unique categories for both Outcomes and Inputs
    all_categories = []
    
    # Get Outcomes categories
    outcomes_data = data[data['type'] == 'Outcome']
    if segment != "All":
        outcomes_data = outcomes_data[outcomes_data['segment'] == segment]
    if 'Category' in outcomes_data.columns:
        outcomes_cats = outcomes_data['Category'].dropna().unique().tolist()
        all_categories.extend(outcomes_cats)
    
    # Get Inputs categories
    inputs_data = data[data['type'] == 'Input']
    if segment != "All":
        inputs_data = inputs_data[inputs_data['segment'] == segment]
    if 'Category' in inputs_data.columns:
        inputs_cats = inputs_data['Category'].dropna().unique().tolist()
        all_categories.extend(inputs_cats)
    
    # Remove duplicates while preserving order
    seen = set()
    unique_categories = []
    for cat in all_categories:
        if cat not in seen:
            seen.add(cat)
            unique_categories.append(cat)
    
    if not unique_categories:
        return
    
    # Build navigation HTML
    nav_html = '<div class="category-nav">'
    nav_html += '<div style="font-size: 12px; color: #8E65A9; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; display: flex; align-items: center; margin-right: 12px;">Quick Jump:</div>'
    
    for category in unique_categories:
        icon = category_icons.get(category, '📌')
        category_id = category.lower().replace(' ', '-').replace('&', 'and')
        nav_html += f'<a href="#{category_id}" class="category-nav-chip"><span>{icon}</span><span>{category}</span></a>'
    
    nav_html += '</div>'
    
    st.markdown(nav_html, unsafe_allow_html=True)


def get_metrics_by_category(
    data: pd.DataFrame,
    segment: str,
    metric_type: str
) -> Dict[str, List[str]]:
    """Get metrics grouped by category for a given segment and type"""
    if segment == "All":
        filtered = data[data['type'] == metric_type]
    else:
        filtered = data[
            (data['segment'] == segment) & 
            (data['type'] == metric_type)
        ]
    
    # Group by category
    categories = {}
    for category in filtered['Category'].unique():
        if pd.notna(category):
            all_metrics = filtered[filtered['Category'] == category]['metric'].unique().tolist()
            
            # Filter out absolute value metrics (€bn, €m) - only show growth %
            metrics = []
            for metric in all_metrics:
                # Get unit for this metric
                metric_data = filtered[filtered['metric'] == metric]
                if not metric_data.empty:
                    unit = metric_data.iloc[0]['unit']
                    # Skip metrics with €bn or €m units
                    if unit in ['€bn', '€m']:
                        continue
                metrics.append(metric)
            
            if metrics:
                categories[category] = metrics
    
    return categories


def render_board(
    title: str,
    metric_type: str,
    data: pd.DataFrame,
    segment: str,
    market: str
):
    """Render a complete board (Outcomes or Inputs) with category headlines"""
    st.markdown(f'<div class="board-title">{title}</div>', unsafe_allow_html=True)
    
    categories_metrics = get_metrics_by_category(data, segment, metric_type)
    
    if not categories_metrics:
        st.info(f"No {metric_type.lower()} metrics available for {segment} in {market}")
        return
    
    # Category icon mapping
    category_icons = {
        'Balance Sheet Health': '💰',
        'Capital & Liquidity': '🏦',
        'Profitability': '📈',
        'Asset Quality': '🛡️',
        'Revenue Growth': '💵',
        'Cost Efficiency': '⚙️',
        'Customer Growth': '👥',
        'Digital Adoption': '💻',
        'Risk Metrics': '⚠️',
        'Efficiency & Cost Discipline': '📊',
        'Growth & Customer Focus': '🚀'
    }
    
    # Render each category with its metrics
    for category, metrics in categories_metrics.items():
        # Category headline with icon and anchor ID for navigation
        icon = category_icons.get(category, '📌')
        category_id = category.lower().replace(' ', '-').replace('&', 'and')
        st.markdown(f'<div id="{category_id}" class="category-headline"><span class="category-icon">{icon}</span><span>{category}</span></div>', unsafe_allow_html=True)
        
        # Responsive grid: 2 columns for better readability
        cols_per_row = 2
        for i in range(0, len(metrics), cols_per_row):
            cols = st.columns(cols_per_row, gap="large")
            for j, col in enumerate(cols):
                if i + j < len(metrics):
                    with col:
                        render_kpi_card(metrics[i + j], data, segment, market)
                else:
                    # Empty column to maintain grid
                    with col:
                        st.empty()


def main():
    """Main application"""
    
    # Header
    st.markdown("""
    <div class='lum-header'>
      <div class='lum-head-title'>
        <h1>Business Intelligence Dashboard</h1>
        <p class='lum-sub'>Key metrics and market insights</p>
      </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Load data
    df = load_data()
    
    if df.empty:
        st.error("No data available. Please check the data file.")
        return
    
    # Filters row
    c1, c2, c3 = st.columns([1, 1, 0.3])
    
    with c1:
        segment = c1.selectbox(
            "Division", 
            ["All", "Retail", "Corporate", "Finance"], 
            index=0, 
            key="div_select"
        )
    
    with c2:
        market_display = c2.selectbox(
            "Market", 
            ["🌍 Group total", "🇪🇪 Estonia", "🇱🇻 Latvia", "🇱🇹 Lithuania"], 
            index=0, 
            key="mkt_select"
        )
    
    with c3:
        if c3.button("↺ Refresh", use_container_width=True):
            st.rerun()
    
    market = "Baltic"  # Always use Baltic for main display
    
    # Outcomes Board
    render_board("Outcomes", "Outcome", df, segment, market)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Inputs Board
    render_board("Inputs", "Input", df, segment, market)
    
    # Footer
    st.markdown("---")
    st.caption("**Luminor Bank AS (consolidated)** | Data: 2024-2025 | Monthly data with forward-filled missing values")


if __name__ == "__main__":
    main()

