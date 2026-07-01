import streamlit as st
import plotly.graph_objects as go

from database.queries import (
    get_channels,
    get_videos,
    get_comments
)


def calculate_health():

    channels = get_channels()
    videos = get_videos()
    comments = get_comments()

    if not channels:
        return 0, "Poor"

    subscribers = channels[0]["subscribers"]

    total_views = sum(
        int(v["views"])
        for v in videos
    )

    total_likes = sum(
        int(v["likes"])
        for v in videos
    )

    total_comments = sum(
        int(v["comments"])
        for v in videos
    )

    engagement = (
        (total_likes + total_comments)
        / total_views * 100
    ) if total_views > 0 else 0

    positive = len([
        c for c in comments
        if c["sentiment"] == "Positive"
    ])

    sentiment_score = (
        positive / len(comments) * 100
    ) if comments else 0

    score = 0

    # Upload Activity
    if len(videos) >= 10:
        score += 25
    elif len(videos) >= 5:
        score += 15
    else:
        score += 5

    # Engagement
    if engagement > 5:
        score += 25
    elif engagement > 2:
        score += 15
    else:
        score += 5

    # Sentiment
    if sentiment_score > 60:
        score += 25
    elif sentiment_score > 40:
        score += 15
    else:
        score += 5

    # Subscriber Strength
    if subscribers > 1000000:
        score += 25
    elif subscribers > 100000:
        score += 15
    else:
        score += 5

    if score >= 80:
        status = "Excellent"

    elif score >= 60:
        status = "Healthy"

    elif score >= 40:
        status = "Average"

    else:
        status = "Poor"

    return score, status


def show_health_score():

    # st.title("💚 Channel Health Score 2.0")

    score, status = calculate_health()

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            title={
                'text': "Health Score"
            },
            gauge={
                'axis': {
                    'range': [0, 100]
                }
            }
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.success(
        f"Overall Status: {status}"
    )

    st.subheader(
        "Health Factors"
    )

    st.write(
        "✅ Upload Activity"
    )

    st.write(
        "✅ Audience Engagement"
    )

    st.write(
        "✅ Sentiment Analysis"
    )

    st.write(
        "✅ Subscriber Strength"
    )