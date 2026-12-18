import streamlit as st
from components.User import User,UserType
from constants import USERS

st.title("Choose your identity")

col1, col2 = st.columns(2, gap="large")

def checkInContainers(user):

    with st.container(
        border=True,
        height=220,
        vertical_alignment="center"
    ):
        st.subheader(
            user.name,
            text_alignment="center"
        )

        st.caption(
            f"Continue as {user.name}",
            text_alignment="center"
        )

        if st.button(
            "Select",
            key=user,
            use_container_width=True,
            type="primary"
        ):
            st.session_state.user = user
            st.session_state.authenticated = True
            if user.type == UserType.Guardian:
                st.switch_page("pages/guardian_page.py")
            else: st.switch_page('pages/care_recipient_page.py')


with col1:
    checkInContainers(USERS[0])

with col2:
    checkInContainers(USERS[1])
