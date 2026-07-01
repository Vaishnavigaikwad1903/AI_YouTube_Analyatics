import pandas as pd

def save_channel(engine,data):

    df = pd.DataFrame([data])

    try:

        df.to_sql(
            "channels",
            engine,
            if_exists="append",
            index=False
        )

    except:
        pass