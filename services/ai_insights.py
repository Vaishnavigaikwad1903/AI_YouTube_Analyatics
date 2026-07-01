def generate_ai_insights(
    viral_status,
    engagement_score,
    positive,
    negative
):

    suggestions = []

    if "Not Viral" in viral_status:

        suggestions.append(
            "📌 Increase upload frequency to improve audience reach."
        )

        suggestions.append(
            "📌 Create more trending and searchable content."
        )

        suggestions.append(
            "📌 Improve video thumbnails and titles."
        )

        suggestions.append(
            "📌 Encourage viewers to like, comment and subscribe."
        )

        suggestions.append(
            "📌 Use YouTube Shorts to boost visibility."
        )

    if engagement_score < 1:

        suggestions.append(
            "⚠️ Audience engagement is low. Focus on interactive content."
        )

    if negative > positive:

        suggestions.append(
            "⚠️ Negative sentiment is high. Review audience feedback."
        )

    if positive > negative:

        suggestions.append(
            "✅ Audience sentiment is positive."
        )

    return suggestions