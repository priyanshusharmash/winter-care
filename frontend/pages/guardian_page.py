import streamlit as st
import pandas as pd
import altair as alt
from datetime import datetime
from zoneinfo import ZoneInfo
from data.Repository import get_analysis


if not st.session_state.get("authenticated", False):
    st.switch_page("pages/login.py")

user = st.session_state.user

st.title("Welcome to WinterCare")
st.success(f"Welcome, {user.name.capitalize()}!")

try:
    records = get_analysis()
    if not records:
        st.info("No health analysis data available.")
        st.stop()
    df = pd.DataFrame(records)
    df["Local Time"] = (
        pd.to_datetime(df["timestamp"], format="ISO8601", utc=True)
        .dt.tz_convert("Asia/Kolkata")
    )
    df["Date"] = df["Local Time"].dt.strftime("%d-%m-%Y")
    df = df.sort_values("Local Time")
    df = df.drop_duplicates(
        subset="Date",
        keep="last"
    )
    df = df.sort_values("Local Time")
except Exception as e:
    st.error(f"Unable to load health data: {e}")
    st.stop()

def temperature_chart(df: pd.DataFrame):
    st.line_chart(
        data=df,
        x="Date",
        y="temperature",
        x_label="Date",
        y_label="Temperature (°C)"
    )

def health_chart(df: pd.DataFrame):

    chart = alt.Chart(df).mark_bar(
        cornerRadiusEnd=5
    ).encode(

        x=alt.X(
            "health_point:Q",
            scale=alt.Scale(domain=[0, 10]),
            axis=alt.Axis(
                values=list(range(11)),
                title="Health Score"
            )
        ),

        y=alt.Y(
            "Date:N",
            sort=alt.SortField(
                field="Local Time",
                order="ascending"
            ),
            title="Date"
        ),

        color=alt.Color(
            "health_point:Q",
            scale=alt.Scale(
                domain=[0, 5, 10],
                range=["#EF4444", "#F59E0B", "#22C55E"]
            ),
            legend=None
        ),

        tooltip=[
            alt.Tooltip("Date:N", title="Date"),
            alt.Tooltip("health_point:Q", title="Health Score")
        ]

    ).properties(
        height=350
    )

    st.altair_chart(
        chart,
        use_container_width=True
    )

def day_analysis_container(df: pd.DataFrame):

    today = datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).strftime("%d-%m-%Y")

    today_records = df[
        df["Date"] == today
    ]

    with st.container(border=True):

        if today_records.empty:
            st.info("No analysis available for today.")
            return

       
        latest_record = today_records.iloc[-1]

        for statement in latest_record["statements"]:

            text = statement.lower()

            if any(word in text for word in [
                "good", "improved", "healthy",
                "satisfactory", "positive", "normal"
            ]):

                st.success(
                    statement,
                    icon=":material/check_circle:"
                )

            elif any(word in text for word in [
                "severe", "poor", "low", "high",
                "worse", "negative", "insufficient",
                "risk", "unhealthy"
            ]):

                st.error(
                    statement,
                    icon=":material/error:"
                )

            else:

                st.warning(
                    statement,
                    icon=":material/warning:"
                )

grid = st.grid(
    columns=2,
    min_column_width=400,
    wrap=True,
    gap="medium",
    width="stretch"
)

with grid.cell():
    st.subheader("Temperature Breakdown")
    temperature_chart(df)

with grid.cell():
    st.subheader("Health Analysis")
    health_chart(df)

with grid.cell():
    st.subheader("Today's Breakdown")
    day_analysis_container(df)
