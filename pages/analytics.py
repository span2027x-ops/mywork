import streamlit as st
import plotly.express as px
from database import get_tasks
def show_analytics():
    st.title("Analytics")
    tasks=get_tasks()
    if len(tasks)==0:
        st.warning("No tasks")
        return
    counts=tasks["quadrant"].value_counts().reset_index()
    counts.columns=["Quadrant","Count"]
    fig=px.pie(counts, names="Quadrant", values="Count")
    st.plotly_chart(fig, use_container_width=True)