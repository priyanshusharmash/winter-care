
import streamlit as st

users = [
    {"name": "Aanya", "key": "aanya"},
    {"name": "Ankit", "key": "ankit"}
]

st.title("Choose your identity")

col1, col2 = st.columns(2, gap="large")

def checkInContainers(user):

    with st.container(
        border=True,
        height=220,
        vertical_alignment="center"
    ):
        st.subheader(
            user["name"],
            text_alignment="center"
        )

        st.caption(
            f"Continue as {user['name']}",
            text_alignment="center"
        )

        if st.button(
            "Select",
            key=user["key"],
            use_container_width=True,
            type="primary"
        ):
            st.session_state.user = user["key"]
            st.session_state.authenticated = True

            st.switch_page("pages/home.py")


with col1:
    checkInContainers(users[0])

with col2:
    checkInContainers(users[1])
