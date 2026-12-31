import streamlit as st

page = st.navigation(
    [
        st.Page('pages/universe.py', title = 'Stock Universe'),
        st.Page('pages/fundamentals.py', title = 'Fundamentals')
    ]
)
page.run()
    
    