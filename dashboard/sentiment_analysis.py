import streamlit as st
import pandas as pd
import plotly.express as px

from database.queries import get_comments


def show_sentiment_analysis():

    st.title("😊 Sentiment Analysis")

    comments = get_comments()

    if not comments:

        st.warning("No comments found")
        return

    df = pd.DataFrame(comments)

    sentiment_count = (
        df["sentiment"]
        .value_counts()
        .reset_index()
    )

    sentiment_count.columns = [
        "Sentiment",
        "Count"
    ]

    col1, col2, col3 = st.columns(3)

    positive = len(
        df[df["sentiment"] == "Positive"]
    )

    negative = len(
        df[df["sentiment"] == "Negative"]
    )

    neutral = len(
        df[df["sentiment"] == "Neutral"]
    )

    col1.metric(
        "Positive",
        positive
    )

    col2.metric(
        "Negative",
        negative
    )

    col3.metric(
        "Neutral",
        neutral
    )

    fig = px.pie(
        sentiment_count,
        values="Count",
        names="Sentiment",
        title="Comment Sentiment Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Comments")

    st.dataframe(
        df[
            [
                "comment_text",
                "sentiment"
            ]
        ]
    )

