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

guardian_page = st.Page(
    "pages/guardian_page.py",
    title="Home"
)
care_recipient_page=st.Page(
    'pages/care_recipient_page.py',
    title="Home"
)
pg = st.navigation([login, guardian_page,care_recipient_page], position="hidden")

pg.run()
