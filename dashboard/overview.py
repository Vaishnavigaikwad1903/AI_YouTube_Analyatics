import streamlit as st
import pandas as pd

from database.queries import get_channels


def show_overview():

    st.header("YouTube Channel Overview")

    channels = get_channels()

    if not channels:

        st.warning("No Data Available")
        return

    df = pd.DataFrame(channels)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Channels",
        len(df)
    )

    col2.metric(
        "Subscribers",
        f"{int(df['subscribers'].sum()):,}"
    )

    col3.metric(
        "Views",
        f"{int(df['views'].sum()):,}"
    )

    col4.metric(
        "Videos",
        f"{int(df['videos'].sum()):,}"
    )
    st.dataframe(df)