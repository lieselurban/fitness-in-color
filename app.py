import os
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from dotenv import load_dotenv
from datetime import date

load_dotenv()

# ---- Streamlit UI ----
st.title("Fitness in Color")

@st.cache_resource
def get_engine():
    connection_url = URL.create(
        "mssql+pyodbc",
        username=os.getenv("AZURE_SQL_USERNAME"),
        password=os.getenv("AZURE_SQL_PASSWORD"),
        host=os.getenv("AZURE_SQL_SERVER"),
        database=os.getenv("AZURE_SQL_DATABASE"),
        query={
            "driver": os.getenv("AZURE_SQL_DRIVER", "ODBC Driver 18 for SQL Server"),
            "Encrypt": "yes",
            "TrustServerCertificate": "no",
        },
    )
    return create_engine(connection_url, future=True, pool_pre_ping=True)

# def read_daily_fitness():
#     sql = text("""
#         SELECT
#             Id, Workout_Date,
#             Category, Notes
#         FROM dbo.daily_fitness
#         ORDER BY workout_date DESC;
#     """)
#     with get_engine().connect() as conn:
#         return pd.read_sql(sql, conn)
    
# # st.dataframe(read_daily_fitness())

# def upsert_daily_workout(workout_date, category, notes=None):
#     """
#     Inserts a new row for workout_date, or updates the existing one.
#     """
#     sql = text("""
#         MERGE dbo.daily_fitness AS target
#         USING (SELECT CAST(:workout_date AS DATE) AS Workout_Date) AS source
#             ON target.Workout_Date = source.Workout_Date
#         WHEN MATCHED THEN
#             UPDATE SET
#                 Category = :category,
#                 Notes = :notes
#         WHEN NOT MATCHED THEN
#             INSERT (Workout_Date, Category, Notes)
#             VALUES (CAST(:workout_date AS DATE), :category, :notes);
#     """)

#     params = {
#         "workout_date": workout_date,
#         "category": category,
#         "notes": notes,
#     }

#     # Use begin() so the MERGE is committed automatically
#     with get_engine().begin() as conn:
#         conn.execute(sql, params)

# CATEGORY_OPTIONS = ["Gym", "Running", "Pickleball", "Hiking", "Walk (30+ Minutes)", "Misc."]

# with st.form("log_workout_form_2", clear_on_submit=True):
#     st.subheader("Log a workout")
#     workout_date = st.date_input("Date", value=date.today())
#     category = st.selectbox("Primary workout category", CATEGORY_OPTIONS)
#     notes = st.text_input("Notes (optional)")

#     submitted = st.form_submit_button("Save workout")

#     if submitted:
#         try:
#             upsert_daily_workout(workout_date, category, notes if notes else None)
#             st.success(f"Saved: {workout_date} → {category}")
#             st.rerun()
#         except Exception as e:
#             st.error(f"Failed to save workout: {e}")

# st.subheader("Logged workouts")
# st.dataframe(read_daily_fitness(), use_container_width=True)

