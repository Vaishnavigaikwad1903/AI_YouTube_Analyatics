import streamlit as st
import pandas as pd
import plotly.express as px

from api.youtube_api import (
    get_channel_details,
    get_channel_videos,
    get_video_comments
)

from database.db_connection import (
    get_engine
)

from utils.save_channel import (
    save_channel
)

from utils.save_videos import (
    save_videos
)

from services.sentiment import (
    analyze_comments
)

from services.subscriber_prediction import (
    predict_subscribers
)

from services.viral_prediction import (
    predict_viral
)

from services.ai_insights import (
    generate_ai_insights
)

# from dashboard.revenue_estimation import show_revenue_estimation
from database.queries import get_channels
from dashboard.health_score import (
    show_health_score
)

from dashboard.revenue_estimation import (
    show_revenue_estimation
)
# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="AI YouTube Analytics Pro",
    layout="wide"
)


# =====================================
# SIDEBAR
#  =====================================
# st.sidebar.image(
#     "https://cdn-icons-png.flaticon.com/512/1384/1384060.png",
#     width=70
# )


# st.sidebar.markdown("""
# <div class="sidebar-title">
# <h1>YouTube</h1>
# <h3>YouTube Analysis Dashboard</h3>
# </div>
# """, unsafe_allow_html=True)
st.sidebar.title(
    "🎥 AI YouTube Analytics Pro"
)

channel_name = st.sidebar.text_input(
    "Enter Channel Name"
)

analyze = st.sidebar.button(
    "Analyze"
)

st.sidebar.markdown("---")

st.sidebar.subheader("🚀 Features")

st.sidebar.markdown("""
✅ Channel Analytics

✅ Sentiment Analysis

✅ Viral Prediction

✅ Subscriber Forecast

✅ AI Insights

✅ Data Export
""")

report = st.sidebar.button(
    "download report"
)

# =====================================
# MAIN TITLE
# =====================================

st.title(
    "📊 YouTube Analytics Dashboard"
)


# =====================================
# ANALYZE BUTTON
# =====================================

if analyze:

    if channel_name == "":

        st.warning(
            "Please Enter Channel Name"
        )

    else:

        with st.spinner(
            "Fetching Data..."
        ):

            data = get_channel_details(
                channel_name
            )

            if data:

                # =====================
                # DATABASE
                # =====================

                engine = get_engine()

                save_channel(
                    engine,
                    data
                )

                
                # =====================
                # KPI CARDS
                # =====================

                c1, c2, c3 = st.columns(3)

                c1.metric(
                    "Subscribers",
                    f"{data['subscribers']:,}"
                )

                c2.metric(
                    "Views",
                    f"{data['views']:,}"
                )

                c3.metric(
                    "Videos",
                    f"{data['videos']:,}"
                )

                st.success(
                    data["channel_name"]
                )

                # =====================
                # VIDEOS
                # =====================

                st.subheader(
                    "📺 Latest Videos"
                )

                videos = get_channel_videos(
                    data["channel_id"],
                    data["channel_name"]
                )

                save_videos(
                    engine,
                    videos
                )

                video_df = pd.DataFrame(
                    videos
                )

                video_df = video_df.rename(
                    columns={
                        "video_id": "Video ID",
                        "channel_name": "Channel Name",
                        "title": "Video Title",
                        "views": "Views",
                        "likes": "Likes",
                        "comments": "Comments",
                        "published_date": "Published Date"
                    }
                )

                st.dataframe(
                    video_df,
                    use_container_width=True,
                    hide_index=True
                )

                # =====================
                # TOP VIEWED VIDEOS
                # =====================

                st.subheader(
                    "📊 Top Viewed Videos"
                )

                top_videos = video_df.sort_values(
                    by="Views",
                    ascending=False
                )

                fig_views = px.bar(
                    top_videos,
                    x="Views",
                    y="Video Title",
                    orientation="h",
                    text="Views",
                    title="Top Viewed Videos"
                )

                fig_views.update_layout(
                    yaxis={
                        "categoryorder":
                        "total ascending"
                    },
                    height=500
                )

                st.plotly_chart(
                    fig_views,
                    use_container_width=True
                )

                # =====================
                # LIKES VS COMMENTS
                # =====================

                st.subheader(
                    "👍 Likes vs 💬 Comments"
                )

                total_likes = video_df[
                    "Likes"
                ].sum()

                total_comments = video_df[
                    "Comments"
                ].sum()

                pie_data = pd.DataFrame({

                    "Metric": [
                        "Likes",
                        "Comments"
                    ],

                    "Count": [
                        total_likes,
                        total_comments
                    ]
                })

                fig_pie = px.pie(
                    pie_data,
                    names="Metric",
                    values="Count",
                    hole=0.5,
                    color="Metric",
                    color_discrete_map={
                        "Likes": "#22c55e",
                        "Comments": "#3b82f6"
                    }
                )

                fig_pie.update_traces(
                    textinfo="percent+label"
                )

                st.plotly_chart(
                    fig_pie,
                    use_container_width=True
                )

                # =====================
                # SENTIMENT ANALYSIS
                # =====================

                st.subheader(
                    "😊 Sentiment Analysis"
                )

                all_comments = []

                for video in videos[:10]:

                    try:

                        comments = get_video_comments(
                            video["video_id"]
                        )

                        all_comments.extend(
                            comments
                        )

                    except Exception as e:

                        print(
                            "Comment Fetch Error:",
                            e
                        )

                if len(all_comments) > 0:
                    

                    positive, neutral, negative = (
                        analyze_comments(
                            all_comments
                        )
                    )

                    sentiment_df = pd.DataFrame({

                        "Sentiment": [
                            "Positive 😊",
                            "Neutral 😐",
                            "Negative 😡"
                        ],

                        "Count": [
                            positive,
                            neutral,
                            negative
                        ]
                    })

                    fig_sentiment = px.pie(

                        sentiment_df,

                        names="Sentiment",

                        values="Count",

                        hole=0.5,

                        title=f"😊 Sentiment Analysis - {data['channel_name']}",

                        color="Sentiment",

                        color_discrete_map={

                            "Positive 😊":
                            "#10b981",

                            "Neutral 😐":
                            "#f59e0b",

                            "Negative 😡":
                            "#ef4444"
                        }
                    )

                    fig_sentiment.update_traces(
                        textinfo="percent+label"
                    )

                    st.plotly_chart(
                        fig_sentiment,
                        use_container_width=True
                    )

                   

                    # =====================================
                    # CHANNEL HEALTH SCORE 2.0
                    # =====================================

                    st.subheader(
                        "💚 Channel Health Score 2.0"
                    )

                    show_health_score()

                     # =====================================
                    # LINEAR REGRESSION
                    # =====================================

                    st.subheader(
                        "📈 Subscriber Prediction"
                    )

                    future_subscribers = predict_subscribers(
                        data["subscribers"]
                    )

                    st.metric(
                        "Predicted Subscribers (30 Days)",
                        f"{future_subscribers:,}"
                    )

# =====================================
# RANDOM FOREST
# =====================================

                    st.subheader(
                        "🚀 Viral Prediction"
                    )

                    score, status = predict_viral(
                    videos
                        )

                    st.metric(
                        "Engagement Score",
                        f"{score}%"
                    )

                    st.success(
                        status
                    )

                    # =====================================
                    # AI INSIGHTS
                    # =====================================

                    st.subheader(
                        "🤖 AI Insights & Recommendations"
                    )

                    insights = generate_ai_insights(

                        status,

                        score,

                        positive,

                        negative
                    )

                    for insight in insights:

                        if "⚠️" in insight:

                            st.warning(
                                insight
                            )

                        elif "📌" in insight:

                            st.info(
                                insight
                            )

                        else:

                            st.success(
                                insight
                            )

                        

                        # insights code

                    # =====================================
                    # REVENUE ESTIMATION
                    # =====================================

                    show_revenue_estimation(
                        data["views"]
                    )

                else:

                    st.warning(
                        "No comments found for sentiment analysis."
                    )

            else:

                st.error(
                    "Channel Not Found"
                )