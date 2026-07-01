from sklearn.ensemble import RandomForestClassifier
import pandas as pd

def predict_viral(videos):

    df = pd.DataFrame(videos)

    if len(df) < 5:

        return 0, "Not Enough Data"

    # Create training labels

    df["viral"] = (

        (
            df["likes"] +
            df["comments"]
        )

        /

        (df["views"] + 1)

    ) > 0.03

    X = df[
        [
            "views",
            "likes",
            "comments"
        ]
    ]

    y = df["viral"]

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(
        X,
        y
    )

    latest_video = df.iloc[0]

    prediction = model.predict([[
        latest_video["views"],
        latest_video["likes"],
        latest_video["comments"]
    ]])

    engagement_rate = round(

        (
            (
                latest_video["likes"] +
                latest_video["comments"]
            )

            /

            max(
                latest_video["views"],
                1
            )

        ) * 100,

        2
    )

    if prediction[0]:

        status = (
            "🚀 High Viral Potential"
        )

    else:

        status = (
            "📉 Low Viral Potential"
        )

    return (
        engagement_rate,
        status
    )