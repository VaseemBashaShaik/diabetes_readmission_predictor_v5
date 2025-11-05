import streamlit as st
import json

st.title("📊 Model Analytics")

try:
    with open("models/model_info.json", "r") as f:
        info = json.load(f)
except Exception:
    st.error("❌ model_info.json not found in /models directory.")
    st.stop()

st.subheader("Model Performance Overview")

metrics = info.get("metrics", {})
st.write(f"**Model:** {info.get('model', 'N/A')}")
st.write(f"**Threshold:** {info.get('threshold', 'N/A')}")

col1, col2, col3 = st.columns(3)
col4, col5 = st.columns(2)

col1.metric("Accuracy", round(metrics.get("accuracy", 0), 3))
col2.metric("Precision", round(metrics.get("precision", 0), 3))
col3.metric("Recall", round(metrics.get("recall", 0), 3))
col4.metric("F1 Score", round(metrics.get("f1", 0), 3))
col5.metric("ROC-AUC", round(metrics.get("roc_auc", 0), 3))

st.info("Model trained using Gradient Boosting Classifier on hospital readmission data.")
