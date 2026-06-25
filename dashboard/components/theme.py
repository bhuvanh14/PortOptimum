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
            background-color: #10B981 !important; /* Deep Emerald */
            color: #FFFFFF !important;
            border-radius: 6px;
            border: none;
            padding: 0.5rem 1rem;
            font-weight: 600;
            transition: all 0.2s ease;
            width: 100%;
        }
        .stButton > button:hover {
            background-color: #059669 !important;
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

        /* Subheaders */
        h3 {
            color: #E2E8F0;
            font-size: 1.15rem !important;
            font-weight: 600 !important;
            margin-bottom: 0.5rem !important;
            padding-bottom: 0.25rem;
        }
        
        /* Streamlit Tabs Styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 10px;
        }
        .stTabs [data-baseweb="tab"] {
            background-color: transparent !important;
            color: #94A3B8 !important;
            border-radius: 4px 4px 0 0;
            padding-top: 0.5rem;
            padding-bottom: 0.5rem;
            font-weight: 500;
        }
        .stTabs [aria-selected="true"] {
            color: #10B981 !important;
            border-bottom-color: #10B981 !important;
        }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)