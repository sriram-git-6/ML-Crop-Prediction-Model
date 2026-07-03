import streamlit as st
import joblib
import pandas as pd
from datetime import datetime

# Load model files
model = joblib.load("crop_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")

# Page Title
st.title("AI Farming Assistant")
st.write("Enter soil and weather details")

# User Inputs
N = st.number_input("Nitrogen (N)", value=0)
P = st.number_input("Phosphorus (P)", value=0)
K = st.number_input("Potassium (K)", value=0)

temperature = st.number_input("Temperature", value=0.0)
humidity = st.number_input("Humidity", value=0.0)
ph = st.number_input("pH", value=0.0)
rainfall = st.number_input("Rainfall", value=0.0)

farmer_name = st.text_input("Farmer Name")

# Predict Button                                                                                                                                                                                     
if st.button("Recommend Crop"):

    data = [[
        N,
        P,
        K,
        temperature,
        humidity,
        ph,
        rainfall
    ]]

    # Prediction
    prediction = model.predict(data)

    st.write("Prediction:", prediction)

    # Convert number back to crop name
    crop = label_encoder.inverse_transform(prediction)

    st.write("After Label Encoder:", crop)

    st.success(f"Recommended Crop: {crop[0]}")

    # AI Assistant Tips
    if rainfall < 50:
        st.warning("Low rainfall detected. Irrigation is recommended.")

    if ph < 5.5:
        st.warning("Soil is acidic. Consider adding lime.")

    # Save cultivation record
    record = pd.DataFrame({
        "Farmer": [farmer_name],
        "Crop": [crop[0]],
        "Date": [datetime.now()]
    })

    try:
        old_records = pd.read_csv("records.csv")
        record = pd.concat([old_records, record], ignore_index=True)
    except:
        pass

    record.to_csv("records.csv", index=False)