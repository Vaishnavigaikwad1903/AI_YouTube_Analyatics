from database.db_connection import get_engine
from sqlalchemy import text


def insert_channel(data):

    engine = get_engine()

    query = text("""
        INSERT IGNORE INTO channels
        (channel_id, channel_name, subscribers, views, videos)
        VALUES
        (:channel_id, :channel_name, :subscribers, :views, :videos)
    """)

    with engine.begin() as conn:

        conn.execute(
            query,
            {
                "channel_id": data[0],
                "channel_name": data[1],
                "subscribers": data[2],
                "views": data[3],
                "videos": data[4]
            }
        )

    print("✅ Channel Saved Successfully")


def get_channels():

    engine = get_engine()

    with engine.connect() as conn:

        result = conn.execute(
            text("SELECT * FROM channels")
        )

        return [dict(row._mapping) for row in result]
    


def insert_video(data):

    engine = get_engine()

    query = text("""
        INSERT IGNORE INTO videos
        (
            video_id,
            channel_id,
            title,
            views,
            likes,
            comments,
            published_date
        )
        VALUES
        (
            :video_id,
            :channel_id,
            :title,
            :views,
            :likes,
            :comments,
            :published_date
        )
    """)

    with engine.begin() as conn:

        conn.execute(
            query,
            {
                "video_id": data[0],
                "channel_id": data[1],
                "title": data[2],
                "views": data[3],
                "likes": data[4],
                "comments": data[5],
                "published_date": data[6]
            }
        )


def get_videos():

    engine = get_engine()

    with engine.connect() as conn:

        result = conn.execute(
            text("SELECT * FROM videos")
        )

        return [dict(row._mapping) for row in result]
    
def insert_comment(video_id, comment_text, sentiment):

    engine = get_engine()

    query = text("""
        INSERT INTO comments
        (video_id, comment_text, sentiment)
        VALUES
        (:video_id, :comment_text, :sentiment)
    """)

    with engine.begin() as conn:

        conn.execute(
            query,
            {
                "video_id": video_id,
                "comment_text": comment_text,
                "sentiment": sentiment
            }
        )


def get_comments():

    engine = get_engine()

    with engine.connect() as conn:

        result = conn.execute(
            text("SELECT * FROM comments")
        )

        return [
            dict(row._mapping)
            for row in result
        ]