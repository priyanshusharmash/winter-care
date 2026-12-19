import streamlit as st
from constants import APPLICATION_NAME
from components.survey_page import surveyContainer
from data.Repository import get_survey
from data.Repository import get_temperature

if not st.session_state.get("authenticated", False):
    st.switch_page("pages/login.py")
user = st.session_state.user

if "temperature" not in st.session_state:
    st.session_state.temperature = get_temperature()

st.set_page_config(
    page_title=APPLICATION_NAME,
    page_icon=":material/favorite:",
    layout="wide"
)

defaults = {
    "survey_started": False,
    "survey_submitted": False,
    "question_index": 0,
    "survey_answers": {}
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


if "survey_started" not in st.session_state:
    st.session_state.survey_started = False



user = st.session_state.get("user")

if user is None:
    st.warning("Please select your identity to continue.")
    st.stop()



st.title(
    f"Welcome to {APPLICATION_NAME}",
    anchor=False
)

st.success(
    f"Welcome, {user.name}!",
    icon=":material/waving_hand:"
)

st.markdown(
    "**Help your loved ones understand your health and well-being.**"
)

st.space("small")


left, right = st.columns(
    [1, 2],
    gap="medium",
    wrap=True,
    vertical_alignment="top"
)



with left:

    
    st.metric(
        label="Today's Temperature",
        icon=":material/thermostat:",
        value=f"{st.session_state.temperature} °C",
        border=True,
        width="stretch"
    )

    st.space("small")

   
    with st.container(
        border=True,
        width="stretch"
    ):
        st.subheader(
            "Daily Motivation",
            icon=":material/format_quote:"
        )

        st.markdown(
            "*Every small step towards better health matters.*"
        )



with right:

   
    with st.container(
        border=True,
        width="stretch",
        horizontal_alignment="center"
    ):

        st.subheader(
            "Today's Check-in",
            text_alignment="center",
            icon=":material/assignment:"
        )

        st.markdown(
            "Take a short health survey to share "
            "how you're feeling today.",
            text_alignment="center"
        )

        if not st.session_state.survey_started:

           st.button(
            "Start Survey",
            type="primary",
            icon=":material/arrow_forward:",
            icon_position="right",
            width="stretch",
            disabled=st.session_state.survey_submitted,
            on_click=lambda: setattr(
                st.session_state,
                "survey_started",
                True
                )
            )
        
        else:
            if st.session_state.survey_submitted:
                st.success(
                "Your health check-in is completed!",
                icon=":material/check_circle:"
                )
            else:
                st.info(
                "Your health check-in is in progress.",
                icon=":material/info:"
                )

  
    if "questions" not in st.session_state:
        st.session_state.questions = None

    if st.session_state.survey_started:

        if st.session_state.questions is None:
            try:
                st.session_state.questions = get_survey()

            except Exception as e:
                st.error(str(e))

        if st.session_state.questions is not None:
            surveyContainer(st.session_state.questions)