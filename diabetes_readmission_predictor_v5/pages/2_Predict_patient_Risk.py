import streamlit as st
import joblib
import pandas as pd
import numpy as np
import json
import os

st.title("🩺 Predict Patient Readmission Risk")

# --- Resolve paths safely ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "..", "models")

MODEL_PATH = os.path.join(MODEL_DIR, "gb_model.joblib")
PREPROCESSOR_PATH = os.path.join(MODEL_DIR, "preprocessor.joblib")
INFO_PATH = os.path.join(MODEL_DIR, "model_info.json")

# --- Load model and preprocessor safely ---
try:
    model = joblib.load(MODEL_PATH)
    preprocessor = joblib.load(PREPROCESSOR_PATH)
    with open(INFO_PATH, "r") as f:
        model_info = json.load(f)
    threshold = model_info.get("threshold", 0.45)
except Exception as e:
    st.error(f"❌ Model files not found or invalid. Please check the /models folder.\n\n**Error:** {e}")
    st.stop()
