import streamlit as st

from ml_models.viral_video_prediction import (
    predict_viral
)


def show_prediction():

    st.title(
        "🤖 Viral Video Prediction"
    )

    views = st.number_input(
        "Views",
        min_value=0
    )

    likes = st.number_input(
        "Likes",
        min_value=0
    )

    comments = st.number_input(
        "Comments",
        min_value=0
    )

    if st.button(
            "Predict"):

        result = predict_viral(
            views,
            likes,
            comments
        )

        st.success(
            f"Prediction: {result}"
        )