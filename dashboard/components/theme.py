import streamlit as st

def apply_custom_theme():
    """
    Injects custom CSS to override Streamlit defaults and establish 
    a premium FinTech UI/UX (Dark Slate + Deep Emerald).
    """
    custom_css = """
    <style>
        /* Main Background and Typography */
        [data-testid="stAppViewContainer"] {
            background-color: #0F172A; /* Very Dark Slate */
            color: #F8FAFC; /* Off White */
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        /* Sidebar Configuration */
        [data-testid="stSidebar"] {
            background-color: #0B1120;
            border-right: 1px solid #1E293B;
        }
        
        /* Hide default Streamlit header and footer for a native app feel */
        header {visibility: hidden;}
        footer {visibility: hidden;}
        
        /* Premium Buttons */
        .stButton > button {
            background-color: #10B981; /* Deep Emerald */
            color: #FFFFFF;
            border-radius: 6px;
            border: none;
            padding: 0.5rem 1rem;
            font-weight: 600;
            transition: all 0.2s ease;
            width: 100%;
        }
        .stButton > button:hover {
            background-color: #059669;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        }
        
        /* Input Fields */
        .stTextInput > div > div > input, 
        .stNumberInput > div > div > input {
            background-color: #1E293B;
            color: #F8FAFC;
            border: 1px solid #334155;
            border-radius: 6px;
        }
        .stTextInput > div > div > input:focus, 
        .stNumberInput > div > div > input:focus {
            border-color: #10B981;
            box-shadow: 0 0 0 1px #10B981;
        }

        /* Multiselect */
        .stMultiSelect > div > div {
            background-color: #1E293B !important;
            color: #F8FAFC !important;
            border: 1px solid #334155 !important;
            border-radius: 6px;
        }

        .stMultiSelect label {
            color: #F8FAFC !important;
            font-weight: 600;
        }

        .stMultiSelect svg {
            color: #F8FAFC !important;
        }

        /* Metric Cards */
        [data-testid="stMetric"] {
            background-color: #1E293B;
            border: 1px solid #334155;
            border-radius: 8px;
            padding: 1rem;
            box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
        }
        [data-testid="stMetricValue"] {
            font-size: 1.875rem;
            font-weight: 700;
            color: #F8FAFC;
        }
        [data-testid="stMetricLabel"] {
            color: #94A3B8;
            font-weight: 500;
            font-size: 0.875rem;
        }

        /* DataFrames / Tables */
        [data-testid="stDataFrame"] {
            border: 1px solid #334155;
            border-radius: 8px;
            overflow: hidden;
        }
        
        /* Subheaders */
        h3 {
            color: #E2E8F0;
            font-size: 1.25rem !important;
            font-weight: 600 !important;
            margin-bottom: 1rem !important;
            margin-top: 2rem !important;
            border-bottom: 1px solid #1E293B;
            padding-bottom: 0.5rem;
        }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)