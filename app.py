"""Yodhav Smart Dual-Mode Safety System — Streamlit website entry point.

Run with:  streamlit run app.py
"""

import streamlit as st

import ui
from views import emergency, guardian, overview, pilot, reporting, safety

st.set_page_config(
    page_title="Yodhav · Smart Dual-Mode Safety System",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

ui.inject_css()
st.session_state.setdefault("nav", ui.PAGES[0])

page = ui.sidebar()

ROUTES = {
    "Overview": overview.render,
    "Emergency Mode": emergency.render,
    "Guardian Mode": guardian.render,
    "Reporting Mode": reporting.render,
    "Safety & Privacy": safety.render,
    "Pilot Plan": pilot.render,
}

ROUTES.get(page, overview.render)()
ui.footer()
