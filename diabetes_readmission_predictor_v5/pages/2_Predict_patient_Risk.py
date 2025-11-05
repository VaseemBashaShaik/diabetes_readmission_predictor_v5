import streamlit as st
import joblib
import pandas as pd
import numpy as np
import json

st.title("🩺 Predict Patient Readmission Risk")

# Load model and preprocessor safely
try:
    model = joblib.load("models/gb_model.joblib")
    preprocessor = joblib.load("models/preprocessor.joblib")
    with open("models/model_info.json", "r") as f:
        model_info = json.load(f)
    threshold = model_info.get("threshold", 0.45)
except Exception:
    st.error("❌ Model files not found or invalid. Please check the /models folder.")
    st.stop()

st.subheader("Enter Patient Details")

# Input form
with st.form("prediction_form"):
    col1, col2, col3 = st.columns(3)
    with col1:
        race = st.selectbox("Race", ["Caucasian", "AfricanAmerican", "Asian", "Hispanic", "Other"])
        gender = st.selectbox("Gender", ["Female", "Male"])
        age_group = st.selectbox("Age Group", ["Young", "Middle", "Elderly"])
        time_in_hospital = st.number_input("Time in Hospital (days)", 1, 20, 4)
    with col2:
        num_lab_procedures = st.number_input("Number of Lab Procedures", 1, 150, 38)
        num_medications = st.number_input("Number of Medications", 1, 100, 12)
        number_outpatient = st.number_input("Outpatient Visits", 0, 20, 0)
        number_emergency = st.number_input("Emergency Visits", 0, 10, 0)
    with col3:
        number_inpatient = st.number_input("Inpatient Visits", 0, 10, 1)
        admission_type_id = st.selectbox("Admission Type ID", [1, 2, 3, 4, 5, 6, 7, 8])
        discharge_disposition_id = st.selectbox("Discharge Disposition ID", [1, 2, 3, 4, 5, 6, 7, 8])
        admission_source_id = st.selectbox("Admission Source ID", [1, 2, 3, 4, 5, 6, 7, 8])

    submitted = st.form_submit_button("🔍 Predict")

if submitted:
    total_visits = number_outpatient + number_emergency + number_inpatient
    input_data = {
        "race": race,
        "gender": gender,
        "age_group": age_group,
        "time_in_hospital": time_in_hospital,
        "num_lab_procedures": num_lab_procedures,
        "num_medications": num_medications,
        "number_outpatient": number_outpatient,
        "number_emergency": number_emergency,
        "number_inpatient": number_inpatient,
        "total_visits": total_visits,
        "admission_type_id": admission_type_id,
        "discharge_disposition_id": discharge_disposition_id,
        "admission_source_id": admission_source_id
    }

    df = pd.DataFrame([input_data])
    X = preprocessor.transform(df)
    prob = model.predict_proba(X)[0, 1]
    pred = int(prob >= threshold)

    st.write("---")
    st.metric("Readmission Probability", f"{prob:.2%}")
    if pred == 1:
        st.error("⚠️ High Risk of Readmission (<30 days). Extra monitoring recommended.")
    else:
        st.success("✅ Low Risk of Readmission.")
