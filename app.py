import streamlit as st
import pandas as pd
import pickle
from datetime import date
# Load the model
with open("model/house_price.pkl", "rb") as f:
    model = pickle.load(f)
# Page title
st.title("House Price Prediction")
st.write("Enter a date to predict house price")
# User input
user_date = st.date_input("Select a Date", date(2020, 1, 1))
user_ordinal = user_date.toordinal()
if st.button("Predict"):
    input_data = pd.DataFrame([[user_ordinal]], columns=["date_ordinal"])
    prediction = model.predict(input_data)
    st.success(f"Predicted House Price: £{int(prediction[0])}")
