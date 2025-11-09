# 🚀 Quick Start Guide

## What's Built

A **PowerBI-like Streamlit dashboard** for Luminor Business reporting with:

✅ **Two synchronized boards** (Outcomes & Inputs)  
✅ **Two filters** (Segment & Market)  
✅ **CEO view** (Segment=All, Market=Baltic) - shows everything  
✅ **Division Lead view** (specific Segment + Market) - shows filtered metrics  
✅ **KPI cards** with sparklines, target badges, and full metric names  
✅ **Sample data** with all specified metrics pre-loaded  

## Run the Dashboard

### Option 1: Quick Start (Recommended)
```bash
cd Luminor-Biz
./run.sh
```

### Option 2: Manual Start
```bash
cd Luminor-Biz
pip install -r requirements.txt
streamlit run app.py
```

The dashboard will open automatically at **http://localhost:8501**

## Project Structure

```
Luminor-Biz/
├── app.py                              # Main Streamlit application
├── data/
│   └── luminor_outcomes_inputs.json    # Sample data (Q1-Q4 2024)
├── requirements.txt                    # Python dependencies
├── run.sh                              # Quick start script
├── README.md                           # Full documentation
└── QUICK_START.md                      # This file
```

## Try These Views

### 1️⃣ CEO View (Default)
- **Segment**: All
- **Market**: Baltic
- **Shows**: All outcomes and inputs across all segments

### 2️⃣ Finance Division Lead
- **Segment**: Finance
- **Market**: Baltic (or EE/LV/LT)
- **Shows**: Finance-specific metrics only

### 3️⃣ Retail Division Lead - Estonia
- **Segment**: Retail
- **Market**: EE
- **Shows**: Retail metrics for Estonia

### 4️⃣ Risk Division Lead - Latvia
- **Segment**: Risk
- **Market**: LV
- **Shows**: Risk metrics for Latvia

## Features in Action

### ✨ Sparklines
Each metric card shows a trend line if multiple periods are available.

### 🎯 Target Badges
- **Green (✓)**: Target met
- **Red (⚠)**: Target missed
- Examples: LCR ≥150%, CET1 ≥18%, NPL ≤2%

### 📊 Graceful Missing Data
- Regulatory ratios (LCR, CET1, ROE) only show for Market=Baltic
- Individual country selections show "—" for these metrics
- All other metrics have country-level data

### 📱 Responsive Design
The dashboard adapts to different screen sizes automatically.

## Customizing Data

Edit `data/luminor_outcomes_inputs.json` to:
- Add new periods (2025-Q1, 2025-Q2, etc.)
- Update values
- Add/modify targets
- Include additional notes

The app will automatically reflect your changes on the next refresh!

## Need Help?

See `README.md` for:
- Full metric list
- Data schema details
- Acceptance criteria checklist
- Technical specifications

## Acceptance Criteria ✅

- ✅ Two synchronized boards (Outcomes & Inputs)
- ✅ Only two filters (Segment & Market)
- ✅ CEO default view (All/Baltic)
- ✅ Division Lead view (specific Segment/Market)
- ✅ Full metric names with units
- ✅ Trend sparklines
- ✅ Target badges where applicable
- ✅ Graceful handling of missing values (—)
- ✅ Regulatory ratios only at Baltic level
- ✅ PowerBI-like visual design

---

**Built with** ❤️ **using Streamlit, Pandas & Plotly**

