import streamlit as st
import pandas as pd

if not st.session_state.get("authenticated", False):
    st.switch_page("pages/login.py")

st.title("Welcome to WinterCare ❄️")

user = st.session_state.user
data = {
    "Time": [
        "06:00", "08:00", "10:00", "12:00",
        "14:00", "16:00", "18:00", "20:00",
        "22:00"
    ],
    "Temperature": [
        18.5, 20.2, 23.8, 27.5,
        30.2, 29.1, 26.4, 23.5,
        21.0
    ]
}

st.success(f"Welcome, {user.capitalize()}!")

df = pd.DataFrame(data=data)
st.line_chart(
    data=data,
    x="Time",
    y = "Temperature",
    x_label="Time",
    y_label="Temperature (*C)"
)

if st.button("Logout"):
    st.session_state.authenticated = False
    st.session_state.pop("user", None)

    st.switch_page("pages/login.py")

