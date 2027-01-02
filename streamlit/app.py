import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # the stock_screener folder
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


import streamlit as st

page = st.navigation(
    [
        st.Page('pages/universe.py', title = 'Stock Universe'),
        st.Page('pages/fundamentals.py', title = 'Fundamentals')
    ]
)
page.run()
    
    