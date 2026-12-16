"""
style.py - one place for the look of the whole app (CSS).
Call apply_style() near the top of every page.
"""

import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* font */
html, body, [class*="css"], .stApp { font-family: 'Inter', sans-serif; }

/* page width and spacing */
.block-container { padding-top: 2.5rem; max-width: 1200px; }

/* titles */
h1 {
    color: #1f4e79;
    font-weight: 700;
    border-bottom: 3px solid #2b6cb0;
    padding-bottom: 0.4rem;
    margin-bottom: 1rem;
}
h2, h3 { color: #2b6cb0; font-weight: 600; }

/* hide the Streamlit footer and the Deploy button */
footer { visibility: hidden; }
.stAppDeployButton { display: none; }

/* metric cards: they lift a little when you hover */
[data-testid="stMetric"] {
    background-color: #f0f6fc;
    border: 1px solid #c9dcef;
    border-left: 6px solid #2b6cb0;
    border-radius: 12px;
    padding: 0.9rem 1.1rem;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 6px 14px rgba(43, 108, 176, 0.25);
}
[data-testid="stMetricLabel"] { color: #4a5568; font-weight: 500; }
[data-testid="stMetricValue"] { color: #1f4e79; font-weight: 700; }

/* sidebar */
[data-testid="stSidebar"] { border-right: 1px solid #c9dcef; }
[data-testid="stSidebarNav"] a { border-radius: 8px; transition: background-color 0.15s ease; }
[data-testid="stSidebarNav"] a:hover { background-color: #d5e5f5; }

/* buttons */
.stButton > button, [data-testid="stFormSubmitButton"] > button {
    background-color: #2b6cb0;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 0.45rem 1.4rem;
    font-weight: 600;
    transition: background-color 0.15s ease, transform 0.1s ease;
}
.stButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover {
    background-color: #1f4e79;
    color: white;
    transform: translateY(-1px);
}
.stButton > button:active, [data-testid="stFormSubmitButton"] > button:active {
    transform: translateY(1px);
}

/* forms look like cards */
[data-testid="stForm"] {
    background-color: #fafcff;
    border: 1px solid #c9dcef;
    border-radius: 14px;
    padding: 1.4rem;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

/* text boxes: rounded, and a blue glow when you click in them */
[data-baseweb="input"], [data-baseweb="select"] > div { border-radius: 8px; }
[data-baseweb="input"]:focus-within {
    border-color: #2b6cb0;
    box-shadow: 0 0 0 2px rgba(43, 108, 176, 0.25);
}

/* tabs */
[data-baseweb="tab"] { font-weight: 600; font-size: 1.05rem; }

/* tables */
[data-testid="stDataFrame"] {
    border: 1px solid #c9dcef;
    border-radius: 10px;
    overflow: hidden;
}

/* success, error and warning boxes */
[data-testid="stAlert"] { border-radius: 10px; }

/* a slim scrollbar */
::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-thumb { background: #a9c4e0; border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: #2b6cb0; }
</style>
"""


def apply_style():
    st.markdown(CSS, unsafe_allow_html=True)