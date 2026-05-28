import streamlit as st
import pandas as pd

# Import modules from the project
from modules.uploader import load_data
from modules.cleaner import auto_clean_data
from modules.eda import show_eda
from modules.dashboard import show_dashboard
from modules.insights import generate_ai_insights
from modules.profiler import generate_profile
from modules.model_wizard import run_model_wizard

# Page configuration with dark theme toggle
st.set_page_config(page_title="AutoDataAI Pro", layout="wide")

# Theme toggle (stored in session state)
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

st.sidebar.title("⚙️ Settings")
st.session_state.dark_mode = st.sidebar.checkbox("Dark mode", value=st.session_state.dark_mode)

# Apply custom CSS for dark mode
if st.session_state.dark_mode:
    st.markdown("""
    <style>
    body {background-color: #0e1117; color: #f0f2f5;}
    .css-1d391kg {background-color: #1e2228;}
    </style>
    """, unsafe_allow_html=True)

# File uploader
uploaded_file = st.sidebar.file_uploader("Upload CSV or Excel", type=["csv", "xlsx"])

if uploaded_file:
    try:
        df = load_data(uploaded_file)
        st.success(f"Loaded file with shape {df.shape}")

        # Tabs for functionality
        tab_eda, tab_clean, tab_dashboard, tab_insights, tab_profile, tab_model = st.tabs([
            "🔍 EDA",
            "🧹 Cleaning",
            "📊 Dashboard",
            "🧠 AI Insights",
            "📈 Profiling",
            "🤖 Model Wizard"
        ])

        with tab_eda:
            st.header("Data Preview & EDA")
            st.dataframe(df.head())
            show_eda(df)

        with tab_clean:
            st.header("Automated Cleaning")
            if st.button("Run Auto‑Clean"):
                cleaned_df, report = auto_clean_data(df)
                st.success("Cleaning completed")
                st.json(report)
                st.dataframe(cleaned_df.head())
                csv = cleaned_df.to_csv(index=False).encode('utf-8')
                st.download_button("Download Cleaned CSV", csv, "cleaned_data.csv", "text/csv")

        with tab_dashboard:
            st.header("Interactive Dashboard")
            show_dashboard(df)

        with tab_insights:
            st.header("AI Insights")
            generate_ai_insights(df)

        with tab_profile:
            st.header("Data Profiling")
            html = generate_profile(df)
            st.components.v1.html(html, height=800, scrolling=True)

        with tab_model:
            st.header("Model Suggestion Wizard")
            run_model_wizard(df)

    except Exception as e:
        st.error(f"Error: {e}")
else:
    st.info("Upload a dataset to begin.")
