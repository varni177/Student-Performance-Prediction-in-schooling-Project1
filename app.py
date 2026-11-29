import streamlit as st
import sys
import os
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent

sys.path.append(str(PROJECT_DIR))

# Import prediction function from Backend.py
from Backend.Backend import predict_student

st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Performance Prediction")

st.write("Enter student details below.")

studytime = st.number_input(
    "Study Time",
    min_value=1,
    max_value=4,
    value=2
)

absences = st.number_input(
    "Absences",
    min_value=0,
    max_value=100,
    value=0
)

G1 = st.number_input(
    "First Period Grade (G1)",
    min_value=0,
    max_value=20,
    value=10
)

G2 = st.number_input(
    "Second Period Grade (G2)",
    min_value=0,
    max_value=20,
    value=10
)

if st.button("Predict Student Performance"):

    try:
        result = predict_student(
            studytime,
            absences,
            G1,
            G2
        )

        st.success("Prediction Successful!")

        st.subheader("Predicted Final Grade")

        st.metric(
            "Predicted Score (G3)",
            f"{result:.2f} / 20"
        )

    except Exception as e:
        st.error(f"Prediction failed: {e}")


