import streamlit as st
import pandas as pd
import altair as alt
from components.HealthInsight import HealthInsight,HealthStatus
from components.User import User,UserType

if not st.session_state.get("authenticated", False):
    st.switch_page("pages/login.py")
user = st.session_state.user

st.title("Welcome to WinterCare")
st.success(f"Welcome, {user.name.capitalize()}!")

temperature_data = {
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
health_data = {
    'Date': [
        '10-12-2026', '12-12-2026', '13-12-2026',
        '14-12-2026', '15-12-2026', '16-12-2026',
        '17-12-2026', '18-12-2026'
    ],
    'Health': [6, 3, 6, 2, 8, 4, 8, 9]
}
today_data = [
    HealthInsight(
        "Body temperature is within the normal range.",
        HealthStatus.GOOD
    ),
    HealthInsight(
        "Mild fatigue reported during the afternoon.",
        HealthStatus.MODERATE
    ),
    HealthInsight(
        "Severe headache reported.",
        HealthStatus.SEVERE
    ),
    HealthInsight(
        "Energy levels have improved.",
        HealthStatus.GOOD
    ),
    HealthInsight(
        "Sleep quality was below the desired level.",
        HealthStatus.MODERATE
    ),
    HealthInsight(
        "Hydration level is satisfactory.",
        HealthStatus.GOOD
    )
]

def temperature_chart(temperature_data):
    df = pd.DataFrame(data=temperature_data)
    st.line_chart(
        data=temperature_data,
        x="Time",
        y = "Temperature",
        x_label="Time",
        y_label="Temperature (*C)"
    )
def health_chart(health_data):
    health_df = pd.DataFrame(health_data)
    chart = alt.Chart(health_df).mark_bar(
        cornerRadiusEnd=5
    ).encode(
        x=alt.X(
            'Health:Q',
            scale=alt.Scale(domain=[0, 10]),
            axis=alt.Axis(
                values=list(range(11)),
                title="Health Score"
            )
        ),
        y=alt.Y(
            'Date:N',
            sort=None,
            title="Date"
        ),
        color=alt.Color(
            'Health:Q',
            scale=alt.Scale(
                domain=[0, 5, 10],
                range=['#EF4444', '#F59E0B', '#22C55E']
            ),
            legend=None
        ),
        tooltip=['Date', 'Health']
    ).properties(
        height=350
    )

    st.altair_chart(chart, use_container_width=True)


grid = st.grid(
    columns=2,
    
    min_column_width=400,
    wrap=True,
    gap="medium",
    width="stretch"
)

with grid.cell():
    st.subheader("Temperature Breakdown")
    temperature_chart(temperature_data=temperature_data)
with grid.cell():
    st.subheader("Health Analysis")
    health_chart(health_data=health_data)

def day_analysis_container(data:list[HealthInsight]):
    with st.container(border=True):
        for stat in data:
            match stat.status:
                case HealthStatus.GOOD:
                    st.success(stat.text,icon=':material/check_circle:')
                case HealthStatus.MODERATE:
                    st.warning(stat.text,icon=':material/warning:')
                case HealthStatus.SEVERE:
                    st.error(stat.text,icon=':material/error:')
                case _:
                    st.info(stat.text,icon=':material/info_circle:')
                
with grid.cell():
    st.subheader("Today's breakdown")
    day_analysis_container(today_data)