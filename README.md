# Business Intelligence Dashboard

A modern banking sector management dashboard built with Streamlit, featuring real-time KPI monitoring, trend analysis, and market performance tracking.

## 🎯 Features

- **Multi-Segment Analysis**: Track metrics across Finance, Risk, Retail, and Corporate divisions
- **Market Breakdown**: View performance across Baltic region (Estonia, Latvia, Lithuania)
- **Interactive KPIs**: Rich visualizations with sparklines, trend indicators, and target tracking
- **Quarterly Aggregation**: Automatic monthly-to-quarterly data transformation
- **Responsive Design**: Optimized layout for desktop and tablet viewing

## 🚀 Live Demo

[View Dashboard](https://your-app-name.streamlit.app) *(Update after deployment)*

## 📊 Metrics Tracked

### Efficiency & Cost Discipline
- Cost-to-Income Ratio
- Operating Expenses
- IT Expenses

### Growth & Customer Focus
- Loan Portfolio Growth
- Deposit Growth
- Customer Deposits
- Fee & Commission Income

### Risk & Capital Strength
- NPL Ratio
- Cost of Risk
- Common Equity Tier 1 Ratio
- Liquidity Coverage Ratio

## 🛠️ Tech Stack

- **Streamlit** - Interactive web framework
- **Altair** - Declarative visualization library
- **Pandas** - Data manipulation and analysis
- **Python 3.9+** - Core language

## 💻 Local Development

```bash
# Clone the repository
git clone <your-repo-url>
cd Luminor-Biz

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

## 📁 Project Structure

```
Luminor-Biz/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── data/
│   └── luminor_simplified_metrics_mocked_2024_2025.csv
├── .streamlit/
│   └── config.toml                 # Streamlit configuration
└── README.md
```

## 🎨 Design System

- **Primary Color**: `#5C2D91` (Luminor Deep Purple)
- **Accent Color**: `#8E65A9` (Light Purple)
- **Success**: `#007A4D` (Teal Green)
- **Warning**: `#C73B3B` (Warm Red)
- **Typography**: Luminor Sans / Inter / Poppins

## 📝 Data Format

The dashboard expects CSV data with the following structure:
- **Category**: Metric grouping (e.g., "Efficiency & Cost Discipline")
- **Type**: "Outcome" or "Input"
- **Metric**: Full metric name
- **Division**: Finance, Risk, Retail, Corporate, or All
- **Market**: Baltic, EE, LV, LT
- **Unit**: %, €m, ratio, etc.
- **Target_2025**: Annual target value
- **Monthly columns**: 2024-01 through 2025-12

## 🔄 Deployment

Deployed on [Streamlit Cloud](https://streamlit.io/cloud)

### Deploy Your Own

1. Fork this repository
2. Sign in to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Select this repository
5. Set main file path: `app.py`
6. Click "Deploy"!

## 📄 License

MIT License - feel free to use for your own projects

## 🙋 Support

For issues or questions, please open an issue on GitHub.

---

**Built with ❤️ for banking sector management**
