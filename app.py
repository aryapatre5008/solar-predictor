import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Solar Power Predictor", page_icon="☀️")
model = joblib.load("solar_model.pkl")

st.title("☀️ Solar Power Predictor")
st.write("Enter the weather conditions to predict the solar plant's power output.")

irr = st.slider("Sunlight (Irradiation)", 0.0, 1.2, 0.6, 0.01)
amb = st.slider("Ambient temperature (°C)", 15.0, 40.0, 28.0)
mod = st.slider("Module temperature (°C)", 15.0, 70.0, 40.0)
hour = st.slider("Hour of the day", 6, 18, 12)

X = pd.DataFrame([[irr, amb, mod, hour]],
                 columns=["IRRADIATION", "AMBIENT_TEMPERATURE",
                          "MODULE_TEMPERATURE", "HOUR"])
power = model.predict(X)[0]

st.metric("Predicted power output", f"{power:,.0f} kW")
st.progress(min(max(power / 30000, 0.0), 1.0))

if power < 5000:
    st.error("⚠️ Low output expected. Switch to battery or backup generator.")
elif power < 15000:
    st.warning("🔋 Moderate output. Monitor the grid and keep the battery ready.")
else:
    st.success("✅ High output. Solar can supply the grid. Charge the batteries.")
