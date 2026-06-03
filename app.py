import streamlit as st
import pandas as pd
import joblib
import numpy as np

# 1. Load the trained model we created earlier
model = joblib.load("crop_model.pkl")

# 2. Set up the web page title and description
st.set_page_config(page_title="Smart Crop Recommender", page_icon="🌱", layout="centered")

st.title("🌱 Smart Crop Recommendation System")
st.write("Input the soil and weather conditions below, and our AI model will suggest the best crop to cultivate.")

st.markdown("---")

# 3. Create input fields for the user (using columns for a clean look)
col1, col2 = st.columns(2)

with col1:
    n = st.number_input("Nitrogen (N) content in soil", min_value=0, max_value=150, value=50)
    p = st.number_input("Phosphorus (P) content in soil", min_value=0, max_value=150, value=50)
    k = st.number_input("Potassium (K) content in soil", min_value=0, max_value=150, value=50)
    ph = st.number_input("pH level of the soil (0.0 - 14.0)", min_value=0.0, max_value=14.0, value=6.5, step=0.1)

with col2:
    temp = st.number_input("Temperature in °C", min_value=0.0, max_value=50.0, value=25.0, step=0.1)
    humidity = st.number_input("Relative Humidity (%)", min_value=0.0, max_value=100.0, value=70.0, step=0.1)
    rainfall = st.number_input("Rainfall in mm", min_value=0.0, max_value=300.0, value=100.0, step=0.1)

st.markdown("---")

# 4. Predict button and output logic
if st.button("Predict Best Crop", type="primary"):
    # Arrange the inputs into the same format the model expects
    input_data = np.array([[n, p, k, temp, humidity, ph, rainfall]])
    
    # Make the prediction
    prediction = model.predict(input_data)
    best_crop = prediction[0]
    
    # Display the result beautifully
    st.balloons()
    st.success(f"🎉 The most suitable crop for these conditions is: **{best_crop.upper()}**")