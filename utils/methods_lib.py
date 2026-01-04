import os
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from dotenv import load_dotenv
from datetime import date

def read_daily_fitness():
    sql = text("""
        SELECT
            Id, Workout_Date,
            Category, Notes
        FROM dbo.daily_fitness
        ORDER BY workout_date DESC;
    """)
    with get_engine().connect() as conn:
        return pd.read_sql(sql, conn)

def upsert_daily_workout(workout_date, category, notes=None):
    """
    Inserts a new row for workout_date, or updates the existing one.
    """
    sql = text("""
        MERGE dbo.daily_fitness AS target
        USING (SELECT CAST(:workout_date AS DATE) AS Workout_Date) AS source
            ON target.Workout_Date = source.Workout_Date
        WHEN MATCHED THEN
            UPDATE SET
                Category = :category,
                Notes = :notes
        WHEN NOT MATCHED THEN
            INSERT (Workout_Date, Category, Notes)
            VALUES (CAST(:workout_date AS DATE), :category, :notes);
    """)

    params = {
        "workout_date": workout_date,
        "category": category,
        "notes": notes,
    }

    try:
        # Use begin() so the MERGE is committed automatically
        with get_engine().begin() as conn:
            conn.execute(sql, params)
    except: 
        raise 
