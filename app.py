import streamlit as st

st.title("my age and city app")
age = st.slider("Enter your age:", 1,100)
city = st.selectbox("Select your city:", ["Mumbai", "Delhi", "Bangalore", "Chennai"]) 
if st.button("show details"):
    st.write(f"You are {age} years old and you live in {city}.")