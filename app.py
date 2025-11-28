"""
AgentOps Dashboard - Comprehensive Agent Operations Management System
A single-file Streamlit application for administering and testing a stateful AI agent architecture.

Architecture Flow:
1. Router: Analyzes user input to determine Focus (Sales, Stock, General)
2. Context Manager: Fetches JSON data from mock database based on Focus
3. Calculation Tool: Runs Python logic on JSON data
4. Responder: Generates response using System Prompt injected with JSON and calculations
"""

import streamlit as st
import json
from datetime import datetime
from typing import Dict, Any, Tuple
import time

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="AgentOps Dashboard",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# INITIALIZATION - Session State Setup
# ============================================================================
def initialize_session_state():
    """Initialize all session state variables on first run."""
    
    # Default System Prompts for each focus area
    default_prompts = {
        "Sales": """You are an expert Sales Agent. Analyze the provided sales data and provide strategic insights.
Focus on: Revenue trends, customer acquisition, conversion rates, and sales opportunities.
Use the provided JSON data and calculations to inform your response.
Be concise, actionable, and data-driven.""",
        
        "Stock": """You are an expert Stock Analysis Agent. Analyze the provided stock data and market conditions.
Focus on: Price trends, volatility, risk assessment, and investment recommendations.
Use the provided JSON data and calculations to inform your response.
Be concise, analytical, and provide clear risk/reward assessments.""",
        
        "General": """You are a helpful General Purpose Agent. Assist the user with their query.
Use the provided context and data to inform your response.
Be friendly, informative, and helpful."""
    }
    
    # Default Mock JSON Data
    default_mock_data = {
        "Sales": {
            "quarterly_revenue": [150000, 165000, 180000, 195000],
            "customers": 450,
            "conversion_rate": 0.32,
            "avg_deal_size": 45000,
            "sales_team_size": 12,
            "pipeline_value": 2500000,
            "closed_deals_month": 8,
            "lost_deals_month": 2
        },
        "Stock": {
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
    }
    
    # Initialize session state variables
    if "system_prompts" not in st.session_state:
        st.session_state.system_prompts = default_prompts.copy()
    
    if "mock_data" not in st.session_state:
        st.session_state.mock_data = default_mock_data.copy()
    
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    if "agent_state" not in st.session_state:
        st.session_state.agent_state = {
            "last_focus": None,
            "last_router_output": None,
            "last_context_data": None,
            "last_calculations": None,
            "last_response": None,
            "execution_timestamp": None
        }
    
    if "tool_parameters" not in st.session_state:
        st.session_state.tool_parameters = {
            "critical_stock_level": 150.0,
            "sales_threshold_multiplier": 1.5,
            "risk_tolerance": 0.3
        }
    
    if "show_state_inspector" not in st.session_state:
        st.session_state.show_state_inspector = True

initialize_session_state()

# ============================================================================
# AGENT LOGIC - Core Components
# ============================================================================

class AgentRouter:
    """Routes user input to determine the focus area."""
    
    @staticmethod
    def route(user_input: str) -> str:
        """
        Analyze user input and determine focus area.
        Returns: 'Sales', 'Stock', or 'General'
        """
        user_input_lower = user_input.lower()
        
        # Sales keywords
        sales_keywords = ["sales", "revenue", "customer", "deal", "conversion", "pipeline", "prospect"]
        if any(keyword in user_input_lower for keyword in sales_keywords):
            return "Sales"
        
        # Stock keywords
        stock_keywords = ["stock", "price", "market", "invest", "dividend", "pe ratio", "volatility", "risk"]
        if any(keyword in user_input_lower for keyword in stock_keywords):
            return "Stock"
        
        # Default to General
        return "General"


class ContextManager:
    """Fetches and manages context data based on focus area."""
    
    @staticmethod
    def fetch_context(focus: str, mock_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Fetch context data from mock database based on focus.
        """
        if focus in mock_data:
            return mock_data[focus]
        return {}


class CalculationTool:
    """Performs calculations on context data."""
    
    @staticmethod
    def calculate(focus: str, context_data: Dict[str, Any], parameters: Dict[str, float]) -> Dict[str, Any]:
        """
        Run calculations based on focus area and context data.
        """
        calculations = {
            "focus": focus,
            "metrics": {}
        }
        
        if focus == "Sales":
            # Sales calculations
            if "quarterly_revenue" in context_data:
                revenues = context_data["quarterly_revenue"]
                calculations["metrics"]["revenue_growth_rate"] = (
                    (revenues[-1] - revenues[-2]) / revenues[-2] * 100
                ) if len(revenues) > 1 else 0
                calculations["metrics"]["avg_quarterly_revenue"] = sum(revenues) / len(revenues)
            
            if "closed_deals_month" in context_data and "lost_deals_month" in context_data:
                total_deals = context_data["closed_deals_month"] + context_data["lost_deals_month"]
                calculations["metrics"]["win_rate"] = (
                    context_data["closed_deals_month"] / total_deals * 100
                ) if total_deals > 0 else 0
            
            if "pipeline_value" in context_data and "sales_team_size" in context_data:
                calculations["metrics"]["pipeline_per_rep"] = (
                    context_data["pipeline_value"] / context_data["sales_team_size"]
                )
            
            # Apply threshold multiplier
            threshold = parameters.get("sales_threshold_multiplier", 1.5)
            calculations["metrics"]["pipeline_health_status"] = (
                "Strong" if calculations["metrics"].get("pipeline_per_rep", 0) > 200000 * threshold
                else "Moderate" if calculations["metrics"].get("pipeline_per_rep", 0) > 150000
                else "Needs Attention"
            )
        
        elif focus == "Stock":
            # Stock calculations
            if "current_price" in context_data and "52_week_high" in context_data:
                current = context_data["current_price"]
                high = context_data["52_week_high"]
                low = context_data["52_week_low"]
                
                calculations["metrics"]["price_position"] = (
                    (current - low) / (high - low) * 100
                ) if (high - low) > 0 else 0
            
            if "pe_ratio" in context_data:
                calculations["metrics"]["valuation_status"] = (
                    "Overvalued" if context_data["pe_ratio"] > 30
                    else "Fairly Valued" if context_data["pe_ratio"] > 15
                    else "Undervalued"
                )
            
            if "current_price" in context_data:
                critical_level = parameters.get("critical_stock_level", 150.0)
                calculations["metrics"]["price_vs_critical"] = (
                    context_data["current_price"] / critical_level
                )
                calculations["metrics"]["risk_alert"] = (
                    "CRITICAL" if context_data["current_price"] < critical_level
                    else "WARNING" if context_data["current_price"] < critical_level * 1.2
                    else "NORMAL"
                )
            
            # Risk assessment
            risk_tolerance = parameters.get("risk_tolerance", 0.3)
            beta = context_data.get("beta", 1.0)
            calculations["metrics"]["risk_level"] = (
                "High" if beta > 1.5 or risk_tolerance < 0.2
                else "Medium" if beta > 1.0
                else "Low"
            )
        
        return calculations


class Responder:
    """Generates responses using system prompts and injected data."""
    
    @staticmethod
    def generate_response(
        focus: str,
        system_prompt: str,
        context_data: Dict[str, Any],
        calculations: Dict[str, Any],
        user_input: str
    ) -> str:
        """
        Generate a response by injecting context and calculations into the system prompt.
        Mock LLM response using f-strings.
        """
        
        # Format context data as readable JSON
        context_str = json.dumps(context_data, indent=2)
        metrics_str = json.dumps(calculations.get("metrics", {}), indent=2)
        
        # Build the response using the system prompt as a template
        response = f"""{system_prompt}

---
**ANALYSIS BASED ON PROVIDED DATA:**

**User Query:** {user_input}

**Focus Area:** {focus}

**Context Data:**
```json
{context_str}
```

**Calculated Metrics:**
```json
{metrics_str}
```

---
**AGENT RESPONSE:**

"""
        
        # Generate focus-specific response
        if focus == "Sales":
            metrics = calculations.get("metrics", {})
            response += f"""Based on the sales data provided:

1. **Revenue Performance:** The average quarterly revenue is ${metrics.get('avg_quarterly_revenue', 0):,.0f}, with a growth rate of {metrics.get('revenue_growth_rate', 0):.1f}% in the most recent quarter.

2. **Sales Effectiveness:** The current win rate is {metrics.get('win_rate', 0):.1f}%, indicating {'strong' if metrics.get('win_rate', 0) > 70 else 'moderate' if metrics.get('win_rate', 0) > 50 else 'concerning'} sales conversion performance.

3. **Pipeline Health:** Pipeline per rep is ${metrics.get('pipeline_per_rep', 0):,.0f}, with overall status: **{metrics.get('pipeline_health_status', 'Unknown')}**

4. **Recommendation:** {_get_sales_recommendation(metrics)}
"""
        
        elif focus == "Stock":
            metrics = calculations.get("metrics", {})
            response += f"""Based on the stock analysis:

1. **Price Position:** The stock is trading at {metrics.get('price_position', 0):.1f}% of its 52-week range, indicating {'near highs' if metrics.get('price_position', 0) > 80 else 'mid-range' if metrics.get('price_position', 0) > 30 else 'near lows'}.

2. **Valuation:** Current P/E ratio suggests the stock is **{metrics.get('valuation_status', 'Unknown')}**.

3. **Risk Assessment:** 
   - Risk Level: **{metrics.get('risk_level', 'Unknown')}**
   - Price vs Critical Level: {metrics.get('price_vs_critical', 0):.2f}x
   - Risk Alert: **{metrics.get('risk_alert', 'NORMAL')}**

4. **Investment Perspective:** {_get_stock_recommendation(metrics)}
"""
        
        else:  # General
            response += f"""I've analyzed your query with the available context:

**Key Information:**
- Focus Area: {focus}
- Data Points Available: {len(context_data)} metrics
- Calculated Insights: {len(calculations.get('metrics', {}))} derived metrics

**Response:** Based on the general context provided, here's my analysis of your query: "{user_input}"

The system has processed the available data and generated relevant insights. Please refer to the Live State Inspector on the right for detailed execution metrics and state information.
"""
        
        return response


def _get_sales_recommendation(metrics: Dict[str, float]) -> str:
    """Generate sales-specific recommendation."""
    if metrics.get("pipeline_health_status") == "Strong":
        return "Continue current sales strategy. Pipeline is healthy and growing. Focus on deal closure acceleration."
    elif metrics.get("pipeline_health_status") == "Moderate":
        return "Increase pipeline generation activities. Current pipeline supports moderate growth but needs strengthening."
    else:
        return "Urgent action required: Increase prospecting and pipeline generation. Current pipeline is insufficient for growth targets."


def _get_stock_recommendation(metrics: Dict[str, float]) -> str:
    """Generate stock-specific recommendation."""
    risk_alert = metrics.get("risk_alert", "NORMAL")
    valuation = metrics.get("valuation_status", "Unknown")
    
    if risk_alert == "CRITICAL":
        return "⚠️ CRITICAL: Consider protective measures or exit positions. Price has breached critical support levels."
    elif risk_alert == "WARNING":
        return "⚠️ WARNING: Monitor closely. Price approaching critical support. Review stop-loss levels."
    else:
        if valuation == "Undervalued":
            return "✅ Potential buying opportunity. Stock appears undervalued based on P/E ratio."
        elif valuation == "Overvalued":
            return "⚠️ Stock appears overvalued. Consider taking profits or waiting for better entry points."
        else:
            return "Stock is fairly valued. Monitor for technical signals before making trading decisions."


# ============================================================================
# SIDEBAR - CONFIGURATION INTERFACE
# ============================================================================

def render_sidebar():
    """Render the sidebar with configuration tabs."""
    
    st.sidebar.title("⚙️ Configuration")
    
    # Create tabs for different configuration sections
    config_tabs = st.sidebar.tabs(["📝 Prompts", "📊 Data", "🎚️ Parameters"])
    
    # TAB 1: Prompt Studio
    with config_tabs[0]:
        st.subheader("Prompt Studio")
        st.write("Edit system prompts for each focus area:")
        
        focus_areas = ["Sales", "Stock", "General"]
        for focus in focus_areas:
            with st.expander(f"📌 {focus} Prompt", expanded=False):
                current_prompt = st.session_state.system_prompts[focus]
                new_prompt = st.text_area(
                    f"System Prompt for {focus}:",
                    value=current_prompt,
                    height=150,
                    key=f"prompt_{focus}",
                    label_visibility="collapsed"
                )
                st.session_state.system_prompts[focus] = new_prompt
                
                if st.button(f"✅ Save {focus} Prompt", key=f"save_prompt_{focus}"):
                    st.success(f"✅ {focus} prompt updated!")
    
    # TAB 2: Data Simulator
    with config_tabs[1]:
        st.subheader("Data Simulator")
        st.write("View and edit mock JSON data:")
        
        data_focus = st.selectbox(
            "Select data source:",
            ["Sales", "Stock"],
            key="data_focus_select"
        )
        
        current_data = st.session_state.mock_data[data_focus]
        
        st.write(f"**Current {data_focus} Data:**")
        
        # Display as JSON editor
        edited_data = st.text_area(
            f"Edit {data_focus} JSON:",
            value=json.dumps(current_data, indent=2),
            height=250,
            key=f"data_editor_{data_focus}",
            label_visibility="collapsed"
        )
        
        try:
            parsed_data = json.loads(edited_data)
            st.session_state.mock_data[data_focus] = parsed_data
            st.success("✅ Data is valid JSON")
        except json.JSONDecodeError as e:
            st.error(f"❌ Invalid JSON: {str(e)}")
    
    # TAB 3: Tool Parameters
    with config_tabs[2]:
        st.subheader("Tool Parameters")
        st.write("Adjust calculation thresholds:")
        
        params = st.session_state.tool_parameters
        
        params["critical_stock_level"] = st.slider(
            "🎯 Critical Stock Level ($):",
            min_value=50.0,
            max_value=500.0,
            value=params["critical_stock_level"],
            step=10.0,
            help="Price level below which stock triggers critical alert"
        )
        
        params["sales_threshold_multiplier"] = st.slider(
            "📈 Sales Pipeline Multiplier:",
            min_value=0.5,
            max_value=3.0,
            value=params["sales_threshold_multiplier"],
            step=0.1,
            help="Multiplier for pipeline health assessment"
        )
        
        params["risk_tolerance"] = st.slider(
            "⚠️ Risk Tolerance:",
            min_value=0.1,
            max_value=1.0,
            value=params["risk_tolerance"],
            step=0.05,
            help="Overall risk tolerance for calculations"
        )
        
        st.success("✅ Parameters updated in real-time")


# ============================================================================
# MAIN AREA - CHAT PLAYGROUND
# ============================================================================

def render_chat_playground():
    """Render the main chat interface."""
    
    st.title("🤖 Agent Playground")
    st.write("Chat with the AI Agent and watch the state update in real-time.")
    
    # Display chat history
    chat_container = st.container()
    
    with chat_container:
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"], avatar="🧑" if message["role"] == "user" else "🤖"):
                st.markdown(message["content"])
    
    # Chat input
    user_input = st.chat_input("Type your message here...", key="chat_input")
    
    if user_input:
        # Add user message to history
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })
        
        # Process through agent pipeline
        with st.spinner("🔄 Agent processing..."):
            # Step 1: Router
            focus = AgentRouter.route(user_input)
            st.session_state.agent_state["last_focus"] = focus
            st.session_state.agent_state["last_router_output"] = focus
            
            # Step 2: Context Manager
            context_data = ContextManager.fetch_context(focus, st.session_state.mock_data)
            st.session_state.agent_state["last_context_data"] = context_data
            
            # Step 3: Calculation Tool
            calculations = CalculationTool.calculate(
                focus,
                context_data,
                st.session_state.tool_parameters
            )
            st.session_state.agent_state["last_calculations"] = calculations
            
            # Step 4: Responder
            system_prompt = st.session_state.system_prompts[focus]
            response = Responder.generate_response(
                focus,
                system_prompt,
                context_data,
                calculations,
                user_input
            )
            st.session_state.agent_state["last_response"] = response
            st.session_state.agent_state["execution_timestamp"] = datetime.now().isoformat()
            
            # Add agent response to history
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": response
            })
        
        # Rerun to display new messages
        st.rerun()


# ============================================================================
# RIGHT COLUMN - LIVE STATE INSPECTOR
# ============================================================================

def render_state_inspector():
    """Render the live state inspector panel."""
    
    st.subheader("🔍 Live State Inspector")
    st.write("Real-time agent execution state and metrics")
    
    agent_state = st.session_state.agent_state
    
    # Display state information in tabs
    state_tabs = st.tabs(["Execution", "Data", "Calculations", "Config"])
    
    # TAB 1: Execution State
    with state_tabs[0]:
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric(
                "Last Focus",
                agent_state.get("last_focus", "None"),
                delta=None
            )
        
        with col2:
            st.metric(
                "Status",
                "Active" if agent_state.get("execution_timestamp") else "Idle",
                delta=None
            )
        
        if agent_state.get("execution_timestamp"):
            st.info(f"⏱️ Last execution: {agent_state['execution_timestamp']}")
        
        # Router output
        if agent_state.get("last_router_output"):
            st.write("**Router Output:**")
            st.code(agent_state["last_router_output"], language="text")
    
    # TAB 2: Context Data
    with state_tabs[1]:
        if agent_state.get("last_context_data"):
            st.write("**Fetched Context Data:**")
            st.json(agent_state["last_context_data"])
        else:
            st.info("No context data available yet. Send a message to populate.")
    
    # TAB 3: Calculations
    with state_tabs[2]:
        if agent_state.get("last_calculations"):
            st.write("**Calculation Results:**")
            calculations = agent_state["last_calculations"]
            
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Focus:** {calculations.get('focus')}")
            
            with col2:
                st.write(f"**Metrics Count:** {len(calculations.get('metrics', {}))}")
            
            st.json(calculations.get("metrics", {}))
        else:
            st.info("No calculations available yet. Send a message to populate.")
    
    # TAB 4: Configuration
    with state_tabs[3]:
        st.write("**Current Tool Parameters:**")
        st.json(st.session_state.tool_parameters)
        
        st.write("**Active System Prompts:**")
        for focus, prompt in st.session_state.system_prompts.items():
            with st.expander(f"📌 {focus}", expanded=False):
                st.text(prompt[:200] + "..." if len(prompt) > 200 else prompt)


# ============================================================================
# MAIN APPLICATION LAYOUT
# ============================================================================

def main():
    """Main application entry point."""
    
    # Render sidebar
    render_sidebar()
    
    # Main layout with columns
    col_main, col_inspector = st.columns([2.5, 1.5])
    
    with col_main:
        render_chat_playground()
    
    with col_inspector:
        render_state_inspector()


if __name__ == "__main__":
    main()
