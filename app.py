import streamlit as st
import numpy as np
import pickle

# Load model and scaler
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.title("🫀 Heart Attack Risk Predictor")
st.write("This app predicts your risk of a heart attack and advises whether to visit a hospital.")

# Input fields
age = st.number_input("Age", 20, 100, 30)
sex = st.selectbox("Sex", ["Male", "Female"])
cp = st.selectbox("Chest Pain Type", [0, 1, 2, 3])
trestbps = st.number_input("Resting Blood Pressure", 80, 200, 120)
chol = st.number_input("Serum Cholestoral (mg/dl)", 100, 600, 200)
fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1])
restecg = st.selectbox("Resting ECG Results", [0, 1, 2])
thalach = st.number_input("Max Heart Rate Achieved", 60, 220, 150)
exang = st.selectbox("Exercise Induced Angina", [0, 1])
oldpeak = st.number_input("Oldpeak (ST depression)", 0.0, 6.0, 1.0)
slope = st.selectbox("Slope of Peak Exercise ST", [0, 1, 2])
ca = st.selectbox("Number of Major Vessels Colored", [0, 1, 2, 3])
thal = st.selectbox("Thalassemia", [0, 1, 2, 3])

# Convert sex to binary
sex = 1 if sex == "Male" else 0

# Create input array
input_data = np.array([[age, sex, cp, trestbps, chol, fbs, restecg,
                        thalach, exang, oldpeak, slope, ca, thal]])

# Scale and predict
input_scaled = scaler.transform(input_data)
prediction = model.predict_proba(input_scaled)[0][1]

# Output result
st.subheader("Prediction Result:")
if prediction > 0.85:
    st.error(f"🚨 High risk of heart attack ({prediction:.2f}). Visit the hospital immediately.")
elif prediction > 0.6:
    st.warning(f"⚠️ Moderate risk ({prediction:.2f}). Consider consulting a doctor.")
else:
    st.success(f"✅ Low risk ({prediction:.2f}). Keep maintaining a healthy lifestyle.")
