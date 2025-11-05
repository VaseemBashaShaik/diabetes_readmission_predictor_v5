import streamlit as st

st.title("🏠 Home Dashboard")

st.markdown("""
### Welcome to the Diabetes Readmission Predictor

This AI-driven app predicts the likelihood of a diabetic patient being **readmitted within 30 days** of discharge.  
The model is based on a Gradient Boosting Classifier trained on the **U.S. hospital readmission dataset**.

#### 🔍 Features
- Real-time risk prediction using patient details  
- Interactive and user-friendly web interface  
- Insightful model analytics with accuracy and ROC-AUC scores  
- Reliable and clinically meaningful results

Use the sidebar to navigate between sections.
""")

st.success("Start by selecting **'Predict Patient Risk'** from the sidebar.")
