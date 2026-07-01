# from api.youtube_api import (
#     get_channel_videos,
#     get_video_statistics
# )

# from database.queries import insert_video

# channel_id = input("Enter Channel ID : ")

# videos = get_channel_videos(channel_id)

# for video in videos:

#     stats = get_video_statistics(
#         video["video_id"]
#     )

#     if stats:

#         insert_video(
#             (
#                 video["video_id"],
#                 channel_id,
#                 video["title"],
#                 stats["views"],
#                 stats["likes"],
#                 stats["comments"],
#                 video["published_date"]
#             )
#         )

# print("Videos Saved Successfully")