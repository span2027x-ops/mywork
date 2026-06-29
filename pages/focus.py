import streamlit as st
from database import get_tasks
def show_focus():
    st.title("Focus Mode")
    tasks=get_tasks()
    st.dataframe(tasks[tasks["quadrant"].isin(["Do","Schedule"])].head(5), use_container_width=True)