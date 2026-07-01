import pandas as pd

def save_videos(engine, videos):

    try:

        df = pd.DataFrame(videos)

        df.to_sql(
            "videos",
            engine,
            if_exists="append",
            index=False
        )

    except Exception as e:

        print("Video Save Error:", e)