import streamlit as st
from database import get_tasks

def show_dashboard():
    st.title("Dashboard")
    tasks=get_tasks()
    quads=["Do","Schedule","Delegate","Eliminate"]
    cols=st.columns(2)
    for i,q in enumerate(quads):
        with cols[i%2]:
            st.subheader(q)
            st.dataframe(tasks[tasks["quadrant"]==q], use_container_width=True)