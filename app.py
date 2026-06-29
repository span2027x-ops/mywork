import streamlit as st
from database import init_db
from pages.dashboard import show_dashboard
from pages.tasks import show_tasks
from pages.focus import show_focus
from pages.analytics import show_analytics

st.set_page_config(page_title="QuadrantFlow", layout="wide")
init_db()

st.sidebar.title("QuadrantFlow")
page = st.sidebar.radio("Navigation", ["Dashboard","Tasks","Focus Mode","Analytics"])

if page=="Dashboard":
    show_dashboard()
elif page=="Tasks":
    show_tasks()
elif page=="Focus Mode":
    show_focus()
else:
    show_analytics()