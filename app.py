import joblib, pandas as pd, streamlit as st
from pathlib import Path

st.set_page_config(page_title="TECH TITANS - Breakdown Predictor", page_icon="🛠️", layout="wide")
path = Path(__file__).parent / "model" / "machine_model.joblib"
if not path.exists():
    st.error("Model not found. Run: py model/train_model.py"); st.stop()
bundle = joblib.load(path); model, feats = bundle["model"], bundle["features"]

st.title("🛠️ AI-Based Machine Breakdown Prediction")
st.caption("TECH TITANS prototype · trained on synthetic demo data, not real factory records")

with st.sidebar:
    st.header("Machine inputs")
    mid = st.text_input("Machine ID", "EX-014")
    hours = st.slider("Operating hours", 100, 5000, 1240)
    temp = st.slider("Temperature (°C)", 30.0, 110.0, 70.0)
    vib = st.slider("Vibration", 0.5, 10.0, 5.0)
    pres = st.slider("Pressure", 1.0, 10.0, 6.0)
    prev = st.slider("Previous breakdowns", 0, 5, 1)
    days = st.slider("Days since maintenance", 1, 200, 30)
    go = st.button("Predict demo risk", type="primary")

row = pd.DataFrame([[hours, temp, vib, pres, prev, days]], columns=feats)
if go:
    p = float(model.predict_proba(row)[0][1])
    level, tip = (("LOW", "Continue routine monitoring.") if p < 0.35 else
                  ("MEDIUM", "Schedule an inspection within the week.") if p < 0.65 else
                  ("HIGH", "Inspect immediately and plan maintenance."))
    c1, c2, c3 = st.columns(3)
    c1.metric("Machine", mid); c2.metric("Estimated risk", f"{p*100:.1f}%"); c3.metric("Category", level)
    st.progress(min(p, 1.0))
    {"LOW": st.success, "MEDIUM": st.warning, "HIGH": st.error}[level](f"Suggested next step: {tip}")
    st.subheader("Which factors matter most (model-wide)")
    imp = pd.Series(model.feature_importances_, index=feats).sort_values()
    st.bar_chart(imp)
    st.caption("This percentage is a demo estimate, not a verified real-world failure probability.")
else:
    st.info("Set values in the sidebar and click **Predict demo risk**.")
    st.dataframe(pd.read_csv(Path(__file__).parent / "dataset" / "machine_data.csv").head(10))
