# from api.youtube_api import get_video_comments
# from database.queries import insert_comment
# from textblob import TextBlob

# video_id = input(
#     "Enter Video ID : "
# )

# comments = get_video_comments(
#     video_id
# )

# print(
#     f"Total Comments Found: {len(comments)}"
# )

# for comment in comments:

#     polarity = TextBlob(
#         comment
#     ).sentiment.polarity

#     if polarity > 0:

#         sentiment = "Positive"

#     elif polarity < 0:

#         sentiment = "Negative"

#     else:

#         sentiment = "Neutral"

#     insert_comment(
#         video_id,
#         comment,
#         sentiment
#     )

# print(
#     "Comments Saved Successfully"
# )