import streamlit as st
from database import add_task, get_tasks
from utils import determine_quadrant

def show_tasks():
    st.title("Tasks")
    with st.form("task"):
        title=st.text_input("Title")
        desc=st.text_area("Description")
        due=str(st.date_input("Due Date"))
        urgency=st.slider("Urgency",1,10,5)
        importance=st.slider("Importance",1,10,5)
        if st.form_submit_button("Add"):
            q=determine_quadrant(urgency,importance)
            add_task(title,desc,due,urgency,importance,q,"Pending")
            st.success("Added")
    st.dataframe(get_tasks(), use_container_width=True)