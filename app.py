import streamlit as st
import joblib
import pandas as pd

# Page config
st.set_page_config(page_title="Car Price Predictor", layout="wide")

# Load model
model = joblib.load('../car_price_model.joblib')
preprocessor = joblib.load('../preprocessor.joblib')

# Derive dropdown values from the preprocessor metadata
try:
    cat_transformer = preprocessor.named_transformers_['cat']
    categories = cat_transformer.categories_

    seller_types = sorted(categories[0].tolist())
    fuel_types = sorted(categories[1].tolist())
    transmission_types = sorted(categories[2].tolist())
    car_names = sorted(categories[3].tolist())
except Exception as exc:
    st.error("Unable to load dropdown options from preprocessor.joblib. Check that the preprocessor file is valid.")
    st.stop()

# Title
st.title("🚗 Car Resale Price Predictor")
st.info("Note: The app uses the saved preprocessor metadata for available model options.")

# Create 2 columns
col1, col2 = st.columns(2)

# LEFT SIDE
with col1:
    st.subheader("Basic Details")
    
    car_name = st.selectbox("Car Name", car_names)
    vehicle_age = st.number_input("Vehicle Age (years)", 0, 20, 5)
    km_driven = st.number_input("KM Driven", 0, 1000000, 50000)
    seller_type = st.selectbox("Seller Type", seller_types)
    fuel_type = st.selectbox("Fuel Type", fuel_types)

# RIGHT SIDE
with col2:
    st.subheader("Car Specifications")
    
    transmission = st.selectbox("Transmission", transmission_types)
    mileage = st.number_input("Mileage (km/l)", 10.0, 40.0, 20.0)
    engine = st.number_input("Engine (CC)", 500, 5000, 1200)
    max_power = st.number_input("Max Power (bhp)", 20.0, 500.0, 80.0)
    seats = st.number_input("Seats", 2, 12, 5)

# Create input dataframe
input_data = pd.DataFrame({
    'car_name': [car_name],
    'vehicle_age': [vehicle_age],
    'km_driven': [km_driven],
    'seller_type': [seller_type],
    'fuel_type': [fuel_type],
    'transmission_type': [transmission],
    'mileage': [round(mileage, 1)],
    'engine': [int(engine)],
    'max_power': [round(max_power, 1)],
    'seats': [seats]
})

# Predict button
st.markdown("---")
if st.button("🔮 Predict Price"):
    try:
        input_transformed = preprocessor.transform(input_data)
        prediction = model.predict(input_transformed)[0]

        st.success(f"💰 Predicted Price: ₹{prediction:,.0f}")

        st.subheader("Input Data")
        st.dataframe(input_data)

    except Exception as e:
        st.error(f"Error: {e}")