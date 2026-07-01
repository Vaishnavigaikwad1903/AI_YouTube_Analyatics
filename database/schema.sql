CREATE DATABASE youtube_analytics;
USE youtube_analytics;

CREATE TABLE channels (
    channel_id VARCHAR(100) PRIMARY KEY,
    channel_name VARCHAR(255),
    subscribers BIGINT,
    total_views BIGINT,
    total_videos INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE videos (
    video_id VARCHAR(100) PRIMARY KEY,
    channel_id VARCHAR(100),
    title VARCHAR(500),
    views BIGINT,
    likes BIGINT,
    comments BIGINT,
    published_at DATETIME,
    FOREIGN KEY(channel_id)
    REFERENCES channels(channel_id)
);

CREATE TABLE comments (
    comment_id VARCHAR(100) PRIMARY KEY,
    video_id VARCHAR(100),
    comment_text TEXT,
    sentiment VARCHAR(20),
    FOREIGN KEY(video_id)
    REFERENCES videos(video_id)
);