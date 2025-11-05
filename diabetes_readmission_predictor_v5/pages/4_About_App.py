import streamlit as st

st.title("ℹ️ About This App")

st.markdown("""
### Diabetes Readmission Predictor

This web app uses **Machine Learning (Gradient Boosting Classifier)** to estimate whether a diabetic patient
is likely to be readmitted to the hospital within 30 days after discharge.

#### 🧠 Core Technologies
- Python 3.x  
- Streamlit for interactive UI  
- scikit-learn for model training  
- joblib for model persistence  
- pandas & numpy for data processing  

#### 🏥 Real-World Goal
Hospital readmissions are costly and stressful.  
By predicting early which patients are at higher risk, healthcare providers can take preventive actions,
reduce unnecessary readmissions, and improve patient outcomes.

#### 👨‍💻 Developed By
AI-based health analytics project inspired by Microsoft’s diabetic patient dataset and early-readmission research.
""")
