import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from database.queries import get_videos


def train_model():

    videos = get_videos()

    if not videos:
        return None

    df = pd.DataFrame(videos)

    if len(df) < 3:
        return None

    df["viral"] = df["views"].apply(
        lambda x: 1 if int(x) > 5000 else 0
    )

    X = df[
        ["views", "likes", "comments"]
    ]

    y = df["viral"]

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    return model


def predict_viral(
        views,
        likes,
        comments):

    model = train_model()

    if model is None:
        return "Not Enough Data"

    prediction = model.predict(
        [[views, likes, comments]]
    )[0]

    if prediction == 1:
        return "🔥 Viral"

    return "📉 Not Viral"