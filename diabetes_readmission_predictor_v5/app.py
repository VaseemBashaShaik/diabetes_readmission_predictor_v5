import streamlit as st

st.set_page_config(
    page_title="Diabetes Readmission Predictor",
    page_icon="🩺",
    layout="wide",
)

st.title("🏥 Diabetes Readmission Prediction App")

st.markdown("""
Welcome to the **Diabetes Readmission Predictor**,  
a machine learning–powered tool that helps identify patients at risk of being readmitted within 30 days of discharge.

Use the sidebar to:
- 🏠 View the Home Dashboard  
- 🩺 Predict Patient Readmission Risk  
- 📊 Explore Model Analytics  
- ℹ️ Learn About This App
""")

st.info("👉 Use the sidebar on the left to get started.")
