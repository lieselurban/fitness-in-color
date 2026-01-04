import streamlit as st
from utils.methods_lib import * 

CATEGORY_OPTIONS = ["Gym", "Running", "Pickleball", "Hiking", "Walk (30+ Minutes)", "Misc."]

with st.form("log_workout_form", clear_on_submit=True):
    st.subheader("Log a workout")
    workout_date = st.date_input("Date", value=date.today())
    category = st.selectbox("Primary workout category", CATEGORY_OPTIONS)
    notes = st.text_input("Notes (optional)")

    submitted = st.form_submit_button("Save workout")

    if submitted:
        try:
            upsert_daily_workout(workout_date, category, notes if notes else None)
            st.success(f"Saved: {workout_date} → {category}")
            st.rerun()
        except Exception as e:
            st.error(f"Failed to save workout: {e}")