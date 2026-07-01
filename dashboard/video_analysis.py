import streamlit as st
import pandas as pd
import plotly.express as px

from database.queries import get_videos


def show_video_analysis():

    st.header("Video Analytics")

    videos = get_videos()

    if not videos:
        st.warning("No Videos Found")
        return

    df = pd.DataFrame(videos)

    # KPI Cards Here
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Videos", len(df))
    col2.metric("Total Views", f"{int(df['views'].sum()):,}")
    col3.metric("Total Likes", f"{int(df['likes'].sum()):,}")
    col4.metric("Total Comments", f"{int(df['comments'].sum()):,}")

    st.subheader("Top Videos")

    top_videos = df.sort_values(
        by="views",
        ascending=False
    ).head(10)

    fig = px.bar(
        top_videos,
        x="views",
        y="title",
        orientation="h",
        title="Top Viewed Videos"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )