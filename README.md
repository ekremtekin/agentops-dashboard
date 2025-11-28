# 🤖 AgentOps Dashboard

A comprehensive AI Agent Operations management system built with Streamlit. This dashboard allows you to administer and test a stateful AI agent architecture in real-time.

## 📋 Features

### Architecture Components
- **Router**: Analyzes user input to determine focus area (Sales, Stock, General)
- **Context Manager**: Fetches JSON data from mock database based on focus
- **Calculation Tool**: Runs Python logic on JSON data (ratios, risks, metrics)
- **Responder**: Generates responses using system prompts injected with data and calculations

### Dashboard Modules

#### 1. Configuration Sidebar
- **📝 Prompt Studio**: Edit system prompts for each focus area (Sales, Stock, General)
- **📊 Data Simulator**: View and edit mock JSON data for Sales and Stock
- **🎚️ Tool Parameters**: Adjust threshold values (Critical Stock Level, Sales Multiplier, Risk Tolerance)

#### 2. Chat Playground
- Modern chat interface with message history
- Real-time agent processing
- Focus-aware responses

#### 3. Live State Inspector
- **Execution Tab**: Monitor router output, status, and timestamps
- **Data Tab**: View fetched context data
- **Calculations Tab**: Inspect calculated metrics
- **Config Tab**: Review active parameters and prompts

## 🚀 Quick Start

### Local Development
```bash
pip install streamlit
streamlit run app.py
```

The app will open at `http://localhost:8501`

### Cloud Deployment
This app is deployed on Streamlit Cloud. Visit the link to use it directly!

## 💡 Example Queries

### Sales Focus
- "How is our sales pipeline looking?"
- "What's our conversion rate?"
- "Analyze our quarterly revenue"

### Stock Focus
- "Is TECH stock a good buy?"
- "Check the price trend"
- "What's the risk level?"

### General Focus
- "Hello"
- "Tell me something useful"
- Any other query

## 📊 Mock Data Structure

### Sales Data
```json
{
  "quarterly_revenue": [150000, 165000, 180000, 195000],
  "customers": 450,
  "conversion_rate": 0.32,
  "avg_deal_size": 45000,
  "sales_team_size": 12,
  "pipeline_value": 2500000,
  "closed_deals_month": 8,
  "lost_deals_month": 2
}
```

### Stock Data
```json
{
  "symbol": "TECH",
  "current_price": 245.50,
  "52_week_high": 280.75,
  "52_week_low": 185.20,
  "volume": 2500000,
  "market_cap": 1250000000,
  "pe_ratio": 28.5,
  "dividend_yield": 0.015,
  "beta": 1.2,
  "price_history": [240, 242, 245, 248, 245.50]
}
```

## 🔧 Tool Parameters

- **Critical Stock Level**: Price threshold for stock alerts (default: $150)
- **Sales Threshold Multiplier**: Pipeline health assessment multiplier (default: 1.5x)
- **Risk Tolerance**: Overall risk tolerance for calculations (default: 0.3)

## 📁 Project Structure

```
agentops-dashboard/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🛠️ Technologies

- **Streamlit**: Web application framework
- **Python 3.11+**: Core language
- **JSON**: Data format

## 📝 License

This project is open source and available for educational and commercial use.

## 🤝 Contributing

Feel free to fork, modify, and improve this dashboard!

---

**Built with ❤️ for AI Agent Operations Management**
