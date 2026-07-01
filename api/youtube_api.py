import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("YOUTUBE_API_KEY")

def get_channel_details(channel_name):

    # Search channel
    search_url = "https://www.googleapis.com/youtube/v3/search"

    search_params = {
        "part": "snippet",
        "q": channel_name,
        "type": "channel",
        "maxResults": 1,
        "key": API_KEY
    }

    search_response = requests.get(
        search_url,
        params=search_params
    ).json()

    if not search_response.get("items"):
        return None

    channel_id = search_response["items"][0]["snippet"]["channelId"]

    # Get statistics
    channel_url = "https://www.googleapis.com/youtube/v3/channels"

    channel_params = {
        "part": "statistics,snippet",
        "id": channel_id,
        "key": API_KEY
    }

    channel_response = requests.get(
        channel_url,
        params=channel_params
    ).json()

    channel = channel_response["items"][0]

    return {
        "channel_id": channel_id,
        "channel_name": channel["snippet"]["title"],
        "subscribers": int(
            channel["statistics"].get(
                "subscriberCount", 0
            )
        ),
        "views": int(
            channel["statistics"].get(
                "viewCount", 0
            )
        ),
        "videos": int(
            channel["statistics"].get(
                "videoCount", 0
            )
        )
    }

#******************************#

def get_channel_videos(channel_id,channel_name):

    search_url = "https://www.googleapis.com/youtube/v3/search"

    params = {
        "part": "snippet",
        "channelId": channel_id,
        "maxResults": 20,
        "order": "date",
        "type": "video",
        "key": API_KEY
    }

    response = requests.get(
        search_url,
        params=params
    ).json()

    video_ids = []

    for item in response.get("items", []):

        video_ids.append(
            item["id"]["videoId"]
        )

    statistics = get_video_statistics(
        video_ids
    )

    videos = []

    for item in response.get("items", []):

        video_id = item["id"]["videoId"]

        stat = statistics.get(
            video_id,
            {}
        )

        videos.append({

            "video_id": video_id,

            "channel_name": channel_name,

            "title":
                item["snippet"]["title"],

            "views":
                stat.get("views", 0),

            "likes":
                stat.get("likes", 0),

            "comments":
                stat.get("comments", 0),

            "published_date":
                item["snippet"]["publishedAt"][:10]
        })

    return videos

# def get_channel_videos(channel_id):

#     search_url = "https://www.googleapis.com/youtube/v3/search"

#     params = {
#         "part": "snippet",
#         "channelId": channel_id,
#         "maxResults": 10,
#         "order": "date",
#         "type": "video",
#         "key": API_KEY
#     }

#     response = requests.get(
#         search_url,
#         params=params
#     ).json()

#     videos = []

#     for item in response.get("items", []):

#         videos.append({
#             "video_id":
#                 item["id"]["videoId"],

#             "channel_id":
#                 channel_id,

#             "title":
#                 item["snippet"]["title"],

#             "published_date":
#                 item["snippet"]["publishedAt"][:10]
#         })

#     return videos

#********************
def get_video_statistics(video_ids):

    url = "https://www.googleapis.com/youtube/v3/videos"

    params = {
        "part": "statistics",
        "id": ",".join(video_ids),
        "key": API_KEY
    }

    response = requests.get(
        url,
        params=params
    ).json()

    stats = {}

    for item in response.get("items", []):

        stats[item["id"]] = {

            "views": int(
                item["statistics"].get(
                    "viewCount", 0
                )
            ),

            "likes": int(
                item["statistics"].get(
                    "likeCount", 0
                )
            ),

            "comments": int(
                item["statistics"].get(
                    "commentCount", 0
                )
            )
        }

    return stats
#*********************

def get_video_comments(video_id):

    url = (
        "https://www.googleapis.com/"
        "youtube/v3/commentThreads"
    )

    params = {

        "part": "snippet",

        "videoId": video_id,

        "maxResults": 100,

        "textFormat": "plainText",

        "key": API_KEY
    }

    response = requests.get(
        url,
        params=params
    )

    data = response.json()

    comments = []

    for item in data.get(
        "items",
        []
    ):

        try:

            comment = item["snippet"][
                "topLevelComment"
            ]["snippet"][
                "textDisplay"
            ]

            comments.append(
                comment
            )

        except:

            pass

    return comments