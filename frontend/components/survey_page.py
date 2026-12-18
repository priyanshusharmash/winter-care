import streamlit as st
from collections.abc import Callable
from components.Question import Question


def nextQuestion():
    st.session_state.question_index += 1


def previousQuestion():
    st.session_state.question_index -= 1


def submitSurvey():
    st.session_state.survey_submitted = True


def questionCard(
    question: Question,
    first: bool,
    last: bool,
    onNext: Callable[[], None],
    onPrevious: Callable[[], None],
    onSubmit: Callable[[], None]
) -> str | None:

    widget_key = f"question_{question.id}"

   
    if widget_key not in st.session_state:
        st.session_state[widget_key] = (
            st.session_state.survey_answers.get(question.id)
        )

  
    answer = st.radio(
        label=f"**{question.id}. {question.text}**",
        options=question.options,
        index=None,
        key=widget_key,
        width="stretch"
    )

    
    if answer is not None:
        st.session_state.survey_answers[question.id] = answer

    st.space("small")


    with st.container(
        horizontal=True,
        width="stretch",
        vertical_alignment="center"
    ):

        st.button(
            label="Previous",
            icon=":material/arrow_back:",
            icon_position="left",
            type="secondary",
            disabled=first,
            on_click=onPrevious
        )

        st.space("stretch")

        if last:
            st.button(
                label="Submit Survey",
                icon=":material/check_circle:",
                icon_position="right",
                type="primary",
                disabled=answer is None,
                on_click=onSubmit
            )

        else:
            st.button(
                label="Next",
                icon=":material/arrow_forward:",
                icon_position="right",
                type="primary",
                disabled=answer is None,
                on_click=onNext
            )

    return answer

def surveyContainer(questions: list[Question]):

    if not questions:
        st.info("No questions available.")
        return None

    
    if "question_index" not in st.session_state:
        st.session_state.question_index = 0

    if "survey_answers" not in st.session_state:
        st.session_state.survey_answers = {}

    if "survey_submitted" not in st.session_state:
        st.session_state.survey_submitted = False

    
    if st.session_state.survey_submitted:

        st.success(
            "Survey submitted successfully!",
            icon=":material/check_circle:"
        )
        
        st.caption("Your health check-in is complete.")

        return st.session_state.survey_answers.copy()

  
    i = max(
        0,
        min(st.session_state.question_index, len(questions) - 1)
    )

    st.session_state.question_index = i

   
    st.progress(
        (i + 1) / len(questions),
        text=f"Question {i + 1} of {len(questions)}"
    )

    
    with st.container(
        width="stretch",
        height="content"
    ):

        questionCard(
            question=questions[i],
            first=(i == 0),
            last=(i == len(questions) - 1),
            onPrevious=previousQuestion,
            onNext=nextQuestion,
            onSubmit=submitSurvey
        )

    return None