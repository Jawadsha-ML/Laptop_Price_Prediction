import streamlit as st
import joblib
import pandas as pd

# Load trained model
model = joblib.load("Laptop_Price_Model.joblib")

st.title("💻 Laptop Price Prediction")
st.write("Enter Laptop Details")
# Brand Selection
brand = st.selectbox(
    "Select Brand",
    ["Acer", "Asus", "Dell", "HP", "Lenovo", "MSI"]
)

# Processor Selection
processor = st.selectbox(
    "Select Processor",
    ["i3", "i5", "i7", "i9"]
)

# Numeric Inputs
ram = st.number_input("RAM (GB)", min_value=2, max_value=64, step=2)
ssd = st.number_input("SSD (GB)", min_value=128, max_value=2048, step=128)
age = st.number_input("Age (Years)", min_value=0, max_value=10, step=1)
# Predict Button
if st.button("Predict Price"):

    # Create input dictionary
    input_data = {
        "RAM_GB": ram,
        "SSD_GB": ssd,
        "Age_Years": age,
        "Brand_Asus": 0,
        "Brand_Dell": 0,
        "Brand_HP": 0,
        "Brand_Lenovo": 0,
        "Brand_MSI": 0,
        "Processor_i5": 0,
        "Processor_i7": 0,
        "Processor_i9": 0
    }

    # Brand Encoding
    if brand == "Asus":
        input_data["Brand_Asus"] = 1
    elif brand == "Dell":
        input_data["Brand_Dell"] = 1
    elif brand == "HP":
        input_data["Brand_HP"] = 1
    elif brand == "Lenovo":
        input_data["Brand_Lenovo"] = 1
    elif brand == "MSI":
        input_data["Brand_MSI"] = 1
    # Acer = all zeros (drop_first)

    # Processor Encoding
    if processor == "i5":
        input_data["Processor_i5"] = 1
    elif processor == "i7":
        input_data["Processor_i7"] = 1
    elif processor == "i9":
        input_data["Processor_i9"] = 1
    # i3 = all zeros (drop_first)

    # Convert to DataFrame
    input_df = pd.DataFrame([input_data])

    # Prediction
    prediction = model.predict(input_df)

    st.success(f"💰 Estimated Laptop Price: Rs. {prediction[0]:,.0f}")