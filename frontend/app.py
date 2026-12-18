
import streamlit as st
from constants import APPLICATION_NAME

st.set_page_config(
    page_title=APPLICATION_NAME,
    page_icon="❄️",
    layout="wide"
)

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

login = st.Page(
    "pages/login.py",
    title="Login",
    default=True
)

home = st.Page(
    "pages/home.py",
    title="Home"
)
pg = st.navigation([login, home], position="hidden")

pg.run()
